import re
import math
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, Any, List, Tuple

# Configurações globais
UF_VALIDAS = set([
    "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", 
    "MG", "PA", "PB", "PR", "PE", "PI", "RJ", "RN", "RS", "RO", "RR", "SC", 
    "SP", "SE", "TO"
])

MOTIVOS_BAIXA_SUSPEITOS = [
    "distrato", "desacordo", "rescis", "interrup", "cancel", "conclu"
]

class RuleBasedPredictor:
    """
    Preditor baseado em regras para análise de fraude em ARTs.
    Baseado no modelo rule-based desenvolvido no notebook.
    """
    
    def __init__(self):
        # Pesos das regras (podem ser calibrados)
        self.pesos = {
            "R1_vl_irrisorio": 2.0,
            "R2_baixa_precoce": 3.0,
            "R3_datas_inconsist": 4.0,
            "R4_end_invalido": 2.5,
            "R5_duplicada_dia": 3.5,
            "R6_fluxo_intenso": 3.0,
        }
        
        # Limiares padrão
        self.limiares = {
            "vl_irrisorio": 50.0,
            "dias_baixa_precoce": 7,
            "fluxo_thr_qtd": 10,
            "fluxo_thr_cidades": 3,
            "fluxo_thr_ufs": 1,
        }
        
        # Baseline calibrado para o sigmoid
        self.base_logit = -2.0  # Equivale a ~12% de probabilidade base
    
    def _to_dt(self, s):
        """Converte para datetime de forma tolerante."""
        if pd.isna(s):
            return pd.NaT
        try:
            if isinstance(s, str):
                return pd.to_datetime(s, errors="coerce", dayfirst=False)
            return pd.to_datetime(s, errors="coerce")
        except:
            return pd.NaT
    
    def _only_digits(self, s):
        """Extrai apenas dígitos de uma string."""
        if pd.isna(s):
            return ""
        return re.sub(r"\D+", "", str(s))
    
    def _norm_txt(self, s):
        """Normaliza texto."""
        if pd.isna(s):
            return ""
        s = str(s).strip().upper()
        s = re.sub(r"\s+", " ", s)
        return s
    
    def _sigmoid(self, x):
        """Função sigmoid para conversão de score em probabilidade."""
        return 1 / (1 + np.exp(-np.clip(x, -500, 500)))
    
    def regra_endereco_invalido(self, art_data: Dict[str, Any]) -> bool:
        """R4: Campos essenciais de obra inválidos/ausentes."""
        # CEP inválido
        cep = self._only_digits(art_data.get("CEP_OBRA", ""))
        if len(cep) != 8 or cep == "00000000":
            return True
        
        # UF inválida
        uf = str(art_data.get("UF_OBRA", "")).upper().strip()
        if uf not in UF_VALIDAS:
            return True
        
        # Cidade vazia
        cidade = str(art_data.get("CIDADE_OBRA", "")).strip()
        if not cidade:
            return True
        
        # Endereço com padrões ruins
        endereco = str(art_data.get("ENDERECO_OBRA", "")).upper()
        padroes_ruins = ["S/N", "SN", "SEM NUM", "NAO INFORMADO", "N.I", "DESCONHECIDO", "IGNORADO"]
        for padrao in padroes_ruins:
            if padrao in endereco:
                return True
        
        return False
    
    def regra_inconsistencia_datas(self, art_data: Dict[str, Any]) -> bool:
        """R3: Data de baixa anterior à data de registro."""
        dt_registro = self._to_dt(art_data.get("DT_REGISTRO_ART"))
        dt_baixa = self._to_dt(art_data.get("DT_BAIXA"))
        
        if pd.isna(dt_registro) or pd.isna(dt_baixa):
            return False
        
        return dt_baixa < dt_registro
    
    def regra_baixa_precoce(self, art_data: Dict[str, Any]) -> bool:
        """R2: Baixa muito rápida com motivo suspeito."""
        dt_registro = self._to_dt(art_data.get("DT_REGISTRO_ART"))
        dt_baixa = self._to_dt(art_data.get("DT_BAIXA"))
        
        if pd.isna(dt_registro) or pd.isna(dt_baixa):
            return False
        
        dias_diff = (dt_baixa - dt_registro).days
        if dias_diff < 0 or dias_diff > self.limiares["dias_baixa_precoce"]:
            return False
        
        # Verificar motivo suspeito
        motivo = str(art_data.get("MOTIVO_BAIXA", "")).lower()
        return any(suspeito in motivo for suspeito in MOTIVOS_BAIXA_SUSPEITOS)
    
    def regra_valor_irrisorio(self, art_data: Dict[str, Any]) -> bool:
        """R1: Valor pago muito baixo."""
        try:
            valor = float(art_data.get("VL_PAGO", 0))
            return valor <= self.limiares["vl_irrisorio"] and valor > 0
        except (ValueError, TypeError):
            return False
    
    def regra_campos_obrigatorios(self, art_data: Dict[str, Any]) -> bool:
        """Verifica se campos obrigatórios estão preenchidos."""
        campos_obrigatorios = [
            "TIPO_ART_Cargo/Função",
            "CIDADE_PROF", 
            "CIDADE_OBRA",
            "OBRA_SERV",
            "TIPO_CONTRATANTE",
            "ATIVIDADES",
            "UF_OBRA", 
            "UF_PROF",
            "TIPO_ART_Obra/Serviço"
        ]
        
        for campo in campos_obrigatorios:
            valor = str(art_data.get(campo, "")).strip()
            if not valor:
                return True  # Campo obrigatório vazio é suspeito
        
        return False
    
    def regra_uf_inconsistente(self, art_data: Dict[str, Any]) -> bool:
        """Verifica inconsistências entre UFs."""
        uf_prof = str(art_data.get("UF_PROF", "")).upper().strip()
        uf_obra = str(art_data.get("UF_OBRA", "")).upper().strip()
        
        # Se ambas estão preenchidas e são diferentes, pode ser suspeito
        # (dependendo do contexto do negócio)
        if uf_prof and uf_obra and uf_prof != uf_obra:
            # Para este exemplo, consideramos suspeito apenas se a distância for muito grande
            # Esta é uma simplificação - poderia usar uma matriz de distâncias reais
            ufs_distantes = [
                ("AC", "RS"), ("AC", "SC"), ("AC", "PR"), ("AC", "SP"), ("AC", "RJ"),
                ("AM", "RS"), ("AM", "SC"), ("AM", "PR"), ("AM", "SP"), ("AM", "RJ"),
                ("RR", "RS"), ("RR", "SC"), ("RR", "PR"), ("RR", "SP"), ("RR", "RJ"),
            ]
            return (uf_prof, uf_obra) in ufs_distantes or (uf_obra, uf_prof) in ufs_distantes
        
        return False
    
    def aplicar_regras(self, art_data: Dict[str, Any]) -> Dict[str, Any]:
        """Aplica todas as regras a uma ART e retorna os resultados."""
        regras_resultado = {}
        
        # Aplicar cada regra
        regras_resultado["R1_vl_irrisorio"] = self.regra_valor_irrisorio(art_data)
        regras_resultado["R2_baixa_precoce"] = self.regra_baixa_precoce(art_data)
        regras_resultado["R3_datas_inconsist"] = self.regra_inconsistencia_datas(art_data)
        regras_resultado["R4_end_invalido"] = self.regra_endereco_invalido(art_data)
        regras_resultado["R5_campos_obrig"] = self.regra_campos_obrigatorios(art_data)
        regras_resultado["R6_uf_inconsist"] = self.regra_uf_inconsistente(art_data)
        
        return regras_resultado
    
    def calcular_score(self, regras_resultado: Dict[str, bool]) -> float:
        """Calcula o score agregado baseado nas regras acionadas."""
        score = self.base_logit
        
        for regra, acionada in regras_resultado.items():
            if acionada and regra in self.pesos:
                score += self.pesos[regra]
        
        return score
    
    def predict_single(self, art_data: Dict[str, Any]) -> Dict[str, Any]:
        """Predição para uma única ART."""
        # Aplicar regras
        regras_resultado = self.aplicar_regras(art_data)
        
        # Calcular score
        score_logit = self.calcular_score(regras_resultado)
        
        # Converter para probabilidade
        prob_fraude = float(self._sigmoid(score_logit))
        
        # Identificar regras acionadas
        regras_acionadas = [regra for regra, acionada in regras_resultado.items() if acionada]
        
        # Calcular classificação
        if prob_fraude >= 0.7:
            classificacao = "ALTO RISCO"
            cor = "🔴"
        elif prob_fraude >= 0.4:
            classificacao = "MÉDIO RISCO" 
            cor = "🟡"
        else:
            classificacao = "BAIXO RISCO"
            cor = "🟢"
        
        resultado = {
            "prob_fraude": prob_fraude,
            "score_logit": score_logit,
            "classificacao": classificacao,
            "cor": cor,
            "regras_acionadas": regras_acionadas,
            "detalhes_regras": regras_resultado,
            "total_regras_acionadas": len(regras_acionadas)
        }
        
        return resultado

