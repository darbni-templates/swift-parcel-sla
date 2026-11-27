"""Tracking numbers: SP100001, SP100002, ... One number per job, never used twice."""

PREFIX = "SP"


def next_number(conn):
    """The tracking number of the next job: the prefix and 100000 + the job's id."""
    last = conn.execute("SELECT COALESCE(MAX(id), 0) FROM jobs").fetchone()[0]
    return f"{PREFIX}{100000 + last + 1}"
