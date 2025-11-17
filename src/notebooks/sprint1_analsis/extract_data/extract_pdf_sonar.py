import os
import json
import fitz  # PyMuPDF
import pandas as pd
import requests

# Configuração da API Sonar
API_KEY = "COLOQUE AQUI"
URL_SONAR = "https://api.perplexity.ai/chat/completions"
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

PASTA_PDFS = "/Users/matheus.mendes/Documents/processos_compress"  # Atualize com o caminho correto

json_template = {
    "numero_auto": "", "os": "", "protocolo": "",
    "numero_art": "",
    "autuado_nome": "", "autuado_profissao": "", "creasp": "", "cpf": "",
    "endereco_rua": "", "endereco_bairro": "", "endereco_cidade": "",
    "endereco_uf": "", "endereco_cep": "",
    "atividade_irregular": "",
    "lei_infringida": "",
    "numero_lei": "",
    "valor_multa": "", "moeda": "BRL", "valor_multa_extenso": "",
    "prazo_defesa_dias": "", "data_lavratura": "",
    "local_lavratura": "", "agente_fiscal_nome": "",
    "agente_fiscal_reg": "", "unidade_fiscal": "",
    "foi_condenado": "",
    "tipo_nulidade": "",
    "observacoes": ""
}

def extrair_ultimas_paginas(caminho_pdf, proporcao=0.1):
    texto = ""
    with fitz.open(caminho_pdf) as doc:
        total_paginas = len(doc)
        paginas_pegar = max(1, int(total_paginas * proporcao))
        for p in range(total_paginas - paginas_pegar, total_paginas):
            texto += doc.load_page(p).get_text()
    return texto.strip()

def processar_com_sonar(texto):
    prompt = f"""
Extraia do texto abaixo as informações, respondendo EXCLUSIVAMENTE no formato JSON fornecido,
mantendo os nomes das chaves exatamente como estão e preenchendo com "" se não encontrado.

JSON de saída:
{json.dumps(json_template, ensure_ascii=False, indent=2)}

Regras:
- numero_lei: apenas dígitos e ponto e vírgula, ex: "5194;6496"
- foi_condenado: SIM, NAO ou ""
- Não mude estrutura nem adicione comentários.

Texto:
{texto}
"""
    payload = {
        "model": "sonar-pro",
        "messages": [
            {"role": "system", "content": "Você é um extrator de informações jurídicas altamente preciso e segue rigorosamente o formato solicitado."},
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(URL_SONAR, headers=HEADERS, json=payload)
    if response.status_code != 200:
        return json_template.copy() | {"observacoes": f"Erro na API Sonar: {response.status_code} - {response.text[:300]}"}

    resposta_json = response.json()

    try:
        conteudo = resposta_json["choices"][0]["message"]["content"].strip()
        dados_json = json.loads(conteudo)
    except (KeyError, IndexError, json.JSONDecodeError):
        dados_json = json_template.copy()
        if "choices" in resposta_json and len(resposta_json["choices"]) > 0:
            dados_json["observacoes"] = "Falha ao ler JSON. Resposta bruta: " + resposta_json["choices"][0]["message"]["content"][:300]
        else:
            dados_json["observacoes"] = "Resposta inesperada da API Sonar."

    return dados_json

def main():
    resultados = []
    for arquivo in os.listdir(PASTA_PDFS):
        if arquivo.lower().endswith(".pdf"):
            caminho_pdf = os.path.join(PASTA_PDFS, arquivo)
            print(f"Processando: {arquivo}...")
            texto = extrair_ultimas_paginas(caminho_pdf)
            dados = processar_com_sonar(texto)
            dados["arquivo_origem"] = arquivo
            resultados.append(dados)

    df = pd.DataFrame(resultados)
    df.to_csv("resultados_final.csv", index=False, encoding="utf-8-sig")
    print("✅ Processamento concluído! Resultado salvo em resultados_final.csv")

if __name__ == "__main__":
    main()
