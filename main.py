"""praktikum-ssh-deploy: a tiny web app that says whose app it is.

On the course VM the variable APP_USER is set by the instructor's deploy script
(it is the Linux user that ran `sudo deploy-app`). Locally it comes from compose.yaml.
"""
import os

from fastapi import FastAPI

# Change this text in your pull request and watch the new version appear on the VM.
MESSAGE = "Hello from the course VM!"

app = FastAPI(title="praktikum-ssh-deploy")


def app_user() -> str:
    """Return the owner of this deployment, read from the environment."""
    return os.environ.get("APP_USER", "unknown")


@app.get("/")
def index() -> dict:
    return {
        "user": app_user(),
        "message": MESSAGE,
    }


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
    }
