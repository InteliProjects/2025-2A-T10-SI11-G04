#!/usr/bin/env python3
"""
Script para recuperar resultados de análises concluídas
"""

import requests
import json
import pandas as pd
import os
from datetime import datetime
from typing import Optional, Dict, Any

def get_task_results(task_id: str, api_url: str = "http://localhost:8000") -> Optional[Dict[str, Any]]:
    """Recupera resultados de uma tarefa específica."""
    try:
        response = requests.get(f"{api_url}/task-status/{task_id}", timeout=10)
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            print(f"❌ Tarefa {task_id} não encontrada")
        else:
            print(f"❌ Erro HTTP {response.status_code}: {response.text}")
        return None
    except Exception as e:
        print(f"❌ Erro ao consultar tarefa: {e}")
        return None

def save_task_results(task_data: Dict[str, Any], output_dir: str = "results") -> bool:
    """Salva resultados de uma tarefa em arquivos."""
    task_id = task_data.get('task_id', 'unknown')
    result = task_data.get('result')
    
    if not result:
        print(f"⚠️ Tarefa {task_id} não possui resultados")
        return False
    
    try:
        # Criar diretório se não existir
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        task_short = task_id[:8]
        
        # Salvar resultados como CSV
        if 'resultados' in result:
            results_data = []
            for item in result['resultados']:
                results_data.append({
                    'Número ART': item.get('numero_art', ''),
                    'CREA/SP': item.get('creasp', ''),
                    'Probabilidade Fraude': item.get('probabilidade_fraude', 0),
                    'Classificação %': item.get('classificacao_percentual', ''),
                    'Nível de Risco': item.get('nivel_risco', ''),
                    'Modelo': item.get('modelo_utilizado', '')
                })
            
            df = pd.DataFrame(results_data)
            csv_filename = f"{output_dir}/analysis_{task_short}_{timestamp}.csv"
            df.to_csv(csv_filename, index=False)
            print(f"💾 Resultados salvos: {csv_filename}")
            
            # Estatísticas básicas
            print(f"📊 Total de registros: {len(df)}")
            if 'Nível de Risco' in df.columns:
                risk_counts = df['Nível de Risco'].value_counts()
                print("📈 Distribuição de riscos:")
                for risk, count in risk_counts.items():
                    print(f"  - {risk}: {count}")
        
        # Salvar resumo como JSON
        summary_data = {
            'task_id': task_id,
            'status': task_data.get('status'),
            'progress': task_data.get('progress'),
            'current_step': task_data.get('current_step'),
            'total_registros': result.get('total_registros', 0),
            'resumo_riscos': result.get('resumo_riscos', {}),
            'saved_at': timestamp
        }
        
        json_filename = f"{output_dir}/summary_{task_short}_{timestamp}.json"
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump(summary_data, f, indent=2, ensure_ascii=False)
        print(f"📋 Resumo salvo: {json_filename}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao salvar resultados: {e}")
        return False

def list_all_tasks(api_url: str = "http://localhost:8000"):
    """Lista todas as tarefas disponíveis."""
    try:
        response = requests.get(f"{api_url}/tasks/summary", timeout=10)
        if response.status_code == 200:
            summary = response.json()
            
            print(f"📊 RESUMO DAS TAREFAS")
            print("=" * 50)
            print(f"Total: {summary['total']}")
            
            for status, count in summary['by_status'].items():
                emoji = {
                    'completed': '✅',
                    'failed': '❌',
                    'started': '🔄',
                    'processing': '⚙️'
                }.get(status, '❓')
                print(f"{emoji} {status.capitalize()}: {count}")
            
            # Tarefas concluídas
            if summary['recent_completed']:
                print(f"\n✅ TAREFAS CONCLUÍDAS:")
                print("-" * 30)
                for task in summary['recent_completed']:
                    task_id = task['id']
                    task_short = task_id[:12]
                    completed_time = datetime.fromtimestamp(task['completed_at']).strftime('%Y-%m-%d %H:%M:%S')
                    print(f"🔹 {task_short}... | {completed_time}")
                    print(f"   ID completo: {task_id}")
            
            # Tarefas ativas
            if summary['active_tasks']:
                print(f"\n🔄 TAREFAS ATIVAS:")
                print("-" * 30)
                for task in summary['active_tasks']:
                    task_id = task['id']
                    task_short = task_id[:12]
                    progress = task['progress']
                    step = task['current_step']
                    print(f"🔹 {task_short}... | {progress}% | {step}")
                    print(f"   ID completo: {task_id}")
            
            return summary
        else:
            print(f"❌ Erro ao listar tarefas: HTTP {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Erro ao listar tarefas: {e}")
        return None

def main():
    """Função principal."""
    import sys
    
    if len(sys.argv) < 2:
        print("📋 RECUPERADOR DE RESULTADOS")
        print("=" * 40)
        print("Uso:")
        print("  python recover_results.py list                    # Listar todas as tarefas")
        print("  python recover_results.py get <task_id>           # Obter resultados específicos")
        print("  python recover_results.py save <task_id> [dir]    # Salvar resultados")
        print()
        print("Exemplos:")
        print("  python recover_results.py list")
        print("  python recover_results.py get abc123def456")
        print("  python recover_results.py save abc123def456 ./meus_resultados")
        return
    
    command = sys.argv[1].lower()
    
    if command == "list":
        list_all_tasks()
    
    elif command == "get" and len(sys.argv) > 2:
        task_id = sys.argv[2]
        print(f"🔍 Consultando tarefa: {task_id}")
        
        task_data = get_task_results(task_id)
        if task_data:
            print(f"📋 Status: {task_data.get('status')}")
            print(f"📊 Progresso: {task_data.get('progress', 0)}%")
            print(f"🔧 Passo atual: {task_data.get('current_step', 'N/A')}")
            
            if task_data.get('status') == 'completed':
                result = task_data.get('result', {})
                print(f"✅ Total de registros: {result.get('total_registros', 0)}")
                print(f"📈 Resumo de riscos: {result.get('resumo_riscos', {})}")
            elif task_data.get('status') == 'failed':
                print(f"❌ Erro: {task_data.get('error', 'Desconhecido')}")
    
    elif command == "save" and len(sys.argv) > 2:
        task_id = sys.argv[2]
        output_dir = sys.argv[3] if len(sys.argv) > 3 else "results"
        
        print(f"💾 Salvando resultados da tarefa: {task_id}")
        print(f"📁 Diretório de saída: {output_dir}")
        
        task_data = get_task_results(task_id)
        if task_data:
            if task_data.get('status') == 'completed':
                save_task_results(task_data, output_dir)
            else:
                print(f"⚠️ Tarefa não está concluída (status: {task_data.get('status')})")
    
    else:
        print("❌ Comando inválido. Use 'python recover_results.py' para ver a ajuda.")

if __name__ == "__main__":
    main()