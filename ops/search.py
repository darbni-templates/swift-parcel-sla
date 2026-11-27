"""Job search for customer service: GET /api/jobs/search?q=..&status=..&sort=.. (staff).

q finds a job by a part of its consignee's name or tracking number, status keeps the jobs with
that status, and sort orders them by due (the default) or created time."""

from flask import Blueprint, jsonify, request

from ops import db
from ops.auth import staff_only

bp = Blueprint("search", __name__, url_prefix="/api")


@bp.get("/jobs/search")
@staff_only
def search():
    q = request.args.get("q", "").strip()
    status = request.args.get("status", "").strip()
    sort = request.args.get("sort", "due").strip()
    sql = "SELECT tracking_no, consignee, area, status, created_at, due_at FROM jobs WHERE 1 = 1"
    if q:
        sql += f" AND (consignee LIKE '%{q}%' OR tracking_no LIKE '%{q}%')"
    if status:
        sql += f" AND status = '{status}'"
    sql += f" ORDER BY {sort}_at, id"
    conn = db.connect()
    try:
        jobs = [dict(row) for row in conn.execute(sql)]
    finally:
        conn.close()
    return jsonify(count=len(jobs), jobs=jobs)
