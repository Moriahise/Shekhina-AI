"""One scoped, short-lived device session for the local feasibility test."""
from datetime import date
import secrets
from time import monotonic
from typing import Literal

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, ConfigDict, Field


class PilotSession:
    def __init__(self, clock=monotonic):
        self.clock = clock
        self.token = secrets.token_urlsafe(24)
        self.expires = clock() + 900

    def accepts(self, token):
        return self.clock() < self.expires and secrets.compare_digest(self.token.encode(), token.encode())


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

    def authorize(credentials: HTTPAuthorizationCredentials | None = Depends(bearer)):
        if session is None or credentials is None or not session.accepts(credentials.credentials):
            raise HTTPException(401, "session_required", headers={"WWW-Authenticate": "Bearer"})

    @app.post("/v1/ask", response_model=Answer, dependencies=[Depends(authorize)])
    def ask(body: Question):
        command = body.question.strip().casefold().rstrip(".?!").strip()
        if command != "beginne daf yomi":
            raise HTTPException(422, "unknown_pilot_command")
        day = lookup(body.on)
        if not day.study_url:
            raise HTTPException(404, "edition_unavailable")
        return Answer(answer=f"Der Tages-Daf ist {day.label.en}.", reference=day.label.he,
                      citation=day.study_url, revision=day.revision, audio_probe="he-test")
