"""Minimal HTTP service for the DevOps take-home assessment."""

import os

from flask import Flask, jsonify


def create_app() -> Flask:
    app = Flask(__name__)

    @app.get("/health")
    def health():
        """Return a lightweight liveness response for humans and Docker."""
        return jsonify(status="ok"), 200

    @app.get("/api/info")
    def info():
        """Return basic, configurable service metadata."""
        return jsonify(
            service=os.environ.get("SERVICE_NAME", "devops-http-service"),
            version=os.environ.get("SERVICE_VERSION", "1.0.0"),
            description="A small Flask service for a DevOps assessment.",
        ), 200

    return app


app = create_app()
