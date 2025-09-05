# users/tasks.py
from celery import shared_task


@shared_task
def simulate_long_task():
    # Simulação de uma tarefa que demora um pouco
    import time

    time.sleep(2)
    return "Tarefa Concluída"
