#!/usr/bin/env python3
"""
Sistema de progresso para operações de longa duração
"""

import time
import threading
from typing import Dict, Any, Optional
import uuid
import logging

class ProgressTracker:
    """Tracker de progresso para operações assíncronas."""
    
    def __init__(self):
        self.tasks: Dict[str, Dict[str, Any]] = {}
        self.logger = logging.getLogger(__name__)
    
    def start_task(self, task_name: str) -> str:
        """Inicia uma nova tarefa e retorna o ID."""
        task_id = str(uuid.uuid4())
        self.tasks[task_id] = {
            'id': task_id,
            'name': task_name,
            'status': 'started',
            'progress': 0,
            'current_step': 'Iniciando...',
            'total_steps': 100,
            'start_time': time.time(),
            'error': None,
            'result': None
        }
        self.logger.info(f"Tarefa iniciada: {task_name} ({task_id})")
        return task_id
    
    def update_progress(self, task_id: str, progress: int, step: str, total_steps: int = 100):
        """Atualiza o progresso de uma tarefa."""
        if task_id in self.tasks:
            self.tasks[task_id].update({
                'progress': progress,
                'current_step': step,
                'total_steps': total_steps,
                'status': 'processing'
            })
            self.logger.info(f"Progresso {task_id}: {progress}% - {step}")
    
    def complete_task(self, task_id: str, result: Any = None):
        """Marca uma tarefa como completa."""
        if task_id in self.tasks:
            self.tasks[task_id].update({
                'status': 'completed',
                'progress': 100,
                'current_step': 'Concluído',
                'end_time': time.time(),
                'result': result
            })
            self.logger.info(f"Tarefa concluída: {task_id}")
    
    def fail_task(self, task_id: str, error: str):
        """Marca uma tarefa como falhada."""
        if task_id in self.tasks:
            self.tasks[task_id].update({
                'status': 'failed',
                'current_step': 'Erro',
                'end_time': time.time(),
                'error': error
            })
            self.logger.error(f"Tarefa falhou: {task_id} - {error}")
    
    def get_task_status(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Retorna o status de uma tarefa."""
        return self.tasks.get(task_id)
    
    def cleanup_old_tasks(self, max_age_seconds: int = 3600):
        """Remove tarefas antigas."""
        current_time = time.time()
        to_remove = []
        
        for task_id, task in self.tasks.items():
            if current_time - task.get('start_time', 0) > max_age_seconds:
                to_remove.append(task_id)
        
        for task_id in to_remove:
            del self.tasks[task_id]
        
        if to_remove:
            self.logger.info(f"Removidas {len(to_remove)} tarefas antigas")

# Instância global do tracker
progress_tracker = ProgressTracker()