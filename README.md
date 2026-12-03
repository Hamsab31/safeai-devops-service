<div align="center">

# Pulse

### A tiny HTTP service, built for dependable delivery.

**Flask · Docker · Compose · Pytest**

[Quick start](#-quick-start) · [API](#-api) · [How it works](#-how-it-works) · [Tests](#-tests)

</div>

---

Pulse is a small, production-minded service for a DevOps and Site Reliability Engineering take-home. It keeps the moving parts visible: two HTTP endpoints, a non-root container, an automatic health probe, and a focused test suite.

## ✨ Quick start

> Requires Docker Desktop running on macOS.

```sh
docker compose up --build -d
```

Open [http://localhost:5000/health](http://localhost:5000/health) or inspect service metadata at [http://localhost:5000/api/info](http://localhost:5000/api/info).

```sh
docker compose ps                 # confirm the container becomes healthy
curl -i http://localhost:5000/health
curl -i http://localhost:5000/api/info
docker compose logs -f web        # follow service logs
docker compose down               # stop and remove the container
```

## 🩺 API

| Method | Path | Purpose |
|:--|:--|:--|
| `GET` | `/health` | Lightweight liveness check for Docker and operators |
| `GET` | `/api/info` | Service name, version, and description |

Example health response:

```json
{"status":"ok"}
```

Example info response:

```json
{
  "description": "A small Flask service for a DevOps assessment.",
  "service": "devops-http-service",
  "version": "1.0.0"
}
```

The service name and version come from `SERVICE_NAME` and `SERVICE_VERSION`. Compose sets both values in `compose.yaml`.

## 🧭 How it works

```mermaid
flowchart LR
    Client[Browser or curl] -->|HTTP :5000| Compose[Docker Compose]
    Compose --> Container[Flask app served by Gunicorn]
    Probe[Docker health check] -->|GET /health| Container
    Container --> Health[healthy / unhealthy]
```

Compose builds one small Python image, publishes port `5000`, and probes `/health` every 10 seconds. A failed container is restarted by the `unless-stopped` policy. Gunicorn runs two workers, and the application process uses an unprivileged user inside the image.

## 🧪 Tests

Run the app tests directly on your Mac. Python 3.12 or newer is recommended.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

The tests use Flask's built-in test client, so they do not need Docker or an open port.

## 🧱 Project map

| File | What it does |
|:--|:--|
| `app.py` | Flask app factory and the two HTTP routes |
| `tests/test_app.py` | Checks route status codes and JSON responses |
| `requirements.txt` | Flask and Gunicorn runtime dependencies |
| `requirements-dev.txt` | Runtime dependencies plus pytest |
| `Dockerfile` | Builds the image and starts Gunicorn as a non-root user |
| `compose.yaml` | Port mapping, metadata settings, healthcheck, and restart policy |
| `.dockerignore` | Keeps local caches and Git metadata out of the image build context |

## 🛠 Run without Docker

For quick local iteration, install the development requirements as above, then run Flask's development server:

```sh
flask --app app run --host 127.0.0.1 --port 5000
```

The development server is for local use; the container runs Gunicorn.

---

<div align="center">

**Small surface area. Clear signals. Ready to run locally.**

</div>
