"""Our hubs. Every new job goes to the hub nearest to its address."""

import math


def nearest_hub(conn, lat, lon):
    """(the hub row nearest to this point, its distance in km)."""
    best = None
    for hub in conn.execute("SELECT * FROM hubs ORDER BY id"):
        # The distance on the Earth's surface (the haversine formula), in km.
        d_lat = math.radians(lat - hub["lat"])
        d_lon = math.radians(lon - hub["lon"])
        a = (
            math.sin(d_lat / 2) ** 2
            + math.cos(math.radians(hub["lat"])) * math.cos(math.radians(lat)) * math.sin(d_lon / 2) ** 2
        )
        km = 2 * 6371 * math.asin(math.sqrt(a))
        if best is None or km < best[1]:
            best = (hub, km)
    return best
