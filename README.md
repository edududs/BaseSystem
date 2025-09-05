### BaseSystem — Django + DRF + JWT + Celery + Channels

Starter template for APIs using Django 5, Django REST Framework, JWT authentication, Celery for async tasks, and Channels/ASGI.

#### Features
- **Django 5** with a clean setup and a `users` app (custom `AUTH_USER_MODEL`)
- **DRF** and **JWT** via `djangorestframework_simplejwt`
- **Celery 5** configured via environment variables for broker/backends
- **Channels/ASGI** ready to use
- Tests with **pytest** and **pytest-django**

---

### Requirements
- Python 3.12+
- Redis or RabbitMQ (for Celery broker)

---

### Quick Start
1. Clone the repo and move into the project directory:
```bash
git clone <YOUR_GITHUB_REPO_URL>
cd BaseSystem
```

2. Create and activate a virtual environment, then install dependencies:
```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

3. Create a `.env` file at the repo root with at least:
```
SECRET_KEY=replace-with-a-secure-key
DEBUG=True

# Celery / Broker and result backend
CELERY_BROKER_URL=amqp://localhost:5672//   # or redis://localhost:6379/0
CELERY_RESULT_BACKEND=rpc://               # or redis://localhost:6379/0
```

4. Apply migrations and run the server:
```bash
python manage.py migrate
python manage.py runserver
```

5. Start the Celery worker in another terminal:
```bash
celery -A BaseSystem worker -l info
```

6. Run tests:
```bash
pytest -q
```

---

### Project Structure (main)
```
BaseSystem/
  BaseSystem/
    settings.py
    urls.py
    asgi.py
    wsgi.py
    celery.py
  users/
    models/
    serializers/
    views/
    tests/
  manage.py
  requirements.txt
```

---

### Environment Variables
- **SECRET_KEY**: Django secret key
- **DEBUG**: `True`/`False`
- **CELERY_BROKER_URL**: broker URL (e.g., `amqp://localhost:5672//` or `redis://localhost:6379/0`)
- **CELERY_RESULT_BACKEND**: result backend (`rpc://` or `redis://localhost:6379/0`)

---

### Publish to GitHub
1. Initialize the repository and create the first commit (if not already a git repo):
```bash
git init
git add .
git commit -m "Initial commit: BaseSystem"
git branch -M main
```
2. Create a repository on GitHub and add the remote:
```bash
git remote add origin https://github.com/<user>/<repo>.git
git push -u origin main
```

---

### License
Add a `LICENSE` file at the project root (e.g., MIT) according to your preference.

