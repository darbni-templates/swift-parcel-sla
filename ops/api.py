"""The jobs API. Shops create and read their jobs with their API key (X-Api-Key); our staff
move jobs from status to status and give them to drivers (X-Staff-Key)."""

from flask import Blueprint, g, jsonify, request

from ops import assign, db
from ops.auth import client_only, staff_only
from ops.jobs import JobError, create_job, find_job, job_json
from ops.status import StatusError, change_status

bp = Blueprint("api", __name__, url_prefix="/api")


@bp.post("/jobs")
@client_only
def new_job():
    conn = db.connect()
    try:
        try:
            job = create_job(conn, g.client, request.get_json(silent=True))
        except JobError as error:
            return jsonify(error=str(error)), error.code
        conn.commit()
        return jsonify(job_json(job)), 201
    finally:
        conn.close()


@bp.get("/jobs/<tracking_no>")
@client_only
def get_job(tracking_no):
    conn = db.connect()
    try:
        job = find_job(conn, tracking_no)
        if job is None:
            return jsonify(error="no such job"), 404
        return jsonify(job_json(job))
    finally:
        conn.close()


@bp.post("/jobs/<tracking_no>/status")
@staff_only
def new_status(tracking_no):
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        return jsonify(error="unknown status"), 400
    conn = db.connect()
    try:
        job = find_job(conn, tracking_no)
        if job is None:
            return jsonify(error="no such job"), 404
        try:
            change_status(conn, job, body.get("status"), body.get("reason") or "")
        except StatusError as error:
            return jsonify(error=str(error)), error.code
        conn.commit()
        return jsonify(job_json(find_job(conn, tracking_no)))
    finally:
        conn.close()


@bp.post("/jobs/<tracking_no>/assign")
@staff_only
def assign_driver(tracking_no):
    body = request.get_json(silent=True) or {}
    driver_id = body.get("driver") if isinstance(body, dict) else None
    conn = db.connect()
    try:
        job = find_job(conn, tracking_no)
        if job is None:
            return jsonify(error="no such job"), 404
        try:
            assign.assign(conn, job, driver_id)
        except JobError as error:
            return jsonify(error=str(error)), error.code
        conn.commit()
        return jsonify(job_json(find_job(conn, tracking_no)))
    finally:
        conn.close()
