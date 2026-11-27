"""Status changes, made by our staff and drivers: picked_up, out_for_delivery, delivered, failed."""

from ops import clock, fax

STATUSES = ("picked_up", "out_for_delivery", "delivered", "failed")


class StatusError(Exception):
    def __init__(self, message, code=400):
        super().__init__(message)
        self.code = code


def change_status(conn, job, status, reason=""):
    """Move the job to this status, or raise StatusError."""
    if status not in STATUSES:
        raise StatusError("unknown status")
    now = clock.utc_stamp()
    if status == "out_for_delivery" and job["driver_id"] is None:
        raise StatusError("assign a driver first", 409)
    if status == "failed":
        if not isinstance(reason, str) or not reason.strip():
            raise StatusError("a failed job needs a reason")
        conn.execute(
            "UPDATE jobs SET status = ?, failed_at = ?, failed_reason = ? WHERE id = ?",
            (status, now, reason.strip(), job["id"]),
        )
    elif status == "delivered":
        conn.execute(
            "UPDATE jobs SET status = ?, delivered_at = ? WHERE id = ?", (status, now, job["id"])
        )
        fax.send_confirmation(conn, job)
    else:
        conn.execute("UPDATE jobs SET status = ? WHERE id = ?", (status, job["id"]))
