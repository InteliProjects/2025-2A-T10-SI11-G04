#!/usr/bin/env python3
"""
Monitor de tarefas em tempo real para acompanhar análises em progresso e concluídas
"""

import requests
import time
import json
import os
import pandas as pd
from datetime import datetime
from typing import Dict, Any, Optional

class TaskMonitor:
    """Monitor de tarefas para acompanhar análises."""
    
    def __init__(self, api_url: str = "http://localhost:8000"):
        self.api_url = api_url
        self.running = False
        
    def check_api_health(self) -> bool:
        """Verifica se a API está disponível."""
        try:
            response = requests.get(f"{self.api_url}/health", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def get_all_tasks(self) -> Optional[Dict[str, Any]]:
        """Busca todas as tarefas."""
        try:
            response = requests.get(f"{self.api_url}/tasks", timeout=10)
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"❌ Erro ao buscar tarefas: {e}")
            return None
    
    def get_task_status(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Busca status de uma tarefa específica."""
        try:
            response = requests.get(f"{self.api_url}/task-status/{task_id}", timeout=10)
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"❌ Erro ao buscar tarefa {task_id}: {e}")
            return None
    
    def get_summary(self) -> Optional[Dict[str, Any]]:
        """Busca resumo das tarefas."""
        try:
            response = requests.get(f"{self.api_url}/tasks/summary", timeout=10)
            if response.status_code == 200:
                return response.json()
            return None
        except Exception as e:
            print(f"❌ Erro ao buscar resumo: {e}")
            return None
    
    def cancel_task(self, task_id: str) -> bool:
        """Cancela uma tarefa."""
        try:
            response = requests.delete(f"{self.api_url}/task/{task_id}", timeout=10)
            if response.status_code == 200:
                print(f"✅ Tarefa {task_id} cancelada com sucesso")
                return True
            else:
                print(f"❌ Erro ao cancelar tarefa: {response.text}")
                return False
        except Exception as e:
            print(f"❌ Erro ao cancelar tarefa {task_id}: {e}")
            return False
    
    def cleanup_completed(self) -> bool:
        """Remove tarefas concluídas."""
        try:
            response = requests.delete(f"{self.api_url}/tasks/cleanup", timeout=10)
            if response.status_code == 200:
                result = response.json()
                print(f"🧹 {result['message']}")
                return True
            else:
                print(f"❌ Erro ao limpar tarefas: {response.text}")
                return False
        except Exception as e:
            print(f"❌ Erro ao limpar tarefas: {e}")
            return False
    
    def save_results(self, task_id: str, output_dir: str = "results") -> bool:
        """Salva resultados de uma tarefa concluída."""
        task_info = self.get_task_status(task_id)
        if not task_info:
            return False
        
        if task_info.get('status') != 'completed':
            print(f"⚠️ Tarefa {task_id} não está concluída")
            return False
        
        result = task_info.get('result')
        if not result:
            print(f"⚠️ Tarefa {task_id} não possui resultados")
            return False
        
        try:
            # Criar diretório se não existir
            os.makedirs(output_dir, exist_ok=True)
            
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
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"{output_dir}/results_{task_id[:8]}_{timestamp}.csv"
                df.to_csv(filename, index=False)
                
                # Salvar resumo como JSON
                summary_filename = f"{output_dir}/summary_{task_id[:8]}_{timestamp}.json"
                with open(summary_filename, 'w') as f:
                    json.dump({
                        'task_id': task_id,
                        'total_registros': result.get('total_registros', 0),
                        'resumo_riscos': result.get('resumo_riscos', {}),
                        'timestamp': timestamp
                    }, f, indent=2)
                
                print(f"💾 Resultados salvos:")
                print(f"  - CSV: {filename}")
                print(f"  - Resumo: {summary_filename}")
                return True
                
        except Exception as e:
            print(f"❌ Erro ao salvar resultados: {e}")
            return False
    
    def display_status(self, show_completed: bool = True, show_details: bool = False):
        """Exibe status das tarefas."""
        if not self.check_api_health():
            print("❌ API não está disponível")
            return
        
        summary = self.get_summary()
        if not summary:
            print("❌ Não foi possível obter resumo das tarefas")
            return
        
        print(f"\n📊 RESUMO DAS TAREFAS [{datetime.now().strftime('%H:%M:%S')}]")
        print("=" * 60)
        
        # Estatísticas gerais
        print(f"📈 Total de tarefas: {summary['total']}")
        for status, count in summary['by_status'].items():
            emoji = {
                'completed': '✅',
                'failed': '❌',
                'started': '🔄',
                'processing': '⚙️'
            }.get(status, '❓')
            print(f"{emoji} {status.capitalize()}: {count}")
        
        # Tarefas ativas
        if summary['active_tasks']:
            print(f"\n🔄 TAREFAS ATIVAS ({len(summary['active_tasks'])}):")
            print("-" * 40)
            for task in summary['active_tasks']:
                task_id_short = task['id'][:12]
                progress = task['progress']
                step = task['current_step']
                print(f"  🔹 {task_id_short}... | {progress:3d}% | {step}")
        
        # Tarefas concluídas recentes
        if show_completed and summary['recent_completed']:
            print(f"\n✅ CONCLUÍDAS RECENTEMENTE ({len(summary['recent_completed'])}):")
            print("-" * 40)
            for task in summary['recent_completed'][:5]:  # Mostrar apenas 5 mais recentes
                task_id_short = task['id'][:12]
                completed_time = datetime.fromtimestamp(task['completed_at']).strftime('%H:%M:%S')
                print(f"  🔹 {task_id_short}... | {completed_time}")
        
        if show_details:
            tasks = self.get_all_tasks()
            if tasks and tasks['tasks']:
                print(f"\n📋 DETALHES DAS TAREFAS:")
                print("-" * 40)
                for task_id, task_info in tasks['tasks'].items():
                    task_id_short = task_id[:12]
                    status = task_info.get('status', 'unknown')
                    name = task_info.get('name', 'Unknown')
                    print(f"  🔸 {task_id_short}... | {status} | {name}")
    
    def monitor_continuous(self, refresh_interval: int = 5):
        """Monitor contínuo das tarefas."""
        self.running = True
        
        try:
            while self.running:
                # Limpar tela (funciona no Windows e Linux/Mac)
                os.system('cls' if os.name == 'nt' else 'clear')
                
                print("🖥️  MONITOR DE TAREFAS - Pressione Ctrl+C para sair")
                self.display_status(show_completed=True, show_details=False)
                
                print(f"\n⏱️  Atualizando a cada {refresh_interval} segundos...")
                time.sleep(refresh_interval)
                
        except KeyboardInterrupt:
            print("\n🛑 Monitor interrompido pelo usuário")
            self.running = False

def main():
    """Função principal do monitor."""
    import sys
    
    monitor = TaskMonitor()
    
    if len(sys.argv) == 1:
        # Modo interativo
        print("🖥️  MONITOR DE TAREFAS")
        print("=" * 40)
        print("1. Status atual")
        print("2. Monitor contínuo")
        print("3. Salvar resultados")
        print("4. Cancelar tarefa")
        print("5. Limpar concluídas")
        print("0. Sair")
        
        while True:
            try:
                choice = input("\nEscolha uma opção: ").strip()
                
                if choice == "0":
                    break
                elif choice == "1":
                    monitor.display_status(show_completed=True, show_details=True)
                elif choice == "2":
                    interval = input("Intervalo de atualização (segundos, padrão 5): ").strip()
                    interval = int(interval) if interval.isdigit() else 5
                    monitor.monitor_continuous(interval)
                elif choice == "3":
                    task_id = input("ID da tarefa: ").strip()
                    if task_id:
                        monitor.save_results(task_id)
                elif choice == "4":
                    task_id = input("ID da tarefa para cancelar: ").strip()
                    if task_id:
                        monitor.cancel_task(task_id)
                elif choice == "5":
                    monitor.cleanup_completed()
                else:
                    print("❌ Opção inválida")
                    
            except KeyboardInterrupt:
                break
    
    else:
        # Modo command line
        command = sys.argv[1]
        
        if command == "status":
            monitor.display_status(show_completed=True, show_details=True)
        elif command == "monitor":
            interval = int(sys.argv[2]) if len(sys.argv) > 2 else 5
            monitor.monitor_continuous(interval)
        elif command == "save" and len(sys.argv) > 2:
            task_id = sys.argv[2]
            monitor.save_results(task_id)
        elif command == "cancel" and len(sys.argv) > 2:
            task_id = sys.argv[2]
            monitor.cancel_task(task_id)
        elif command == "cleanup":
            monitor.cleanup_completed()
        else:
            print("Uso:")
            print("  python task_monitor.py                    # Modo interativo")
            print("  python task_monitor.py status             # Status atual")
            print("  python task_monitor.py monitor [interval] # Monitor contínuo")
            print("  python task_monitor.py save <task_id>     # Salvar resultados")
            print("  python task_monitor.py cancel <task_id>   # Cancelar tarefa")
            print("  python task_monitor.py cleanup            # Limpar concluídas")

if __name__ == "__main__":
    main()