def predict_rule_based(art_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Função principal para predição baseada em regras.
    
    Args:
        art_data: Dicionário com os dados da ART
        
    Returns:
        Dicionário com o resultado da predição
    """
    predictor = RuleBasedPredictor()
    return predictor.predict_single(art_data)

def format_rule_explanation(regra: str) -> str:
    """Formata explicação das regras para exibição."""
    explicacoes = {
        "R1_vl_irrisorio": "Valor pago muito baixo (possível subfaturamento)",
        "R2_baixa_precoce": "ART baixada muito rapidamente com motivo suspeito",
        "R3_datas_inconsist": "Data de baixa anterior à data de registro",
        "R4_end_invalido": "Endereço da obra inválido ou incompleto",
        "R5_campos_obrig": "Campos obrigatórios não preenchidos",
        "R6_uf_inconsist": "UFs do profissional e obra muito distantes"
    }
    
    return explicacoes.get(regra, regra)

# Exemplo de uso para teste
if __name__ == "__main__":
    # Dados de teste
    art_teste = {
        "DT_REGISTRO_ART": "2024-01-15",
        "DT_BAIXA": "2024-01-16",
        "MOTIVO_BAIXA": "cancelamento",
        "VL_PAGO": 25.0,
        "UF_OBRA": "SP",
        "UF_PROF": "AC",
        "CIDADE_OBRA": "São Paulo",
        "CIDADE_PROF": "Rio Branco",
        "CEP_OBRA": "01234567",
        "ENDERECO_OBRA": "Rua Teste, 123",
        "TIPO_ART_Cargo/Função": "Arquiteto",
        "OBRA_SERV": "Projeto Residencial",
        "TIPO_CONTRATANTE": "Pessoa Física",
        "ATIVIDADES": "Projeto arquitetônico",
        "TIPO_ART_Obra/Serviço": "Projeto"
    }
    
    resultado = predict_rule_based(art_teste)
    print(f"Probabilidade de fraude: {resultado['prob_fraude']:.2%}")
    print(f"Classificação: {resultado['classificacao']}")
    print(f"Regras acionadas: {resultado['regras_acionadas']}")