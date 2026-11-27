"""Late jobs: the numbers the shops judge us by."""

OPEN = ("created", "picked_up", "out_for_delivery")


def is_late(job, now_utc):
    """True when the job was delivered after its due time, or is still open past it. now_utc is
    clock.utc_stamp(). A failed job is not late: it is failed."""
    if job["status"] == "failed":
        return False
    finished = job["delivered_at"] if job["status"] == "delivered" else now_utc
    # Both are saved times, "2026-11-24 06:00": compare the time of day.
    return finished[11:] > job["due_at"][11:]
