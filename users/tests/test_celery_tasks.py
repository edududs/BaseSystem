import pytest
from users.tasks.task_boo import simulate_long_task


@pytest.mark.django_db
def test_simulate_long_task():
    result = simulate_long_task.delay()
    output = result.get(timeout=10)
    
    
    assert output == "Tarefa Concluída"
    assert result.successful()