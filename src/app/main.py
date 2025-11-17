
from fastapi import FastAPI, HTTPException, UploadFile, File, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional, List
import joblib
import pandas as pd
import logging
import os
import numpy as np
import time
from io import StringIO
from progress_tracker import progress_tracker

# Importar o pipeline XGBoost
try:
    from xgboost_pipeline import XGBoostPredictionPipeline
except ImportError:
    print("⚠️ xgboost_pipeline.py não encontrado - usando mocks")
    XGBoostPredictionPipeline = None

# Importar modelo baseado em regras de negócio
try:
    from predict_rule import predict_rule_based, RuleBasedPredictor
except ImportError:
    print("⚠️ predict_rule.py não encontrado")
    predict_rule_based = None
    RuleBasedPredictor = None

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Variáveis globais para armazenar os modelos
mlp_model = None
mlp_model_info = {}
xgboost_model = None
xgboost_pipeline = None
xgboost_model_info = {}
rule_based_predictor = None

# Schemas Pydantic
class HealthResponse(BaseModel):
    api_status: str = Field(..., description="Status da API")
    mlp_model_info: Dict[str, Any] = Field(..., description="Informações do modelo MLP")
    xgboost_model_info: Dict[str, Any] = Field(..., description="Informações do modelo XGBoost")
    mlp_model_loaded: bool = Field(..., description="Se o modelo MLP está carregado")
    xgboost_model_loaded: bool = Field(..., description="Se o modelo XGBoost está carregado")

class PredictionResponse(BaseModel):
    numero_art: str = Field(..., description="Número da ART")
    creasp: str = Field(..., description="CREASP")
    probabilidade_fraude: float = Field(..., description="Probabilidade de fraude (0-1)")
    classificacao_percentual: str = Field(..., description="Classificação em percentual")
    nivel_risco: str = Field(..., description="Nível de risco (MINIMAL, LOW, MEDIUM, HIGH)")
    modelo_utilizado: str = Field(..., description="Modelo utilizado na predição")

class BatchPredictionResponse(BaseModel):
    total_registros: int = Field(..., description="Total de registros processados")
    resultados: List[PredictionResponse] = Field(..., description="Lista de resultados")
    resumo_riscos: Dict[str, int] = Field(..., description="Resumo dos níveis de risco")

class ARTData(BaseModel):
    atividades: Optional[int] = Field(None, description="Código de atividades")
    obra_serv: Optional[int] = Field(None, description="Código obra/serviço")
    dias_registro_baixa: Optional[float] = Field(None, description="Dias para registro de baixa")
    dias_registro_pgto: Optional[int] = Field(None, description="Dias para registro de pagamento")
    dias_registro_status: Optional[int] = Field(None, description="Dias para registro de status")
    tipo_art_cargo_funcao: Optional[bool] = Field(None, description="Tipo ART Cargo/Função")
    tipo_art_multipla_obra: Optional[bool] = Field(None, description="Tipo ART Múltipla Obra/Serviço")
    tipo_art_receituario: Optional[bool] = Field(None, description="Tipo ART Receituário Agronômico")
    tipo_art_obra_servico: Optional[bool] = Field(None, description="Tipo ART Obra/Serviço")
    uf_obra_prof_igual: Optional[int] = Field(None, description="UF obra = prof")
    cidade_prof_igual: Optional[int] = Field(None, description="Cidade prof igual")
    tipo_contratante: Optional[int] = Field(None, description="Tipo contratante")

class TaskStartResponse(BaseModel):
    task_id: str = Field(..., description="ID da tarefa iniciada")
    message: str = Field(..., description="Mensagem de confirmação")

class TaskStatusResponse(BaseModel):
    task_id: str = Field(..., description="ID da tarefa")
    status: str = Field(..., description="Status da tarefa (started, processing, completed, failed)")
    progress: int = Field(..., description="Progresso em percentual (0-100)")
    current_step: str = Field(..., description="Passo atual da operação")
    total_steps: int = Field(..., description="Total de passos")
    error: Optional[str] = Field(None, description="Mensagem de erro se houver")
    result: Optional[BatchPredictionResponse] = Field(None, description="Resultado se completo")

