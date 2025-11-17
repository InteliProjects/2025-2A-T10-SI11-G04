import pandas as pd
import numpy as np
import re
import warnings
from typing import Dict, Any, Optional
import logging

# Configurações
warnings.filterwarnings("ignore")

class DataPreprocessor:
    """
    Classe para pré-processamento de dados ARTs baseada no notebook.
    Aplica as mesmas transformações que foram usadas no treinamento do modelo.
    """
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
    
    def preprocess(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Pré-processamento EXATO conforme o notebook de treinamento.
        Segue exatamente os mesmos passos do Modelo_XGBoost_Aprimorado.ipynb
        """
        self.logger.info("🔄 Iniciando pré-processamento EXATO conforme notebook de treinamento")
        
        df_processed = df.copy()
        
        # ✅ 1. REMOVER Unnamed: 0 (CRÍTICO - como no notebook!)
        drop_cols = [c for c in df_processed.columns if c.lower().startswith("unnamed")]
        if drop_cols:
            df_processed = df_processed.drop(columns=drop_cols, errors="ignore")
            self.logger.info(f"🗑️ Removidas colunas Unnamed: {drop_cols}")
        
        # ✅ 2. Normalizar títulos (se existe)
        if "TITULO_PRINCIPAL" in df_processed.columns:
            df_processed = self.normalizar_titulos(df_processed, "TITULO_PRINCIPAL")
        
        # ✅ 3. Remover duplicatas
        len_antes = len(df_processed)
        df_processed = df_processed.drop_duplicates()
        self.logger.info(f"🔄 Duplicatas removidas: {len_antes - len(df_processed)} registros")
        
        # ✅ 4. Processar datas
        colunas_data = ["DT_REGISTRO_ART", "DT_PGTO", "DT_BAIXA", "DT_STATUS_ART"]
        df_processed = self.transformar_data(df_processed, colunas_data)
        
        # ✅ 5. Criar diferenças de tempo
        df_processed = self.criar_diferencas_tempo(df_processed)
        
        # ✅ 6. Get_dummies TIPO_ART (EXATO como notebook)
        if "TIPO_ART" in df_processed.columns:
            dummy_df = pd.get_dummies(df_processed["TIPO_ART"], prefix="TIPO_ART")
            df_processed = pd.concat([df_processed, dummy_df], axis=1)
            self.logger.info(f"📊 TIPO_ART dummies criadas: {dummy_df.columns.tolist()}")
            
            # Garantir colunas esperadas pelo modelo
            expected_tipo_art = [
                "TIPO_ART_Cargo/Função",
                "TIPO_ART_Múltipla Obra/Serviço", 
                "TIPO_ART_Múltipla Receituário Agronômico",
                "TIPO_ART_Obra/Serviço"
            ]
            for col in expected_tipo_art:
                if col not in df_processed.columns:
                    df_processed[col] = 0
                    self.logger.info(f"➕ Coluna TIPO_ART criada: {col}")
        
        # ✅ 7. Filtrar anos >= 2019 (se possível)
        if "DT_REGISTRO_ART" in df_processed.columns:
            len_antes = len(df_processed)
            df_processed = df_processed[df_processed["DT_REGISTRO_ART"].dt.year >= 2019]
            self.logger.info(f"📅 Filtrados registros >= 2019: {len_antes} -> {len(df_processed)}")
        
        # ✅ 8. Remover duplicados por NR_ART (se existe)
        if "NR_ART" in df_processed.columns:
            len_antes = len(df_processed)
            df_processed = df_processed.drop_duplicates(subset=["NR_ART"], keep="first")
            self.logger.info(f"🔢 Duplicados NR_ART removidos: {len_antes} -> {len(df_processed)}")
        
        # ✅ 9. GARANTIR que Unnamed: 0 existe (modelo foi treinado COM ela!)
        if 'Unnamed: 0' not in df_processed.columns:
            df_processed['Unnamed: 0'] = df_processed.index
            self.logger.info("📋 Coluna 'Unnamed: 0' criada usando o índice do DataFrame")
        
        # ✅ 10. Criar features de comparação
        df_processed = self.criar_features_comparacao(df_processed)
        
        # ✅ 11. TITULO_PRINCIPAL como categoria + código (EXATO do notebook)
        if "TITULO_PRINCIPAL" in df_processed.columns:
            df_processed["TITULO_PRINCIPAL"] = df_processed["TITULO_PRINCIPAL"].astype("category").cat.codes + 1
            self.logger.info("📝 TITULO_PRINCIPAL codificado como category.cat.codes + 1")
        
        # ✅ 11. Criar coluna FRAUDE (sempre 0 para predição)
        if "FRAUDE" not in df_processed.columns:
            df_processed["FRAUDE"] = 0
            self.logger.info("🎯 Coluna FRAUDE criada (valor 0 para predição)")
        
        # ✅ 12. Processar ATIVIDADES (MÉTODO EXATO DO NOTEBOOK)
        if "ATIVIDADES" in df_processed.columns:
            df_processed = self.excluir_linhas_multivalor(df_processed, 'ATIVIDADES', sep=',', manter_vazios=True)
            df_processed["ATIVIDADES"] = df_processed["ATIVIDADES"].astype("category").cat.codes + 1
            self.logger.info("🏗️ ATIVIDADES processado: category.cat.codes + 1")
        else:
            df_processed["ATIVIDADES"] = 0
            self.logger.info("🏗️ ATIVIDADES criado com valor 0")
        
        # ✅ 13. Processar OBRA_SERV (MÉTODO EXATO DO NOTEBOOK)  
        if "OBRA_SERV" in df_processed.columns:
            df_processed["OBRA_SERV"] = df_processed["OBRA_SERV"].apply(self.limpar_stopwords)
            df_processed = self.excluir_linhas_multivalor(df_processed, "OBRA_SERV", sep=',', manter_vazios=True)
            df_processed["OBRA_SERV"] = df_processed["OBRA_SERV"].astype("category").cat.codes + 1
            self.logger.info("🏢 OBRA_SERV processado: stopwords + category.cat.codes + 1")
        else:
            df_processed["OBRA_SERV"] = 0
            self.logger.info("🏢 OBRA_SERV criado com valor 0")
        
        # ✅ 14. Processar CONTRATANTE
        df_processed = self.processar_contratante(df_processed)
        
        # ✅ 15. Remover colunas que foram dropadas no notebook final
        colunas_drop = [
            "NR_ART", "CREASP", "ENDERECO_PROF", "BAIRRO_PROF", "CEP_PROF", "UF_PROF",
            "TITULO_PRINCIPAL", "NR_EMP", "UNIDADE_GRE_EMP", "ENDERECO_EMP", "BAIRRO_EMP",
            "CEP_EMP", "CIDADE_EMP", "UF_EMP", "DT_REGISTRO_ART", "TIPO_ART", "VL_PAGO",
            "DT_PGTO", "DT_BAIXA", "MOTIVO_BAIXA", "ENDERECO_OBRA", "BAIRRO_OBRA",
            "CIDADE_OBRA", "UF_OBRA", "CEP_OBRA", "DT_STATUS_ART", "UNIDADE_GRE_PROF",
            "CIDADE_PROF", "UNIDADE_GRE_OBRA", "STATUS_ART", "OBSERVACAO_ART",
            "CONTRATANTE"
        ]
        df_processed = df_processed.drop(columns=colunas_drop, errors="ignore")
        self.logger.info(f"🗑️ Colunas removidas conforme notebook: {len(colunas_drop)} colunas")
        
        # ✅ 16. Garantir ordem exata das colunas finais (COM Unnamed: 0 - como modelo foi treinado!)
        expected_features = [
            'Unnamed: 0', 'ATIVIDADES', 'OBRA_SERV', 'DIAS_REGISTRO_BAIXA', 'DIAS_REGISTRO_PGTO', 
            'DIAS_REGISTRO_STATUS', 'TIPO_ART_Cargo/Função', 'TIPO_ART_Múltipla Obra/Serviço', 
            'TIPO_ART_Múltipla Receituário Agronômico', 'TIPO_ART_Obra/Serviço', 
            'UF_OBRA_PROF_IGUAL', 'CIDADE_PROF_IGUAL', 'TIPO_CONTRATANTE'
        ]
        
        # Garantir que todas existam
        for feature in expected_features:
            if feature not in df_processed.columns:
                df_processed[feature] = 0
                self.logger.info(f"➕ Feature criada com valor 0: {feature}")
        
        # Manter apenas as esperadas (SEM FRAUDE para predição)
        df_final = df_processed[expected_features].copy()
        
        self.logger.info(f"✅ Pré-processamento concluído: {len(df_final)} registros, {len(df_final.columns)} features")
        self.logger.info(f"📋 Features finais: {df_final.columns.tolist()}")
        
        # ✅ Logs detalhados para diagnóstico
        for col in df_final.columns:
            if df_final[col].dtype in ['int64', 'float64']:
                min_val, max_val, mean_val = df_final[col].min(), df_final[col].max(), df_final[col].mean()
                self.logger.info(f"📊 {col}: min={min_val}, max={max_val}, mean={mean_val:.2f}")
            else:
                unique_count = df_final[col].nunique()
                self.logger.info(f"📊 {col}: {unique_count} valores únicos, dtype={df_final[col].dtype}")
        
        return df_final
        
    def normalizar_titulos(self, df: pd.DataFrame, coluna: str) -> pd.DataFrame:
        """Normaliza títulos removendo acentos e padronizando gênero."""
        def padronizar(titulo):
            if not isinstance(titulo, str):
                return titulo
            try:
                import unidecode
                # Remove acentos e coloca em minúsculo
                t = unidecode.unidecode(titulo).lower().strip()
                
                # Substitui os casos de feminino -> masculino no início
                if t.startswith("engenheira"):
                    t = t.replace("engenheira", "engenheiro", 1)
                elif t.startswith("tecnica "):  # com espaço depois
                    t = t.replace("tecnica", "tecnico", 1)
                elif t.startswith("tecnologa"):
                    t = t.replace("tecnologa", "tecnologo", 1)
                
                return t
            except ImportError:
                self.logger.warning("unidecode não disponível, usando título original")
                return titulo
        
        df[coluna] = df[coluna].apply(padronizar)
        return df

    def transformar_data(self, df: pd.DataFrame, colunas_data: list) -> pd.DataFrame:
        """Converte colunas para datetime, forçando erros para NaT."""
        df = df.copy()
        for col in colunas_data:
            if col in df.columns:
                # Se for categorical, converter para string primeiro
                if df[col].dtype == 'category':
                    df[col] = df[col].astype(str)
                df[col] = pd.to_datetime(df[col], errors="coerce")
        return df

    def criar_diferencas_tempo(self, df: pd.DataFrame) -> pd.DataFrame:
        """Cria diferenças em dias entre as datas."""
        df = df.copy()
        
        # Garantir que as colunas de data existam e sejam datetime
        date_columns = ["DT_BAIXA", "DT_REGISTRO_ART", "DT_PGTO", "DT_STATUS_ART"]
        for col in date_columns:
            if col not in df.columns:
                df[col] = pd.NaT
            else:
                # Garantir que seja datetime, não categorical
                if df[col].dtype == 'category':
                    df[col] = df[col].astype(str)
                df[col] = pd.to_datetime(df[col], errors="coerce")
        
        # ✅ CORREÇÃO: Diferenças de tempo mais robustas
        try:
            df["DIAS_REGISTRO_BAIXA"] = (df["DT_BAIXA"] - df["DT_REGISTRO_ART"]).dt.days
            # ✅ Valores negativos ou muito grandes podem ser suspeitos
            df["DIAS_REGISTRO_BAIXA"] = df["DIAS_REGISTRO_BAIXA"].clip(lower=-365, upper=3650).fillna(0)
        except Exception as e:
            self.logger.warning(f"Erro ao calcular DIAS_REGISTRO_BAIXA: {e}")
            df["DIAS_REGISTRO_BAIXA"] = 0
            
        try:
            df["DIAS_REGISTRO_PGTO"] = (df["DT_PGTO"] - df["DT_REGISTRO_ART"]).dt.days
            df["DIAS_REGISTRO_PGTO"] = df["DIAS_REGISTRO_PGTO"].clip(lower=-365, upper=3650).fillna(0)
        except Exception as e:
            self.logger.warning(f"Erro ao calcular DIAS_REGISTRO_PGTO: {e}")
            df["DIAS_REGISTRO_PGTO"] = 0
            
        try:
            df["DIAS_REGISTRO_STATUS"] = (df["DT_STATUS_ART"] - df["DT_REGISTRO_ART"]).dt.days
            df["DIAS_REGISTRO_STATUS"] = df["DIAS_REGISTRO_STATUS"].clip(lower=-365, upper=3650).fillna(0)
        except Exception as e:
            self.logger.warning(f"Erro ao calcular DIAS_REGISTRO_STATUS: {e}")
            df["DIAS_REGISTRO_STATUS"] = 0
        
        return df

    def excluir_linhas_multivalor(self, df: pd.DataFrame, coluna: str, sep: str = ',', manter_vazios: bool = True) -> pd.DataFrame:
        """
        Remove linhas onde 'coluna' possui MAIS DE UM valor (valores separados por vírgula).
        - manter_vazios=True: mantém linhas vazias/NaN (0 valores). Se False, remove.
        """
        if coluna not in df.columns:
            return df
        
        # Se for categórica, converter para string primeiro
        if df[coluna].dtype == 'category':
            s = df[coluna].astype(str)
        else:
            s = df[coluna].fillna('').astype(str)

        # conta apenas tokens não vazios após strip
        contagem = s.apply(lambda x: sum(1 for t in x.split(sep) if t.strip() != ''))

        if manter_vazios:
            mask = contagem <= 1   # mantém 0 ou 1 valor
        else:
            mask = contagem == 1   # mantém exatamente 1 valor

        return df[mask].copy()

    def limpar_stopwords(self, texto):
        """Remove stopwords portuguesas do texto."""
        if not isinstance(texto, str):
            return texto
        try:
            import nltk
            from nltk.corpus import stopwords
            
            # Baixa stopwords se necessário
            try:
                stop_words = set(stopwords.words("portuguese"))
            except LookupError:
                nltk.download("stopwords", quiet=True)
                stop_words = set(stopwords.words("portuguese"))
            
            # Deixa em minúsculo, remove pontuação e separa em tokens
            tokens = re.findall(r"\b\w+\b", texto.lower())
            # Remove stopwords
            tokens_filtrados = [t for t in tokens if t not in stop_words]
            return " ".join(tokens_filtrados)
        except ImportError:
            self.logger.warning("NLTK não disponível, retornando texto original")
            return texto

    def processar_tipo_art_dummies(self, df: pd.DataFrame) -> pd.DataFrame:
        """Cria variáveis dummy para TIPO_ART."""
        df = df.copy()
        
        if "TIPO_ART" in df.columns:
            # Cria dummies
            dummies = pd.get_dummies(df["TIPO_ART"], prefix="TIPO_ART")
            df = pd.concat([df, dummies], axis=1)
        else:
            # Se não existe TIPO_ART, cria colunas padrão com 0
            expected_tipos = [
                "TIPO_ART_Cargo/Função",
                "TIPO_ART_Múltipla Obra/Serviço", 
                "TIPO_ART_Múltipla Receituário Agronômico",
                "TIPO_ART_Obra/Serviço"
            ]
            for tipo in expected_tipos:
                df[tipo] = 0
                
        return df

    def processar_contratante(self, df: pd.DataFrame) -> pd.DataFrame:
        """Processa coluna CONTRATANTE para criar TIPO_CONTRATANTE."""
        df = df.copy()
        
        if "CONTRATANTE" in df.columns:
            df["TIPO_CONTRATANTE"] = df["CONTRATANTE"].apply(
                lambda x: 1 if isinstance(x, str) and x.startswith("UsuarioPF") else
                          2 if isinstance(x, str) and x.startswith("UsuarioPJ") else 0
            )
        else:
            df["TIPO_CONTRATANTE"] = 0
            
        return df

    def processar_colunas_categoricas(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        MÉTODO REMOVIDO - processamento categórico agora é feito diretamente no preprocess()
        usando o método EXATO do notebook: .astype("category").cat.codes + 1
        """
        # Este método não é mais usado - mantido para compatibilidade
        self.logger.info("⚠️ Método processar_colunas_categoricas() não é mais usado")
        return df

    def criar_features_comparacao(self, df: pd.DataFrame) -> pd.DataFrame:
        """Cria features de comparação entre UF e cidades."""
        df = df.copy()
        
        # UF_OBRA_PROF_IGUAL
        if "UF_OBRA" in df.columns and "UF_PROF" in df.columns:
            try:
                # Converter para string para evitar problemas com categoricals
                uf_obra = df["UF_OBRA"].astype(str) if df["UF_OBRA"].dtype == 'category' else df["UF_OBRA"]
                uf_prof = df["UF_PROF"].astype(str) if df["UF_PROF"].dtype == 'category' else df["UF_PROF"]
                df["UF_OBRA_PROF_IGUAL"] = (uf_obra == uf_prof).astype(int)
            except Exception as e:
                self.logger.warning(f"Erro ao comparar UF_OBRA e UF_PROF: {e}")
                df["UF_OBRA_PROF_IGUAL"] = 0
        else:
            df["UF_OBRA_PROF_IGUAL"] = 0

        # CIDADE_PROF_IGUAL  
        if "CIDADE_PROF" in df.columns and "CIDADE_OBRA" in df.columns:
            try:
                # Converter para string para evitar problemas com categoricals
                cidade_prof = df["CIDADE_PROF"].astype(str) if df["CIDADE_PROF"].dtype == 'category' else df["CIDADE_PROF"]
                cidade_obra = df["CIDADE_OBRA"].astype(str) if df["CIDADE_OBRA"].dtype == 'category' else df["CIDADE_OBRA"]
                df["CIDADE_PROF_IGUAL"] = (cidade_prof == cidade_obra).astype(int)
            except Exception as e:
                self.logger.warning(f"Erro ao comparar CIDADE_PROF e CIDADE_OBRA: {e}")
                df["CIDADE_PROF_IGUAL"] = 0
        else:
            df["CIDADE_PROF_IGUAL"] = 0

        return df

    def processar_titulo_principal(self, df: pd.DataFrame) -> pd.DataFrame:
        """Processa TITULO_PRINCIPAL para códigos categóricos."""
        df = df.copy()
        
        if "TITULO_PRINCIPAL" in df.columns:
            try:
                # Converter categórica para string se necessário
                if df["TITULO_PRINCIPAL"].dtype == 'category':
                    df["TITULO_PRINCIPAL"] = df["TITULO_PRINCIPAL"].astype(str)
                
                df = self.normalizar_titulos(df, "TITULO_PRINCIPAL")
                df["TITULO_PRINCIPAL"] = df["TITULO_PRINCIPAL"].astype("category").cat.codes + 1
            except Exception as e:
                self.logger.warning(f"Erro ao processar TITULO_PRINCIPAL: {e}")
                df["TITULO_PRINCIPAL"] = 0
        
        return df

    def garantir_features_esperadas(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        MÉTODO REMOVIDO - garantia de features agora é feita diretamente no preprocess()
        seguindo exatamente o notebook (SEM Unnamed: 0!)
        """
        # Este método não é mais usado - mantido para compatibilidade
        self.logger.info("⚠️ Método garantir_features_esperadas() não é mais usado")
        return df

    def aplicar_preprocessamento_completo(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Aplica todo o pipeline de pré-processamento baseado no notebook.
        
        Args:
            df: DataFrame original com dados brutos
            
        Returns:
            DataFrame processado pronto para o modelo XGBoost
        """
        self.logger.info(f"Iniciando pré-processamento com {len(df)} registros")
        
        df_processed = df.copy()
        
        # 1. Normalizar títulos
        df_processed = self.processar_titulo_principal(df_processed)
        
        # 2. Remover duplicados
        df_processed = df_processed.drop_duplicates()
        
        # 3. Transformar datas
        colunas_data = ["DT_REGISTRO_ART", "DT_PGTO", "DT_BAIXA", "DT_STATUS_ART"]
        df_processed = self.transformar_data(df_processed, colunas_data)
        
        # 4. Criar diferenças de tempo
        df_processed = self.criar_diferencas_tempo(df_processed)
        
        # 5. Processar TIPO_ART (dummies)
        df_processed = self.processar_tipo_art_dummies(df_processed)
        
        # 6. Criar features de comparação
        df_processed = self.criar_features_comparacao(df_processed)
        
        # 7. Processar CONTRATANTE
        df_processed = self.processar_contratante(df_processed)
        
        # 8. Processar colunas categóricas
        df_processed = self.processar_colunas_categoricas(df_processed)
        
        # 9. Garantir todas as features esperadas
        df_processed = self.garantir_features_esperadas(df_processed)
        
        # 10. Selecionar apenas as colunas necessárias para o modelo
        model_features = [
            "Unnamed: 0", "ATIVIDADES", "OBRA_SERV", "DIAS_REGISTRO_BAIXA", 
            "DIAS_REGISTRO_PGTO", "DIAS_REGISTRO_STATUS", "TIPO_ART_Cargo/Função", 
            "TIPO_ART_Múltipla Obra/Serviço", "TIPO_ART_Múltipla Receituário Agronômico", 
            "TIPO_ART_Obra/Serviço", "UF_OBRA_PROF_IGUAL", "CIDADE_PROF_IGUAL", "TIPO_CONTRATANTE"
        ]
        
        # Manter apenas colunas que existem
        available_features = [col for col in model_features if col in df_processed.columns]
        df_final = df_processed[available_features].copy()
        
        self.logger.info(f"Pré-processamento concluído: {len(df_final)} registros, {len(df_final.columns)} features")
        self.logger.info(f"Features finais: {list(df_final.columns)}")
        
        return df_final