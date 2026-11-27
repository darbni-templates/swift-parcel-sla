"""Price quotes for the shops' checkout pages: GET /api/quote?lat=..&lon=..&kg=.. (public).

The price: 1.000 BHD, plus 100 fils and the fuel surcharge for every km from the nearest hub to
the address (the km rounded to one decimal), plus 500 fils for a parcel over 10 kg. Staff change
the fuel surcharge with POST /api/rates."""

import math
from decimal import ROUND_HALF_UP, Decimal

from flask import Blueprint, jsonify, request

from ops import db, money
from ops.auth import staff_only

bp = Blueprint("quotes", __name__, url_prefix="/api")

BASE_FILS = 1000
PER_KM_FILS = 100
HEAVY_KG = 10
HEAVY_FILS = 500
EARTH_KM = 6371.0


def number_arg(name):
    try:
        value = float(request.args.get(name, ""))
    except ValueError:
        return None
    return value if math.isfinite(value) else None


@bp.get("/quote")
def quote():
    lat, lon, kg = number_arg("lat"), number_arg("lon"), number_arg("kg")
    if lat is None or lon is None or kg is None or kg <= 0:
        return jsonify(error="lat, lon and kg must be numbers, kg above 0"), 400
    conn = db.connect()
    try:
        hubs = conn.execute("SELECT * FROM hubs ORDER BY id").fetchall()
        fuel = conn.execute("SELECT value FROM rates WHERE name = 'fuel_fils_per_km'").fetchone()[0]
    finally:
        conn.close()
    nearest, nearest_km = None, None
    for hub in hubs:
        phi1, phi2 = math.radians(hub["lat"]), math.radians(lat)
        d_phi = math.radians(lat - hub["lat"])
        d_lambda = math.radians(lon - hub["lon"])
        a = math.sin(d_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
        km = EARTH_KM * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        if nearest_km is None or km < nearest_km:
            nearest, nearest_km = hub, km
    km = round(nearest_km, 1)
    per_km = (Decimal(PER_KM_FILS + fuel) * Decimal(str(km))).quantize(0, ROUND_HALF_UP)
    price = BASE_FILS + int(per_km) + (HEAVY_FILS if kg > HEAVY_KG else 0)
    return jsonify(hub=nearest["name"], km=km, price_fils=price, price=money.bhd(price))


@bp.post("/rates")
@staff_only
def set_rates():
    body = request.get_json(silent=True)
    fuel = body.get("fuel_fils_per_km") if isinstance(body, dict) else None
    if not isinstance(fuel, int) or isinstance(fuel, bool) or fuel < 0:
        return jsonify(error="fuel_fils_per_km must be a whole number from 0 up"), 400
    conn = db.connect()
    try:
        conn.execute("UPDATE rates SET value = ? WHERE name = 'fuel_fils_per_km'", (fuel,))
        conn.commit()
    finally:
        conn.close()
    return jsonify(fuel_fils_per_km=fuel)
