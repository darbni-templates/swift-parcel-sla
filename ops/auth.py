"""Who is asking: a shop's system (an API key in X-Api-Key) or our staff (X-Staff-Key)."""

from functools import wraps

from flask import current_app, g, jsonify, request

from ops import db, settings


def find_client(conn, key):
    """The shop whose API key this is, or None."""
    if not key:
        return None
    return conn.execute("SELECT * FROM clients WHERE api_key = ?", (key,)).fetchone()


def client_only(view):
    """The view runs for a shop with a known API key; g.client is that shop's row."""

    @wraps(view)
    def checked(*args, **kwargs):
        conn = db.connect()
        try:
            client = find_client(conn, request.headers.get(settings.API_KEY_HEADER))
        finally:
            conn.close()
        if client is None:
            return jsonify(error="unknown API key"), 401
        g.client = client
        return view(*args, **kwargs)

    return checked


def staff_only(view):
    @wraps(view)
    def checked(*args, **kwargs):
        if request.headers.get(settings.STAFF_HEADER) != current_app.config["STAFF_KEY"]:
            return jsonify(error="staff only"), 401
        return view(*args, **kwargs)

    return checked
