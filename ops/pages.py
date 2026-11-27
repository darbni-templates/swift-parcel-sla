"""The pages our staff use in the office: home, a job's page and its printable label. (The
dispatcher's list has its own file, dispatcher.py.) The office network is the only way in."""

from flask import Blueprint, render_template

from ops import clock, db, fax, late
from ops.jobs import find_job

bp = Blueprint("pages", __name__)


@bp.get("/")
def home():
    return render_template("home.html")


@bp.get("/jobs/<tracking_no>")
def job_page(tracking_no):
    conn = db.connect()
    try:
        job = find_job(conn, tracking_no)
        confirmation = fax.last_confirmation(conn, job["id"])
    finally:
        conn.close()
    return render_template(
        "job.html",
        job=job,
        late=late.is_late(job, clock.utc_stamp()),
        confirmation=confirmation,
    )


@bp.get("/jobs/<tracking_no>/label")
def label(tracking_no):
    conn = db.connect()
    try:
        job = find_job(conn, tracking_no)
    finally:
        conn.close()
    if job is None:
        return render_template("not_found.html", tracking_no=tracking_no), 404
    return render_template("label.html", job=job)
