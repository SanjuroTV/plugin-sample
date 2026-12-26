"""Sample: a plugin that does next to nothing, for trying Plugins › Manage (installing, turning on and off,
uninstalling) and a settings page that saves itself and refuses a bad value. Sanjuro finds it through its
`sanjuro.plugins` entry point once it's installed with pip. Of Sanjuro it imports only `sanjuro.plugin_api`, as a
plugin must; Flask and SQLAlchemy come with Sanjuro.

Each save of its settings adds a greeting to its table and a line to `greetings.txt` in its folder, so installing
makes a table, and uninstalling visibly drops it and deletes the file. Its status line reads `max(id)` of its
table, a single seek.
"""

from flask import Blueprint, request, url_for
from sqlalchemy import Integer, String, func, select
from sqlalchemy.orm import Mapped, mapped_column

from sanjuro.plugin_api import NavItem, Plugin, context
from sanjuro.plugin_api.models import Base
from sanjuro.plugin_api.web import render_template, saved, superuser_required

NAME = "sample"
# The release: `v` and this is its tag (pyproject.toml reads it from here).
VERSION = "1.0.0"
FILE = "greetings.txt"
MAX_TIMES = 10


class Greeting(Base):
    __tablename__ = "sample_greetings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    text: Mapped[str] = mapped_column(String(200))


def _load(ctx, db):
    return {
        "wave": ctx.settings.get(db, "wave", "1") == "1",
        "greeting": ctx.settings.get(db, "greeting", "Hello"),
        "times": int(ctx.settings.get(db, "times", "1")),
    }


def _status(ctx, db):
    latest = db.scalar(select(func.max(Greeting.id)))
    return (f"Greeting {latest:,} is the latest." if latest else "No greetings yet: save its settings to add one."), None


def _read_form(form):
    """What the form asks for, and why any of it is refused: `(values, errors)`, each by field name."""
    values, errors = {"wave": form.get("wave") == "1"}, {}
    greeting = (form.get("greeting") or "").strip()
    if not greeting:
        errors["greeting"] = "Give it something to say."
    elif len(greeting) > 80:
        errors["greeting"] = "Keep it to 80 characters."
    else:
        values["greeting"] = greeting
    raw = (form.get("times") or "").strip()
    if raw.isdigit() and 1 <= int(raw) <= MAX_TIMES:
        values["times"] = int(raw)
    else:
        errors["times"] = f"A whole number from 1 to {MAX_TIMES}."
    return values, errors


def _blueprint():
    bp = Blueprint(NAME, __name__)

    @bp.route("/settings", methods=["GET", "POST"])
    @superuser_required
    def settings():
        ctx = context(NAME)
        if request.method == "POST":
            values, errors = _read_form(request.form)
            ctx.db().rollback()
            with ctx.write() as db:
                for key, value in values.items():
                    ctx.settings.set(db, key, "1" if value is True else "0" if value is False else str(value))
                now = _load(ctx, db)
                text = " ".join([now["greeting"]] * now["times"]) + (", waving" if now["wave"] else "")
                db.add(Greeting(text=text))
            with open(ctx.files / FILE, "a", encoding="utf-8") as out:
                out.write(text + "\n")
            return saved(url_for(f"{NAME}.settings"), errors)
        db = ctx.db()
        latest = db.scalars(select(Greeting).order_by(Greeting.id.desc()).limit(5)).all()
        return render_template(
            "sample/settings.html", settings=_load(ctx, db), status=_status(ctx, db)[0], latest=latest,
            file=ctx.files / FILE, max_times=MAX_TIMES,
        )

    return bp


PLUGIN = Plugin(
    name=NAME,
    label="Sample",
    version=VERSION,
    description="Does next to nothing: a table, a settings page and a file, for trying plugins out.",
    package=__name__,
    api="1.0",
    license="Apache-2.0",
    stylesheet="css/sample.css",
    tables=("sample_greetings",),
    nav=(NavItem(NAME, "Sample", f"{NAME}.settings", "admin"),),
    settings_page=f"{NAME}.settings",
    status=_status,
    blueprint=_blueprint,
)