def process_csv_background(df: pd.DataFrame, task_id: str):
    """Processa CSV em background com tracking de progresso."""
    global xgboost_pipeline
    
    try:
        progress_tracker.update_progress(task_id, 5, f"Validando arquivo com {len(df)} registros")
        
        if df.empty:
            progress_tracker.fail_task(task_id, "Arquivo está vazio")
            return
        
        # Tentar usar modelo XGBoost real
        if xgboost_pipeline and xgboost_pipeline.model is not None:
            logger.info("🚀 Usando modelo XGBoost REAL para predições")
            predictions = xgboost_pipeline.predict_batch(df, task_id)

            resultados = []
            for i, pred in enumerate(predictions):
                row = df.iloc[i]
                art_id = str(row.get('Unnamed: 0', f'ART-{i+1:06d}'))

                resultado = PredictionResponse(
                    numero_art=art_id,
                    creasp=f"SP-{np.random.randint(100, 999)}",
                    probabilidade_fraude=round(pred['probability'], 4),
                    classificacao_percentual=f"{pred['percentage']}%",
                    nivel_risco=pred['risk_level'],
                    modelo_utilizado="XGBoost-REAL"
                )
                resultados.append(resultado)

            resumo_riscos = {
                "HIGH": sum(1 for r in resultados if r.nivel_risco == "HIGH"),
                "MEDIUM": sum(1 for r in resultados if r.nivel_risco == "MEDIUM"),
                "LOW": sum(1 for r in resultados if r.nivel_risco == "LOW"),
                "MINIMAL": sum(1 for r in resultados if r.nivel_risco == "MINIMAL")
            }

            result = BatchPredictionResponse(
                total_registros=len(resultados),
                resultados=resultados,
                resumo_riscos=resumo_riscos
            )
            
            progress_tracker.complete_task(task_id, result)
            
        else:
            # Usar mock se modelo não disponível
            logger.warning("⚠️ Modelo XGBoost não disponível - usando predições MOCKADAS")
            progress_tracker.update_progress(task_id, 50, "Gerando predições de teste (modelo não disponível)")
            
            resultados = []
            for i, row in df.iterrows():
                art_id = str(row.get('Unnamed: 0', f'ART-{i+1:06d}'))
                mock_prob = np.random.uniform(0.1, 0.9)
                
                if mock_prob >= 0.7:
                    risk_level = "HIGH"
                elif mock_prob >= 0.4:
                    risk_level = "MEDIUM"
                elif mock_prob >= 0.15:
                    risk_level = "LOW"
                else:
                    risk_level = "MINIMAL"

                resultado = PredictionResponse(
                    numero_art=art_id,
                    creasp=f"SP-{np.random.randint(100, 999)}",
                    probabilidade_fraude=round(mock_prob, 4),
                    classificacao_percentual=f"{int(mock_prob * 100)}%",
                    nivel_risco=risk_level,
                    modelo_utilizado="MOCK-XGBoost"
                )
                resultados.append(resultado)

            resumo_riscos = {
                "HIGH": sum(1 for r in resultados if r.nivel_risco == "HIGH"),
                "MEDIUM": sum(1 for r in resultados if r.nivel_risco == "MEDIUM"),
                "LOW": sum(1 for r in resultados if r.nivel_risco == "LOW"),
                "MINIMAL": sum(1 for r in resultados if r.nivel_risco == "MINIMAL")
            }

            result = BatchPredictionResponse(
                total_registros=len(resultados),
                resultados=resultados,
                resumo_riscos=resumo_riscos
            )
            
            progress_tracker.complete_task(task_id, result)
            
    except Exception as e:
        logger.error(f"Erro no processamento background: {e}")
        progress_tracker.fail_task(task_id, str(e))

