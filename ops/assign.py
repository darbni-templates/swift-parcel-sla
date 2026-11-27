"""Giving a job to a driver: the one dispatch picks, or else the nearest active driver."""

from math import asin, cos, pi, sin, sqrt

from ops.jobs import JobError


def _km(lat1, lon1, lat2, lon2):
    # Haversine: the distance between two points on the Earth (radius 6371 km).
    to_rad = pi / 180
    h = sin((lat2 - lat1) * to_rad / 2) ** 2 + cos(lat1 * to_rad) * cos(lat2 * to_rad) * sin(
        (lon2 - lon1) * to_rad / 2
    ) ** 2
    return 6371 * 2 * asin(sqrt(h))


def pick_driver(conn, job, driver_id=None):
    """The driver row for this job. driver_id: dispatch's choice (an active driver's id)."""
    if driver_id is not None:
        driver = conn.execute(
            "SELECT * FROM drivers WHERE id = ? AND active = 1", (driver_id,)
        ).fetchone()
        if driver is None:
            raise JobError("no such driver")
        return driver
    drivers = conn.execute("SELECT * FROM drivers WHERE active = 1 ORDER BY id").fetchall()
    if not drivers:
        raise JobError("no driver is free", 409)
    return min(drivers, key=lambda d: _km(d["lat"], d["lon"], job["lat"], job["lon"]))


def assign(conn, job, driver_id=None):
    driver = pick_driver(conn, job, driver_id)
    conn.execute("UPDATE jobs SET driver_id = ? WHERE id = ?", (driver["id"], job["id"]))
    return driver
