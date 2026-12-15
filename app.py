
"""Notes app: the Workora DevOps starter app (made up for practice).

Routes
  GET    /                 home page
  GET    /about            about page
  GET    /health           health check for Docker, Compose and Kubernetes
  GET    /version          the release number, read from APP_VERSION
  GET    /visits           a visit counter (kept in Redis when REDIS_URL is set)
  GET    /api/notes        list all notes
  POST   /api/notes        add a note, for example {"text": "Buy milk"}
  GET    /api/notes/<id>   one note
  DELETE /api/notes/<id>   delete a note

Settings come from environment variables, never from the code:
  PORT         the port to listen on (default 8000)
  APP_VERSION  the release number shown on /version (default "dev")
  REDIS_URL    for example redis://redis:6379/0 (optional)
"""
import os
from datetime import datetime, timezone
from itertools import count
from threading import Lock

from flask import Flask, jsonify, request

MAX_NOTE_LENGTH = 200


def redis_client():
    """Return a Redis client when REDIS_URL is set, otherwise None."""
    url = os.environ.get("REDIS_URL", "").strip()
    if not url:
        return None
    import redis  # only needed when Redis is configured

    return redis.Redis.from_url(url, socket_connect_timeout=1, socket_timeout=1)


def create_app():
    app = Flask(__name__)
    notes = {}
    next_id = count(1)
    lock = Lock()
    memory_visits = {"count": 0}

    @app.get("/")
    def home():
        version = os.environ.get("APP_VERSION", "dev")
        return (
            "<!doctype html><title>Notes app</title>"
            "<h1>Workora notes app</h1>"
            f"<p>Version {version}. Try <a href='/api/notes'>/api/notes</a>, "
            "<a href='/health'>/health</a>, <a href='/visits'>/visits</a> "
            "and <a href='/about'>/about</a>.</p>"
        )

    @app.get("/about")
    def about():
        return (
            "<!doctype html><title>About</title>"
            "<h1>About Workora Notes App</h1>"
            "<p>A Flask notes application built for "
            "Workora DevOps internship practice.</p>"
            "<p>This project demonstrates Git, GitHub, "
            "branches and pull requests.</p>"
            "<a href='/'>Back to Home</a>"
        )

    @app.get("/health")
    def health():
        state = "not configured"
        client = redis_client()
        if client is not None:
            try:
                client.ping()
                state = "connected"
            except Exception:  # Redis is set up but cannot be reached
                state = "unavailable"
        return jsonify(status="ok", redis=state)

    @app.get("/version")
    def version():
        return jsonify(version=os.environ.get("APP_VERSION", "dev"))

    @app.get("/visits")
    def visits():
        client = redis_client()
        if client is not None:
            try:
                return jsonify(visits=int(client.incr("visits")), storage="redis")
            except Exception:
                app.logger.warning("Redis cannot be reached, so visits are counted in memory")
        with lock:
            memory_visits["count"] += 1
            total = memory_visits["count"]
        return jsonify(visits=total, storage="memory (starts again from 0 when the app restarts)")

    @app.get("/api/notes")
    def list_notes():
        with lock:
            items = sorted(notes.values(), key=lambda note: note["id"])
        return jsonify(items)

    @app.post("/api/notes")
    def add_note():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            data = {}
        text = str(data.get("text", "")).strip()
        if not text:
            return jsonify(error="text is required"), 400
        if len(text) > MAX_NOTE_LENGTH:
            return jsonify(error=f"text must be {MAX_NOTE_LENGTH} characters or fewer"), 400
        with lock:
            note_id = next(next_id)
            note = {
                "id": note_id,
                "text": text,
                "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            }
            notes[note_id] = note
        return jsonify(note), 201

    @app.get("/api/notes/<int:note_id>")
    def get_note(note_id):
        with lock:
            note = notes.get(note_id)
        if note is None:
            return jsonify(error="note not found"), 404
        return jsonify(note)

    @app.delete("/api/notes/<int:note_id>")
    def delete_note(note_id):
        with lock:
            note = notes.pop(note_id, None)
        if note is None:
            return jsonify(error="note not found"), 404
        return "", 204

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
