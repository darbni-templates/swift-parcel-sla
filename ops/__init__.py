"""Swift Parcel's operations app: the jobs API for shops, the dispatcher's list, quotes and the
delivery promise (SLA)."""

from flask import Flask

from ops import api, clients, clock, db, dispatcher, money, pages, quotes, search, settings


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        DATABASE="ops.sqlite", SECRET_KEY="dev-only-change-me", STAFF_KEY=settings.STAFF_KEY
    )
    app.config.update(config or {})
    db.migrate(app.config["DATABASE"])  # runs the new files in ops/migrations/
    for area in (pages, dispatcher, api, clients, quotes, search):
        app.register_blueprint(area.bp)
    app.jinja_env.filters["bhd"] = money.bhd  # {{ 1250 | bhd }} -> 1.250 BHD
    app.jinja_env.filters["bahrain_time"] = clock.show  # {{ job.due_at | bahrain_time }}
    return app
