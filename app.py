import os
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=[os.environ.get("ALLOWED_ORIGIN", "*")])

announcements = [
    {"id": 1, "title": "Welcome", "body": "Our new site is live!"},
]

@app.get("/api/health")
def health():
    return jsonify(status="ok")

@app.get("/api/announcements")
def list_announcements():
    return jsonify(announcements)

@app.post("/api/announcements")
def add_announcement():
    secret = os.environ.get("ADMIN_TOKEN", "")
    if not secret or request.headers.get("Authorization") != f"Bearer {secret}":
        return jsonify(error="unauthorized"), 401
    data = request.get_json(silent=True) or {}
    item = {
        "id": len(announcements) + 1,
        "title": str(data.get("title", ""))[:100],
        "body": str(data.get("body", ""))[:1000],
    }
    announcements.append(item)
    return jsonify(item), 201
