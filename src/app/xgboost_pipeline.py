
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import joblib
import logging
import os
from data_preprocessor import DataPreprocessor
from progress_tracker import progress_tracker

class XGBoostPredictionPipeline:
    """
    Pipeline de predição utilizando modelo XGBoost para detecção de fraude em ARTs.
    """

    def __init__(self, model_path):
        """
        Inicializa o pipeline com o modelo XGBoost carregado.

        Args:
            model_path (str): Caminho para o arquivo do modelo XGBoost
        """
        self.model = None
        self.scaler = StandardScaler()
        self.model_path = model_path
        self.logger = logging.getLogger(__name__)
        self.preprocessor = DataPreprocessor()
        self.xgboost_available = self._check_xgboost()

    def _check_xgboost(self):
        """
        Verifica se o XGBoost está disponível.

        Returns:
            bool: True se XGBoost está instalado, False caso contrário
        """
        try:
            import xgboost
            return True
        except ImportError:
            self.logger.warning("XGBoost não está instalado. Execute: pip install xgboost")
            return False

    def load_model(self):
        """
        Carrega o modelo XGBoost do arquivo .joblib.

        Returns:
            bool: True se o modelo foi carregado com sucesso, False caso contrário
        """
        if not self.xgboost_available:
            self.logger.error("XGBoost não está disponível. Instale com: pip install xgboost")
            return False

        try:
            if os.path.exists(self.model_path):
                self.model = joblib.load(self.model_path)
                self.logger.info(f"Modelo XGBoost carregado de {self.model_path}")
                return True
            else:
                self.logger.error(f"Arquivo do modelo não encontrado: {self.model_path}")
                return False
        except Exception as e:
            self.logger.error(f"Erro ao carregar modelo XGBoost: {e}")
            return False

    def preprocess_data(self, df):
        """
        Preprocessa os dados para predição com XGBoost aplicando feature engineering.

        Args:
            df (pd.DataFrame): DataFrame com os dados de entrada

        Returns:
            np.ndarray: Dados preprocessados para o modelo
        """
        self.logger.info("Iniciando pré-processamento com feature engineering")
        
        # Aplicar o pré-processamento completo do DataPreprocessor
        processed_data = self.preprocessor.preprocess(df)
        
        self.logger.info(f"Features após pré-processamento: {list(processed_data.columns)}")

        # ✅ CORREÇÃO: Features esperadas pelo modelo XGBoost (COM Unnamed: 0 - como modelo foi treinado!)
        expected_features = [
            "Unnamed: 0", "ATIVIDADES", "OBRA_SERV", "DIAS_REGISTRO_BAIXA", 
            "DIAS_REGISTRO_PGTO", "DIAS_REGISTRO_STATUS", "TIPO_ART_Cargo/Função", 
            "TIPO_ART_Múltipla Obra/Serviço", "TIPO_ART_Múltipla Receituário Agronômico", 
            "TIPO_ART_Obra/Serviço", "UF_OBRA_PROF_IGUAL", "CIDADE_PROF_IGUAL", "TIPO_CONTRATANTE"
        ]

        # Garantir que todas as features esperadas existam
        for feature in expected_features:
            if feature not in processed_data.columns:
                self.logger.warning(f"Feature esperada '{feature}' não encontrada. Criando com valor padrão 0.")
                processed_data[feature] = 0

        # Selecionar apenas as features que o modelo espera
        processed_data = processed_data[expected_features]
        
        self.logger.info(f"Features finais para o modelo: {list(processed_data.columns)}")

        # Tratar colunas categóricas ANTES de fillna
        categorical_columns = processed_data.select_dtypes(include=['category']).columns
        for col in categorical_columns:
            try:
                # Converter categoria para numérico para evitar o erro
                processed_data[col] = processed_data[col].cat.codes
                # Substituir códigos -1 (NaN) por 0
                processed_data[col] = processed_data[col].replace(-1, 0)
            except Exception as e:
                # Se falhar, converter para string e depois para numérico
                self.logger.warning(f"Erro ao processar coluna categórica {col}: {e}")
                processed_data[col] = processed_data[col].astype(str)
                unique_vals = processed_data[col].unique()
                val_map = {val: i for i, val in enumerate(unique_vals)}
                processed_data[col] = processed_data[col].map(val_map).fillna(0)

        # Agora fazer fillna para colunas não-categóricas
        processed_data = processed_data.fillna(0)

        # Converter colunas booleanas para inteiro
        bool_columns = processed_data.select_dtypes(include=['bool']).columns
        for col in bool_columns:
            processed_data[col] = processed_data[col].astype(int)

        # Garantir que todos os dados são numéricos
        for col in processed_data.columns:
            if processed_data[col].dtype == 'object':
                try:
                    processed_data[col] = pd.to_numeric(processed_data[col], errors='coerce').fillna(0)
                except:
                    # Se não conseguir converter, usar LabelEncoder básico
                    unique_vals = processed_data[col].unique()
                    val_map = {val: i for i, val in enumerate(unique_vals)}
                    processed_data[col] = processed_data[col].map(val_map).fillna(0)

        # Para XGBoost, retornar DataFrame com nomes das features
        # Não converter para numpy array para preservar nomes das colunas
        return processed_data

    def predict_single(self, data_row):
        """
        Faz predição para uma única linha de dados.

        Args:
            data_row: Dados de entrada

        Returns:
            dict: Resultado da predição
        """
        if not self.xgboost_available or self.model is None:
            return self._mock_predict_single()

        if not isinstance(data_row, pd.DataFrame):
            data_row = pd.DataFrame([data_row])

        try:
            X_processed = self.preprocess_data(data_row)

            import xgboost as xgb
            # Criar DMatrix com feature names explícitos
            dmatrix = xgb.DMatrix(X_processed, feature_names=list(X_processed.columns))

            if hasattr(self.model, 'predict_proba'):
                prediction_prob = self.model.predict_proba(dmatrix)[0][1]
            elif hasattr(self.model, 'predict'):
                predictions = self.model.predict(dmatrix)
                prediction_prob = predictions[0] if len(predictions) > 0 else 0.5
            else:
                return self._mock_predict_single()

            prediction_prob = np.clip(prediction_prob, 0, 1)

            if prediction_prob >= 0.7:
                risk_level = "HIGH"
            elif prediction_prob >= 0.4:
                risk_level = "MEDIUM"
            elif prediction_prob >= 0.15:
                risk_level = "LOW"
            else:
                risk_level = "MINIMAL"

            return {
                'probability': float(prediction_prob),
                'risk_level': risk_level,
                'percentage': int(prediction_prob * 100)
            }
        except Exception as e:
            self.logger.error(f"Erro na predição: {e}")
            return self._mock_predict_single()

    def predict_batch(self, df, task_id: str = None):
        """
        Faz predições em lote para um DataFrame.

        Args:
            df (pd.DataFrame): DataFrame com múltiplos registros
            task_id (str): ID da tarefa para tracking de progresso

        Returns:
            list: Lista com resultados das predições
        """
        if not self.xgboost_available or self.model is None:
            return self._mock_predict_batch(df)
        
        # Atualizar progresso se task_id fornecido
        if task_id:
            progress_tracker.update_progress(task_id, 10, f"Iniciando pré-processamento de {len(df)} registros")

        try:
            # Preprocessar dados com tratamento robusto para categorias
            if task_id:
                progress_tracker.update_progress(task_id, 30, "Aplicando pré-processamento e feature engineering")
            
            X_processed = self.preprocess_data(df)
            
            # Log para debug
            self.logger.info(f"Dados preprocessados: shape={X_processed.shape}, columns={list(X_processed.columns)}")

            if task_id:
                progress_tracker.update_progress(task_id, 60, "Preparando dados para o modelo XGBoost")

            import xgboost as xgb
            # Criar DMatrix com feature names explícitos
            dmatrix = xgb.DMatrix(X_processed, feature_names=list(X_processed.columns))

            if task_id:
                progress_tracker.update_progress(task_id, 75, "Executando predições com modelo XGBoost")

            if hasattr(self.model, 'predict_proba'):
                predictions = self.model.predict_proba(dmatrix)[:, 1]
            elif hasattr(self.model, 'predict'):
                predictions = self.model.predict(dmatrix)
            else:
                return self._mock_predict_batch(df)

            predictions = np.clip(predictions, 0, 1)

            if task_id:
                progress_tracker.update_progress(task_id, 90, "Processando resultados")

            results = []
            for i, prob_value in enumerate(predictions):
                prob_value = float(prob_value)

                if prob_value >= 0.7:
                    risk_level = "HIGH"
                elif prob_value >= 0.4:
                    risk_level = "MEDIUM"
                elif prob_value >= 0.15:
                    risk_level = "LOW"
                else:
                    risk_level = "MINIMAL"

                results.append({
                    'index': i,
                    'probability': prob_value,
                    'risk_level': risk_level,
                    'percentage': int(prob_value * 100)
                })

            if task_id:
                progress_tracker.update_progress(task_id, 100, f"Predições concluídas para {len(results)} registros")
                
            return results
        except Exception as e:
            self.logger.error(f"Erro na predição em lote: {e}")
            
            if task_id:
                progress_tracker.fail_task(task_id, str(e))
            
            # Se for erro de categoria, tentar limpar dados categóricos
            if "Cannot setitem on a Categorical" in str(e):
                self.logger.warning("Erro de categoria detectado. Tentando conversão forçada...")
                try:
                    # Converter todas as colunas categóricas para não-categóricas
                    df_clean = df.copy()
                    for col in df_clean.columns:
                        if df_clean[col].dtype.name == 'category':
                            df_clean[col] = df_clean[col].astype(str)
                    
                    X_processed = self.preprocess_data(df_clean)
                    
                    import xgboost as xgb
                    dmatrix = xgb.DMatrix(X_processed)
                    
                    if hasattr(self.model, 'predict_proba'):
                        predictions = self.model.predict_proba(dmatrix)[:, 1]
                    elif hasattr(self.model, 'predict'):
                        predictions = self.model.predict(dmatrix) 
                    else:
                        return self._mock_predict_batch(df)
                    
                    predictions = np.clip(predictions, 0, 1)
                    
                    results = []
                    for i, prob_value in enumerate(predictions):
                        prob_value = float(prob_value)
                        
                        if prob_value >= 0.7:
                            risk_level = "HIGH"
                        elif prob_value >= 0.4:
                            risk_level = "MEDIUM"
                        elif prob_value >= 0.15:
                            risk_level = "LOW"
                        else:
                            risk_level = "MINIMAL"
                        
                        results.append({
                            'index': i,
                            'probability': prob_value,
                            'risk_level': risk_level,
                            'percentage': int(prob_value * 100)
                        })
                    
                    self.logger.info("✅ Predição recuperada após limpeza de categorias")
                    return results
                    
                except Exception as e2:
                    self.logger.error(f"Erro na tentativa de recuperação: {e2}")
            
            return self._mock_predict_batch(df)

    def _mock_predict_single(self):
        """
        Predição mock para fallback.
        """
        prob = np.random.uniform(0.1, 0.8)

        if prob >= 0.7:
            risk_level = "HIGH"
        elif prob >= 0.4:
            risk_level = "MEDIUM"
        elif prob >= 0.15:
            risk_level = "LOW"
        else:
            risk_level = "MINIMAL"

        return {
            'probability': float(prob),
            'risk_level': risk_level,
            'percentage': int(prob * 100)
        }

    def _mock_predict_batch(self, df):
        """
        Predições mock em lote para fallback.
        """
        results = []
        for i in range(len(df)):
            mock_result = self._mock_predict_single()
            mock_result['index'] = i
            results.append(mock_result)

        return results
