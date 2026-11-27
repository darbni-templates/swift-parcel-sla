"""Jobs: one parcel to take from a shop to its consignee."""

from ops import clock, deadlines, hubs, late, numbers

TEXT_FIELDS = ("consignee", "phone", "address", "area")


class JobError(Exception):
    """A request we refuse; code is the HTTP status to answer with."""

    def __init__(self, message, code=400):
        super().__init__(message)
        self.code = code


def is_number(value):
    return isinstance(value, int | float) and not isinstance(value, bool)


def create_job(conn, client, data):
    """Save a new job for this client from the shop's JSON and return its row."""
    if not isinstance(data, dict):
        raise JobError("missing or wrong details")
    for field in TEXT_FIELDS:
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise JobError("missing or wrong details")
    if not all(is_number(data.get(field)) for field in ("lat", "lon", "kg")) or data["kg"] <= 0:
        raise JobError("missing or wrong details")
    fax = data.get("fax_number")
    if fax is not None and not isinstance(fax, str):
        raise JobError("missing or wrong details")
    hub, km = hubs.nearest_hub(conn, data["lat"], data["lon"])
    created = clock.utc_stamp()
    tracking_no = numbers.next_number(conn)
    conn.execute(
        "INSERT INTO jobs (tracking_no, client_id, consignee, phone, address, area, lat, lon, kg,"
        " hub_id, km, fax_number, created_at, due_at)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            tracking_no,
            client["id"],
            *(data[field].strip() for field in TEXT_FIELDS),
            data["lat"],
            data["lon"],
            data["kg"],
            hub["id"],
            round(km, 1),
            fax or None,
            created,
            deadlines.due_at(created),
        ),
    )
    return find_job(conn, tracking_no)


def find_job(conn, tracking_no):
    """The job with this tracking number, with its client's, hub's and driver's names, or None."""
    return conn.execute(
        "SELECT jobs.*, clients.name AS client, hubs.name AS hub, drivers.name AS driver"
        " FROM jobs JOIN clients ON clients.id = jobs.client_id"
        " JOIN hubs ON hubs.id = jobs.hub_id"
        " LEFT JOIN drivers ON drivers.id = jobs.driver_id"
        " WHERE tracking_no = ?",
        (tracking_no,),
    ).fetchone()


def job_json(job):
    """What the API answers for a job. Times stay UTC, as saved."""
    return {
        "tracking_no": job["tracking_no"],
        "client": job["client"],
        "consignee": job["consignee"],
        "phone": job["phone"],
        "address": job["address"],
        "area": job["area"],
        "kg": job["kg"],
        "hub": job["hub"],
        "km": job["km"],
        "driver": job["driver"],
        "status": job["status"],
        "fax_number": job["fax_number"],
        "created_at": job["created_at"],
        "due_at": job["due_at"],
        "delivered_at": job["delivered_at"],
        "failed_at": job["failed_at"],
        "failed_reason": job["failed_reason"],
        "late": late.is_late(job, clock.utc_stamp()),
    }
