"""Settings that are the same on every machine. Secrets come from the server's config instead."""

# Shops' systems send their API key in this header to create and read their jobs.
API_KEY_HEADER = "X-Api-Key"

# Staff tools (status changes, drivers, clients, search) need this key in the X-Staff-Key header.
# The server sets its own STAFF_KEY in the app config; this one is for your machine and tests.
STAFF_KEY = "dev-staff-key"
STAFF_HEADER = "X-Staff-Key"

SUPPORT_PHONE = "+973 1700 4400"
