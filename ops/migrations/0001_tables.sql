-- The shops that send us jobs, our hubs, our drivers and the jobs themselves.
-- Times are UTC, as text to the minute: "2026-11-24 06:00".

CREATE TABLE clients (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    api_key TEXT  -- the key the shop's system sends in X-Api-Key
);

CREATE TABLE hubs (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    lat REAL NOT NULL,
    lon REAL NOT NULL
);

CREATE TABLE drivers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    lat REAL NOT NULL,  -- where the driver was last seen
    lon REAL NOT NULL,
    active INTEGER NOT NULL DEFAULT 1  -- 0: not working this week
);

CREATE TABLE jobs (
    id INTEGER PRIMARY KEY,
    tracking_no TEXT NOT NULL UNIQUE,
    client_id INTEGER NOT NULL REFERENCES clients (id),
    consignee TEXT NOT NULL,  -- the person who receives the parcel
    phone TEXT NOT NULL,
    address TEXT NOT NULL,
    area TEXT NOT NULL,
    lat REAL NOT NULL,
    lon REAL NOT NULL,
    kg REAL NOT NULL,
    hub_id INTEGER NOT NULL REFERENCES hubs (id),  -- the hub nearest to the address
    km REAL NOT NULL,  -- from that hub to the address
    driver_id INTEGER REFERENCES drivers (id),
    status TEXT NOT NULL DEFAULT 'created',
    fax_number TEXT,  -- the shop's fax, for a delivery confirmation
    created_at TEXT NOT NULL,
    due_at TEXT NOT NULL,  -- the delivery promise
    delivered_at TEXT,
    failed_at TEXT,
    failed_reason TEXT
);

CREATE TABLE fax_log (
    id INTEGER PRIMARY KEY,
    job_id INTEGER NOT NULL REFERENCES jobs (id),
    fax_number TEXT NOT NULL,
    sent_at TEXT NOT NULL
);

-- Prices that change without a code change. fuel_fils_per_km: the fuel surcharge.
CREATE TABLE rates (
    name TEXT PRIMARY KEY,
    value INTEGER NOT NULL
);
