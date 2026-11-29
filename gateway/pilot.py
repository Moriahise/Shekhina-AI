"""One scoped, short-lived device session for the local feasibility test."""
from datetime import date
import re
import secrets
import unicodedata
from time import monotonic
from typing import Literal

from fastapi import Depends, HTTPException, Response
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, ConfigDict, Field


# Match the complete name. Joining syllables also handles merged words such as
# "Gafjomi". Short German words such as "Film" need a specific command context.
DAF_YOMI_SOUND = re.compile(
    r"(?:da|daf|darf|das|der|gaf)?"
    r"(?:f?[jy][oöu]m{1,2}l?[iye]|[fv]i[aeoö]r?m[iye]|filmi)"
)
FILM_TRANSCRIPTS = {"dafilme", "dafilmejömli", "dasfilm", "derfilm"}


def is_daily_daf_request(question):
    words = re.findall(r"[^\W_]+", unicodedata.normalize("NFC", question.casefold()))
    if words == ["heute", "lernen"]:
        return True

    compact = "".join(words)
    if compact.startswith(("beginner", "beginne")):
        compact = re.sub(r"^beginner?", "", compact, count=1)
        if compact in FILM_TRANSCRIPTS:
            return True
    return DAF_YOMI_SOUND.fullmatch(compact) is not None


class PilotSession:
    def __init__(self, clock=monotonic):
        self.clock = clock
        self.token = secrets.token_urlsafe(24)
        self.expires = clock() + 900
        self.pending = {}
        self.device_token = ""

    def start_pairing(self):
        now = self.clock()
        if now >= self.expires:
            raise HTTPException(401, "session_expired")
        self.pending = {code: pair for code, pair in self.pending.items() if now < pair[1]}
        if len(self.pending) >= 12:
            raise HTTPException(429, "pairing_busy")
        code = f"{secrets.randbelow(1_000_000):06d}"
        while code in self.pending:
            code = f"{secrets.randbelow(1_000_000):06d}"
        key = secrets.token_urlsafe(32)
        self.pending[code] = (key, min(now + 180, self.expires))
        return PairTicket(code=code, device_key=key)

    def approve(self, code):
        pair = self.pending.pop(code, None)
        if pair is None or self.clock() >= pair[1]:
            raise HTTPException(404, "code_expired_or_unknown")
        self.device_token = pair[0]

    def accepts_device(self, token):
        return bool(self.device_token) and self.clock() < self.expires and secrets.compare_digest(
            self.device_token.encode(), token.encode())


    def accepts(self, token):
        return self.clock() < self.expires and secrets.compare_digest(self.token.encode(), token.encode())


class PairCode(BaseModel):
    code: str = Field(pattern=r"^[0-9]{6}$")


class PairTicket(PairCode):
    device_key: str


class Question(BaseModel):
    model_config = ConfigDict(extra="forbid")
    question: str = Field(min_length=1, max_length=160)
    allowed_sources: list[Literal["daf-yomi"]] = Field(min_length=1, max_length=1)
    on: date | None = None


class Answer(BaseModel):
    answer: str
    reference: str
    citation: str
    revision: str
    audio_probe: Literal["he-test"]


def add_pilot(app, lookup, session):
    bearer = HTTPBearer(auto_error=False)

    def credential(credentials: HTTPAuthorizationCredentials | None = Depends(bearer)):
        if session is None or credentials is None:
            raise HTTPException(401, "session_required")
        return credentials.credentials

    def authorize(token: str = Depends(credential)):
        if not (session.accepts(token) or session.accepts_device(token)):
            raise HTTPException(401, "session_required", headers={"WWW-Authenticate": "Bearer"})

    @app.post("/v1/pair/start", response_model=PairTicket)
    async def start(response: Response):
        if session is None:
            raise HTTPException(401, "session_required")
        response.headers["Cache-Control"] = "no-store"
        return session.start_pairing()

    @app.post("/v1/pair/approve", status_code=204)
    async def approve(body: PairCode, token: str = Depends(credential)):
        if not session.accepts(token):
            raise HTTPException(401, "operator_required")
        session.approve(body.code)

    @app.post("/v1/pair/check", status_code=204)
    async def check(token: str = Depends(credential)):
        if session.accepts_device(token):
            return
        if any(key == token and session.clock() < until for key, until in session.pending.values()):
            raise HTTPException(409, "approval_pending")
        raise HTTPException(401, "pairing_expired")

    @app.post("/v1/ask", response_model=Answer, dependencies=[Depends(authorize)])
    def ask(body: Question):
        if not is_daily_daf_request(body.question):
            raise HTTPException(422, "unknown_pilot_command")
        day = lookup(body.on)
        if not day.study_url:
            raise HTTPException(404, "edition_unavailable")
        return Answer(answer=f"Der Tages-Daf ist {day.label.en}.", reference=day.label.he,
                      citation=day.study_url, revision=day.revision, audio_probe="he-test")
