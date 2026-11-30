# praktikum-ssh-deploy

A tiny FastAPI app for week 7 of *Praktikum: Razvojne operacije*. It answers with the name of the user it belongs to.

| Path | Answer |
|---|---|
| `/` | `{"user": "<APP_USER>", "message": "..."}` |
| `/health` | `{"status": "ok"}` |

## Run locally

```bash
docker compose up --build
curl http://localhost:8000/
```

Or without Docker:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -v
APP_USER=local uvicorn main:app --reload
```

## On the course VM

Every push to `main` runs `.github/workflows/deploy.yml` (you write it in the lab). The workflow connects to the VM over SSH and runs `sudo deploy-app`, which fetches `main` of this repository, builds the `Dockerfile` and starts the container. The app is then served at `https://<VM IP>.nip.io/<your username>/`.
