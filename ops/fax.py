"""Fax confirmations: when a job is delivered and its shop gave a fax number, we fax the shop a
delivery confirmation. The fax gateway is gone; we only write the fax in fax_log."""

from ops import clock


def send_confirmation(conn, job):
    if job["fax_number"]:
        conn.execute(
            "INSERT INTO fax_log (job_id, fax_number, sent_at) VALUES (?, ?, ?)",
            (job["id"], job["fax_number"], clock.utc_stamp()),
        )


def last_confirmation(conn, job_id):
    """The last fax_log row of this job, or None."""
    return conn.execute(
        "SELECT * FROM fax_log WHERE job_id = ? ORDER BY id DESC LIMIT 1", (job_id,)
    ).fetchone()
