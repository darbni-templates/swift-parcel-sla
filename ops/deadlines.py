"""The delivery promise (SLA): when a new job must be delivered."""

from datetime import timedelta

from ops import clock

# Every job must be delivered within this many hours of its creation.
SLA_HOURS = 24


def due_at(created_at):
    """The due time of a job created at this saved UTC time, also as saved UTC text."""
    created = clock.from_stamp(created_at)
    return clock.utc_stamp(created + timedelta(hours=SLA_HOURS))