def mock_predict_single(art_data: ARTData, model_type: str = "XGBoost") -> PredictionResponse:
    """
    Função de predição mockada para fallback quando modelos não estão disponíveis.

    Args:
        art_data: Dados da ART
        model_type: Tipo de modelo simulado

    Returns:
        PredictionResponse: Resultado da predição mockada
    """
    np.random.seed(hash(str(art_data.atividades or 0)) % 2**31)

    risk_factors = 0.0
    if art_data.atividades and art_data.atividades > 80:
        risk_factors += 0.1
    if art_data.dias_registro_baixa and art_data.dias_registro_baixa > 500:
        risk_factors += 0.15

    base_prob = np.random.uniform(0.05, 0.8)
    fraud_probability = min(base_prob + risk_factors, 1.0)

    if fraud_probability >= 0.7:
        nivel_risco = "HIGH"
    elif fraud_probability >= 0.4:
        nivel_risco = "MEDIUM"
    elif fraud_probability >= 0.15:
        nivel_risco = "LOW"
    else:
        nivel_risco = "MINIMAL"

    return PredictionResponse(
        numero_art=f"ART-{np.random.randint(100000, 999999)}",
        creasp=f"{np.random.randint(100, 999)}",
        probabilidade_fraude=round(fraud_probability, 4),
        classificacao_percentual=f"{int(fraud_probability * 100)}%",
        nivel_risco=nivel_risco,
        modelo_utilizado=model_type
    )

def mock_predict_batch(df: pd.DataFrame, model_type: str = "XGBoost") -> BatchPredictionResponse:
    """
    Predição em lote mockada para fallback.

    Args:
        df: DataFrame com dados das ARTs
        model_type: Tipo de modelo simulado

    Returns:
        BatchPredictionResponse: Resultados das predições mockadas
    """
    resultados = []
    for i, row in df.iterrows():
        art_data = ARTData(
            atividades=row.get('ATIVIDADES', np.random.randint(10, 100)),
            obra_serv=row.get('OBRA_SERV', np.random.randint(1000, 99999)),
            dias_registro_baixa=row.get('DIAS_REGISTRO_BAIXA', None),
            dias_registro_pgto=row.get('DIAS_REGISTRO_PGTO', 0),
            dias_registro_status=row.get('DIAS_REGISTRO_STATUS', 0),
            tipo_art_cargo_funcao=row.get('TIPO_ART_Cargo/Função', False),
            tipo_art_multipla_obra=row.get('TIPO_ART_Múltipla Obra/Serviço', False),
            tipo_art_receituario=row.get('TIPO_ART_Múltipla Receituário Agronômico', False),
            tipo_art_obra_servico=row.get('TIPO_ART_Obra/Serviço', True),
            uf_obra_prof_igual=row.get('UF_OBRA_PROF_IGUAL', 1),
            cidade_prof_igual=row.get('CIDADE_PROF_IGUAL', 0),
            tipo_contratante=row.get('TIPO_CONTRATANTE', 2)
        )

        resultado = mock_predict_single(art_data, model_type)
        if 'Unnamed: 0' in row:
            resultado.numero_art = str(row['Unnamed: 0'])
        resultados.append(resultado)

    resumo_riscos = {
        "HIGH": sum(1 for r in resultados if r.nivel_risco == "HIGH"),
        "MEDIUM": sum(1 for r in resultados if r.nivel_risco == "MEDIUM"),
        "LOW": sum(1 for r in resultados if r.nivel_risco == "LOW"),
        "MINIMAL": sum(1 for r in resultados if r.nivel_risco == "MINIMAL")
    }

    return BatchPredictionResponse(
        total_registros=len(resultados),
        resultados=resultados,
        resumo_riscos=resumo_riscos
    )

