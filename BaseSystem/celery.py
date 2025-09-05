import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "BaseSystem.settings")

app = Celery("BaseSystem")

# Configurações do Celery usando namespace (CELERY_) no settings.py
app.config_from_object("django.conf:settings", namespace="CELERY")

# Novo: Use broker_connection_retry_on_startup para manter o comportamento de reconexão
app.conf.broker_connection_retry_on_startup = True

# Celery busca automaticamente tarefas definidas em cada app
app.autodiscover_tasks()


# Exemplo de tarefa simples (opcional, só pra testes rápidos)
@app.task(bind=True)
def debug_task(self):
    print(f"Request: {self.request!r}")
