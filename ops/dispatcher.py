"""The dispatcher's list (/dispatcher): every open job, the one due first at the top."""

from flask import Blueprint, render_template

from ops import clock, db, late

bp = Blueprint("dispatcher", __name__)


def client_name(conn, client_id):
    return conn.execute("SELECT name FROM clients WHERE id = ?", (client_id,)).fetchone()["name"]


def driver_name(conn, driver_id):
    if driver_id is None:
        return None
    return conn.execute("SELECT name FROM drivers WHERE id = ?", (driver_id,)).fetchone()["name"]


def open_jobs(conn):
    """The open jobs (created, picked up, out for delivery), due first first, as dicts."""
    now = clock.utc_stamp()
    rows = []
    for job in conn.execute("SELECT * FROM jobs ORDER BY due_at, id").fetchall():
        if job["status"] not in late.OPEN:
            continue
        rows.append(
            {
                "tracking_no": job["tracking_no"],
                "consignee": job["consignee"],
                "area": job["area"],
                "status": job["status"],
                "client": client_name(conn, job["client_id"]),
                "driver": driver_name(conn, job["driver_id"]),
                "due_at": job["due_at"],
                "late": late.is_late(job, now),
            }
        )
    return rows


@bp.get("/dispatcher")
def dispatcher():
    conn = db.connect()
    try:
        jobs = open_jobs(conn)
    finally:
        conn.close()
    return render_template("dispatcher.html", jobs=jobs)
