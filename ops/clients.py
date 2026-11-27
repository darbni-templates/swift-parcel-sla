"""The shops we work for and their API keys (staff only): GET /api/clients lists them, POST
/api/clients adds a shop and gives it a new API key."""

import secrets

from flask import Blueprint, jsonify, request

from ops import db
from ops.auth import staff_only

bp = Blueprint("clients", __name__, url_prefix="/api")


@bp.get("/clients")
@staff_only
def list_clients():
    conn = db.connect()
    try:
        rows = conn.execute("SELECT id, name, api_key FROM clients ORDER BY id").fetchall()
    finally:
        conn.close()
    return jsonify(clients=[dict(row) for row in rows])


@bp.post("/clients")
@staff_only
def new_client():
    body = request.get_json(silent=True)
    name = body.get("name") if isinstance(body, dict) else None
    if not isinstance(name, str) or not name.strip():
        return jsonify(error="a client needs a name"), 400
    key = "sp-live-" + secrets.token_hex(16)
    conn = db.connect()
    try:
        cursor = conn.execute(
            "INSERT INTO clients (name, api_key) VALUES (?, ?)", (name.strip(), key)
        )
        conn.commit()
    finally:
        conn.close()
    # The shop's developer copies the key from this answer into their system.
    return jsonify(id=cursor.lastrowid, name=name.strip(), api_key=key), 201
