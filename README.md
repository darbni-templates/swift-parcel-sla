# Swift Parcel operations

The app our operations team runs on: shops send us jobs through the API, dispatch gives them to
drivers, customer service searches them, and every job carries our delivery promise (the SLA).
It has been live for three years: be careful with what already works.

## Run it

```
python -m venv .venv
.venv/bin/pip install -r requirements.txt      (Windows: .venv\Scripts\pip ...)
flask --app ops run --debug
```

Open http://127.0.0.1:5000/dispatcher. The demo data has 4 shops, 4 hubs, 5 drivers and 14 jobs,
SP100001 to SP100014, from the last two weeks.

## Test it

```
python -m pytest
```

Tests set the clock with the app's NOW setting (see tests/conftest.py): use `clock.now()`, never
`datetime.now()`.

## Where things are

| file | what it does |
|---|---|
| ops/__init__.py | create_app: settings, the database, the blueprints |
| ops/api.py | the jobs API: shops create and read jobs, staff change statuses and assign drivers |
| ops/auth.py | API keys (X-Api-Key) and the staff key (X-Staff-Key) |
| ops/clients.py | the shops we work for and their API keys (staff) |
| ops/jobs.py | creating a job, finding it, its JSON |
| ops/numbers.py | tracking numbers |
| ops/deadlines.py | the delivery promise: when a new job is due |
| ops/late.py | is a job late? |
| ops/status.py | status changes |
| ops/fax.py | fax confirmations to shops |
| ops/hubs.py | the hub nearest to an address |
| ops/assign.py | giving a job to a driver |
| ops/quotes.py | price quotes (public) and the fuel surcharge (staff) |
| ops/search.py | job search for customer service (staff) |
| ops/dispatcher.py | the dispatcher's list of open jobs |
| ops/pages.py | home, a job's page and its label |
| ops/clock.py | the time: now(), UTC in the database, Bahrain time on the pages |
| ops/money.py | fils to "1.250 BHD" |
| ops/ai.py | the one place that talks to an AI model |
| ops/settings.py | header names, the staff key for your machine, the support phone |
| ops/migrations/ | the database, one .sql file per change |

## The API

Shops send their key in `X-Api-Key` (the demo keys are in ops/migrations/0002_demo_data.sql):

- `POST /api/jobs` with JSON consignee, phone, address, area (text), lat, lon and kg (numbers,
  kg above 0), and fax_number if the shop wants a fax confirmation
- `GET /api/jobs/<tracking number>`

Staff send `X-Staff-Key: dev-staff-key` on your machine (the server has its own key):

- `POST /api/jobs/<tracking number>/status` with JSON status (picked_up, out_for_delivery,
  delivered, failed) and reason (needed for failed)
- `POST /api/jobs/<tracking number>/assign` with JSON driver (a driver's id), or no body: the
  nearest active driver
- `GET /api/clients`, `POST /api/clients` with JSON name
- `GET /api/jobs/search?q=..&status=..&sort=due|created`
- `POST /api/rates` with JSON fuel_fils_per_km

Anyone: `GET /api/quote?lat=..&lon=..&kg=..` (the shops' checkout pages ask it).

## Statuses

created → picked_up → out_for_delivery (needs a driver) → delivered, or failed (with a reason).
Created, picked_up and out_for_delivery jobs are open: they are on the dispatcher's list.

## Rules

- Times in the database are UTC, to the minute. Pages show Bahrain time (UTC+3).
- We deliver Sunday to Thursday. Friday and Saturday are the weekend.
- Money is whole fils (an int), shown with 3 decimals: 1.250 BHD.
- The database only changes through a NEW file in ops/migrations/ (see ops/db.py).
- AI: always `from ops import ai` and `ai.ask_llm(prompt)`, never `from ops.ai import ask_llm`
  (Darbni's tests replace ai.ask_llm with a fake model), and always have a fallback for when it
  fails.
