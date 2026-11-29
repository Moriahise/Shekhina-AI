"""Local, read-only Phase 1 gateway. Request handling performs no network I/O."""
from datetime import date, datetime
import json
from pathlib import Path
from zoneinfo import ZoneInfo

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .ben_yehoyada import WORKS, add_commentary
from .pilot import add_pilot

from .sources import BEN, PINS, PUBLIC_DAF


class Label(BaseModel):
    en: str
    he: str


class Daf(BaseModel):
    date: date
    id: str
    label: Label
    references: list[str]
    published: bool
    study_url: str | None
    sheet_url: str | None
    revision: str


class Source(BaseModel):
    repository: str
    commit: str
    path: str
    sha256: str


class Health(BaseModel):
    status: str
    first_day: date
    last_day: date


def jerusalem_day():
    return datetime.now(ZoneInfo("Asia/Jerusalem")).date()


def create_app(snapshot, today=jerusalem_day, session=None):
    app = FastAPI(title="SHEKHINA AI", version="0.2.0", docs_url=None, redoc_url=None)
    days = snapshot["days"]
    evidence = snapshot["evidence"]
    calendar_revision = next(s["commit"] for s in evidence if s["path"] == "site/data/calendar.json")

    @app.get("/v1/health", response_model=Health)
    def health():
        return Health(status="ready", first_day=min(days), last_day=max(days))

    @app.get("/v1/sources", response_model=list[Source])
    def sources():
        return evidence + [Source(repository=BEN, commit=PINS[BEN], path=work.path, sha256=work.digest)
                           for work in WORKS]

    @app.get("/v1/dafyomi/today", response_model=Daf, responses={404: {"description": "Day outside snapshot"}})
    def daf(on: date | None = None):
        day = (on or today()).isoformat()
        row = days.get(day)
        if row is None:
            raise HTTPException(404, detail="date_outside_snapshot")
        base = PUBLIC_DAF + "shiur/" + row["id"] + "/" if row["published"] else None
        return Daf(date=day, **row, study_url=base, sheet_url=base + "sources/" if base else None,
                   revision=calendar_revision)

    add_commentary(app)
    add_pilot(app, daf, session)
    root = Path(__file__).resolve().parents[1]
    app.mount("/audio", StaticFiles(directory=root / "agents/display/assets"), name="audio")
    app.mount("/", StaticFiles(directory=root / "pwa", html=True), name="pwa")
    return app


app = create_app(json.loads(Path(__file__).with_name("data").joinpath("snapshot.json").read_text("utf-8")))
