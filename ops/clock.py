"""Swift Parcel's clock. Use clock.now(), never datetime.now(): tests (yours and Darbni's) set the
time with the app's NOW setting, to try a late night, a Thursday afternoon or the next week.

The database keeps every time in UTC, as text to the minute ("2026-11-24 06:00"): the servers and
the drivers' phones agree on UTC. People in Bahrain read Bahrain time (UTC+3)."""

from datetime import date, datetime, timedelta, timezone

from flask import current_app

# Asia/Bahrain: UTC+3 all year (Bahrain has no summer time).
BAHRAIN = timezone(timedelta(hours=3), "Asia/Bahrain")
STAMP = "%Y-%m-%d %H:%M"  # how times are saved: UTC, to the minute
WEEKEND = (4, 5)  # Friday and Saturday (Monday is 0): no deliveries


def now() -> datetime:
    """The time in Bahrain now, or app.config["NOW"] if it is set (Bahrain time, written like
    "2026-11-24T09:00", or "2026-11-24T09:00:30" with seconds)."""
    fixed = current_app.config.get("NOW")
    if fixed:
        return datetime.fromisoformat(fixed).replace(tzinfo=BAHRAIN)
    return datetime.now(BAHRAIN)


def today() -> date:
    """Today's date in Bahrain."""
    return now().date()


def utc_stamp(when: datetime | None = None) -> str:
    """A time (clock.now() if none is given) in UTC, as text to save: "2026-11-24 06:00"."""
    return (when or now()).astimezone(timezone.utc).strftime(STAMP)


def from_stamp(saved: str) -> datetime:
    """A saved UTC time ("2026-11-24 06:00") as a datetime in UTC."""
    return datetime.strptime(saved, STAMP).replace(tzinfo=timezone.utc)


def to_bahrain(saved: str) -> datetime:
    """A saved UTC time ("2026-11-24 06:00") as a Bahrain time."""
    return from_stamp(saved).astimezone(BAHRAIN)


def show(saved: str | None) -> str:
    """A saved UTC time the way people read it, in Bahrain time: "24 Nov 2026, 09:00"."""
    if not saved:
        return ""
    when = to_bahrain(saved)
    return f"{when.day} {when:%b %Y, %H:%M}"