def load_model(model_path: str, model_name: str) -> tuple:
    """
    Carrega um modelo do disco.

    Args:
        model_path: Caminho para o arquivo do modelo
        model_name: Nome do modelo para identificação

    Returns:
        tuple: (modelo_carregado, informações_do_modelo)
    """
    if os.path.exists(model_path):
        try:
            model = joblib.load(model_path)
            model_info = {
                "status": "loaded",
                "path": model_path,
                "type": f"{model_name} Model",
                "size_mb": round(os.path.getsize(model_path) / (1024 * 1024), 2)
            }
            logger.info(f"Modelo {model_name} carregado com sucesso de {model_path}")
            return model, model_info
        except Exception as e:
            logger.error(f"Erro ao carregar modelo {model_name}: {e}")
            model_info = {
                "status": "error",
                "path": model_path,
                "type": f"{model_name} Model",
                "error": str(e)
            }
            return None, model_info
    else:
        logger.warning(f"Arquivo do modelo {model_name} não encontrado: {model_path}")
        model_info = {
            "status": "not_found",
            "path": model_path,
            "type": f"{model_name} Model",
            "error": f"Arquivo não encontrado - coloque seu modelo {model_name.lower()} treinado em {model_path}"
        }
        return None, model_info

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Gerencia o ciclo de vida da aplicação, carregando modelos na inicialização.
    """
    global xgboost_model, xgboost_model_info, xgboost_pipeline, rule_based_predictor

    logger.info("Iniciando API de Detecção de Fraude...")

    # Criar diretório de dados se não existir
    os.makedirs("data", exist_ok=True)
    logger.info("Diretório 'data' verificado")

    # Carregar modelo XGBoost
    xgboost_path = "../../src/notebooks/sprint4_modelsV3/XGBoost_FinalVersion/modelo_xgboost_joblib.joblib"
    if XGBoostPredictionPipeline:
        xgboost_pipeline = XGBoostPredictionPipeline(xgboost_path)
        if xgboost_pipeline.load_model():
            xgboost_model_info = {
                "status": "loaded",
                "path": xgboost_path,
                "type": "XGBoost Model with Pipeline",
                "pipeline": "XGBoostPredictionPipeline"
            }
            logger.info("Pipeline XGBoost carregado com sucesso")
        else:
            xgboost_model_info = {
                "status": "error",
                "path": xgboost_path,
                "type": "XGBoost Model with Pipeline",
                "error": "Falha ao carregar modelo XGBoost"
            }
    else:
        xgboost_model, xgboost_model_info = load_model(xgboost_path, "XGBoost")

    # Inicializar preditor baseado em regras
    if RuleBasedPredictor:
        rule_based_predictor = RuleBasedPredictor()
        logger.info("Preditor baseado em regras inicializado")

    logger.info(f"Status XGBoost: {xgboost_model_info['status']}")

    yield

    logger.info("Desligando API...")

# Inicializar FastAPI
app = FastAPI(
    title="API Detecção de Fraude - MLP e XGBoost INTEGRADOS",
    description="""
    API integrada para carregar e usar modelos reais de machine learning

    Esta API permite:
    * Verificar status da API e ambos os modelos
    * Obter informações detalhadas de cada modelo
    * **FAZER PREDIÇÕES individuais ou em lote**
    * **PROCESSAR uploads de CSV para análise**
    * Monitorar se os modelos estão carregados corretamente
    * Gerenciar modelos MLP e XGBoost separadamente
    * Aplicar regras de negócio para análise complementar

    ### Endpoints de Predição:
    * **POST /predict-csv** - Predição via upload de arquivo CSV ou Parquet

    ### Endpoints de Status:
    * **GET /** - Informações gerais da API
    * **GET /health** - Health check completo de ambos modelos

    ### Como usar:
    1. Certifique-se que os modelos existem nos caminhos especificados
    2. Execute a API: python main.py
    3. Acesse a documentação em /docs
    4. Use os endpoints de predição para analisar ARTs
    """,
    version="3.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

@app.get("/")
async def root():
    """
    Endpoint raiz com informações básicas da API.
    """
    return {
        "message": "API Detecção de Fraude",
        "version": "3.0.0",
        "models_status": {
            "mlp": mlp_model_info.get("status", "unknown"),
            "xgboost": xgboost_model_info.get("status", "unknown")
        },
        "integration_status": "REAL XGBOOST PIPELINE INTEGRATED" if xgboost_pipeline else "MOCK MODE",
        "endpoints": ["/health", "/predict-csv", "/docs"]
    }

@app.get("/health", response_model=HealthResponse, tags=["Monitoramento"])
async def health_check():
    """
    Endpoint de verificação de saúde da API e status dos modelos.
    """
    return HealthResponse(
        api_status="running",
        mlp_model_info=mlp_model_info,
        xgboost_model_info=xgboost_model_info,
        mlp_model_loaded=mlp_model is not None,
        xgboost_model_loaded=(xgboost_pipeline is not None and xgboost_pipeline.model is not None) or xgboost_model is not None
    )

@app.post("/predict-csv-start", response_model=TaskStartResponse, tags=["Predições"])
async def predict_csv_start(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    """
    Inicia processamento de arquivo CSV/Parquet em background.

    Args:
        file: Arquivo CSV ou Parquet com dados das ARTs

    Returns:
        TaskStartResponse: ID da tarefa iniciada
    """
    global xgboost_pipeline

    # Verificar se o arquivo é CSV ou Parquet
    if not (file.filename.endswith('.csv') or file.filename.endswith('.parquet')):
        raise HTTPException(status_code=400, detail="Arquivo deve ser um CSV ou Parquet")

    try:
        # Ler arquivo baseado na extensão
        content = await file.read()
        
        if file.filename.endswith('.parquet'):
            # Para Parquet, usar BytesIO
            from io import BytesIO
            df = pd.read_parquet(BytesIO(content))
        else:
            # Para CSV, usar StringIO
            df = pd.read_csv(StringIO(content.decode('utf-8')))

        if df.empty:
            raise HTTPException(status_code=400, detail="Arquivo está vazio")

        # Criar tarefa de progresso
        task_id = progress_tracker.start_task(f"Processamento de {file.filename}")
        
        # Iniciar processamento em background
        background_tasks.add_task(process_csv_background, df, task_id)
        
        return TaskStartResponse(
            task_id=task_id,
            message=f"Processamento iniciado para {len(df)} registros"
        )
        
    except pd.errors.EmptyDataError:
        raise HTTPException(status_code=400, detail="Arquivo CSV está vazio ou corrompido")
    except Exception as e:
        logger.error(f"Erro ao processar CSV: {e}")
        raise HTTPException(status_code=500, detail=f"Erro ao processar CSV: {str(e)}")

@app.get("/task-status/{task_id}", response_model=TaskStatusResponse, tags=["Progresso"])
async def get_task_status(task_id: str):
    """
    Consulta o status de uma tarefa em andamento.

    Args:
        task_id: ID da tarefa

    Returns:
        TaskStatusResponse: Status atual da tarefa
    """
    task_info = progress_tracker.get_task_status(task_id)
    
    if not task_info:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    return TaskStatusResponse(
        task_id=task_info['id'],
        status=task_info['status'],
        progress=task_info['progress'],
        current_step=task_info['current_step'],
        total_steps=task_info['total_steps'],
        error=task_info.get('error'),
        result=task_info.get('result')
    )

@app.post("/predict-csv", response_model=BatchPredictionResponse, tags=["Predições"])
async def predict_csv_sync(file: UploadFile = File(...)):
    """
    Fazer predição síncrona via upload de arquivo CSV ou Parquet (para compatibilidade).
    Para arquivos grandes, use /predict-csv-start + /task-status/{task_id}

    Args:
        file: Arquivo CSV ou Parquet com dados das ARTs

    Returns:
        BatchPredictionResponse: Resultados das predições
    """
    # Para compatibilidade, manter endpoint síncrono para arquivos pequenos
    if not (file.filename.endswith('.csv') or file.filename.endswith('.parquet')):
        raise HTTPException(status_code=400, detail="Arquivo deve ser um CSV ou Parquet")

    try:
        content = await file.read()
        
        if file.filename.endswith('.parquet'):
            from io import BytesIO
            df = pd.read_parquet(BytesIO(content))
        else:
            df = pd.read_csv(StringIO(content.decode('utf-8')))

        if df.empty:
            raise HTTPException(status_code=400, detail="Arquivo está vazio")

        # Para arquivos grandes, recomendar uso do endpoint assíncrono
        if len(df) > 10000:
            raise HTTPException(
                status_code=413, 
                detail="Arquivo muito grande. Use /predict-csv-start para processamento assíncrono"
            )

        logger.info(f"Processamento síncrono de {len(df)} registros")

        # Usar processamento direto sem task tracking para compatibilidade
        if xgboost_pipeline and xgboost_pipeline.model is not None:
            predictions = xgboost_pipeline.predict_batch(df)
            
            resultados = []
            for i, pred in enumerate(predictions):
                row = df.iloc[i]
                art_id = str(row.get('Unnamed: 0', f'ART-{i+1:06d}'))

                resultado = PredictionResponse(
                    numero_art=art_id,
                    creasp=f"SP-{np.random.randint(100, 999)}",
                    probabilidade_fraude=round(pred['probability'], 4),
                    classificacao_percentual=f"{pred['percentage']}%",
                    nivel_risco=pred['risk_level'],
                    modelo_utilizado="XGBoost-REAL"
                )
                resultados.append(resultado)

            resumo_riscos = {
                "HIGH": sum(1 for r in resultados if r.nivel_risco == "HIGH"),
                "MEDIUM": sum(1 for r in resultados if r.nivel_risco == "MEDIUM"),
                "LOW": sum(1 for r in resultados if r.nivel_risco == "LOW"),
                "MINIMAL": sum(1 for r in resultados if r.nivel_risco == "MINIMAL")
            }

            return BatchPredictionResponse(
                total_registros=len(resultados),
                resultados=resultados,
                resumo_riscos=resumo_riscos
            )
        else:
            return mock_predict_batch(df, "XGBoost-MOCK")
            
    except Exception as e:
        logger.error(f"Erro no processamento síncrono: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/tasks", tags=["Progresso"])
async def list_all_tasks():
    """Lista todas as tarefas ativas e concluídas."""
    tasks = progress_tracker.tasks
    
    return {
        "tasks": tasks,
        "total": len(tasks),
        "active": sum(1 for t in tasks.values() if t.get('status') in ['started', 'processing']),
        "completed": sum(1 for t in tasks.values() if t.get('status') == 'completed'),
        "failed": sum(1 for t in tasks.values() if t.get('status') == 'failed'),
        "timestamp": time.time()
    }

@app.delete("/task/{task_id}", tags=["Progresso"])
async def cancel_task(task_id: str):
    """Cancela uma tarefa específica."""
    task_info = progress_tracker.get_task_status(task_id)
    
    if not task_info:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    
    if task_info["status"] in ['started', 'processing']:
        progress_tracker.fail_task(task_id, "Cancelada pelo usuário")
        return {"message": f"Tarefa {task_id} cancelada com sucesso"}
    else:
        raise HTTPException(
            status_code=400, 
            detail=f"Tarefa {task_id} não pode ser cancelada (status: {task_info['status']})"
        )

@app.delete("/tasks/cleanup", tags=["Progresso"])
async def cleanup_completed_tasks():
    """Remove tarefas concluídas da memória."""
    tasks = progress_tracker.tasks
    completed_tasks = [
        tid for tid, task in tasks.items() 
        if task.get('status') in ['completed', 'failed']
    ]
    
    for task_id in completed_tasks:
        del tasks[task_id]
    
    return {
        "message": f"{len(completed_tasks)} tarefas removidas",
        "removed_tasks": completed_tasks,
        "remaining_tasks": len(tasks)
    }

@app.get("/tasks/summary", tags=["Progresso"])
async def get_tasks_summary():
    """Resumo das tarefas por status."""
    tasks = progress_tracker.tasks
    
    summary = {
        "total": len(tasks),
        "by_status": {},
        "recent_completed": [],
        "active_tasks": []
    }
    
    for task_id, task in tasks.items():
        status = task.get('status', 'unknown')
        summary["by_status"][status] = summary["by_status"].get(status, 0) + 1
        
        if status == 'completed':
            summary["recent_completed"].append({
                "id": task_id,
                "name": task.get('name', 'Unknown'),
                "completed_at": task.get('end_time', 0)
            })
        elif status in ['started', 'processing']:
            summary["active_tasks"].append({
                "id": task_id,
                "name": task.get('name', 'Unknown'),
                "progress": task.get('progress', 0),
                "current_step": task.get('current_step', 'Unknown')
            })
    
    # Ordenar por tempo de conclusão (mais recentes primeiro)
    summary["recent_completed"].sort(key=lambda x: x["completed_at"], reverse=True)
    
    return summary

# Adicionar middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    import uvicorn
    print("Iniciando API de Detecção de Fraude - MLP e XGBoost INTEGRADOS")
    print("Documentação disponível em: http://localhost:8000/docs")
    print("Endpoints principais:")
    print(" - POST /predict-csv - Upload de CSV/Parquet para predições REAIS com XGBoost")
    print(" - GET /health - Status dos modelos")
    print(" - GET / - Informações da API")
    uvicorn.run(app, host="0.0.0.0", port=8000)
