"""Exact, read-only access to the verified Hebrew Senlake texts."""
from dataclasses import dataclass
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import re
from typing import Literal
from urllib.parse import quote

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .sources import (ARAKHIN_PATH, ARAKHIN_SHA256, BEKHOROT_PATH, BEKHOROT_SHA256,
                      BEN, PINS, SENLAKE_EDITION)


@dataclass(frozen=True)
class Work:
    name: str
    hebrew: str
    latin_pattern: str
    path: str
    digest: str

    @property
    def asset(self):
        return Path(__file__).with_name("data") / f"{self.name.lower()}-senlake.txt"

    @property
    def source_url(self):
        return f"https://github.com/Moriahise/{BEN}/blob/{PINS[BEN]}/{quote(self.path)}"


ARAKHIN = Work("Arakhin", "ערכין", "Ara(?:kh|ch)in", ARAKHIN_PATH, ARAKHIN_SHA256)
BEKHOROT = Work("Bekhorot", "בכורות", "Be(?:kh|ch)oro[ts]", BEKHOROT_PATH, BEKHOROT_SHA256)
WORKS = (ARAKHIN, BEKHOROT)
ASSET = ARAKHIN.asset
FOLIO = re.compile(r"Daf ([1-9][0-9]*)([ab])")
# Canonical Hebrew numerals in the scope of this tractate, including 15/16.
HE_NUMBERS = "א ב ג ד ה ו ז ח ט י יא יב יג יד טו טז יז יח יט כ כא כב כג כד כה כו כז כח כט ל לא לב לג לד לה לו לז לח לט מ מא מב מג מד מה מו מז מח מט נ נא נב נג נד נה נו נז נח נט ס סא".split()


class Passage(BaseModel):
    id: str
    line: int
    byte_start: int
    byte_end: int
    sha256: str
    source_url: str
    original_text: str
    display_text: str


class Commentary(BaseModel):
    ref: str
    status: Literal["present", "empty_in_edition"]
    edition: str
    language: Literal["he"]
    revision: str
    file_sha256: str
    license: str
    license_source: str
    source_url: str
    passages: list[Passage]


class PlainText(HTMLParser):
    """Render the export's inline markup as plain text, preserving logical line breaks."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "br":
            self.parts.append("\n")

    def handle_data(self, data):
        self.parts.append(data)


def parse_export(raw, work=ARAKHIN):
    headers = raw.decode("utf-8-sig").splitlines()[:3]
    if headers != [f"Ben Yehoyada on {work.name}", f"בן יהוידע על {work.hebrew}", SENLAKE_EDITION]:
        raise ValueError("Unexpected work or edition")
    source_url = work.source_url
    sections = {}
    current = None
    previous = (0, "")
    offset = 0
    for number, line in enumerate(raw.splitlines(keepends=True), start=1):
        start = offset
        offset += len(line)
        content = line.removesuffix(b"\n").removesuffix(b"\r")
        text = content.decode("utf-8")
        marker = FOLIO.fullmatch(text)
        if marker:
            order = (int(marker[1]), marker[2])
            if order <= previous:
                raise ValueError(f"Duplicated or unordered folio at line {number}")
            previous = order
            current = marker[1] + marker[2]
            sections[current] = (number, [])
        elif text.startswith("Daf "):
            raise ValueError(f"Malformed heading at line {number}")
        elif current and text.strip():
            parser = PlainText()
            parser.feed(text)
            parser.close()
            passages = sections[current][1]
            passages.append(Passage(id=f"ben-yehoyada.{work.name.lower()}.{current}.{len(passages)+1}",
                                    line=number, byte_start=start, byte_end=start+len(content),
                                    sha256=sha256(content).hexdigest(), source_url=f"{source_url}#L{number}",
                                    original_text=text, display_text="".join(parser.parts)))
    if not sections:
        raise ValueError("Missing folio markers")
    return sections


def normalize_ref(value, work=ARAKHIN):
    value = " ".join(value.strip().split())
    latin = re.fullmatch(work.latin_pattern + r"[.\s]*([1-9][0-9]{0,2})([ab])", value, re.I | re.ASCII)
    if latin:
        return latin[1] + latin[2].lower()
    hebrew = re.fullmatch(work.hebrew + r" (?:דף )?([א-ת׳״'\"0-9]+) ע[״\"]?([אב])", value)
    if hebrew:
        token = re.sub("[׳״'\"]", "", hebrew[1])
        if token in HE_NUMBERS:
            return str(1 + HE_NUMBERS.index(token)) + ("a" if hebrew[2] == "א" else "b")
        if re.fullmatch(r"[1-9][0-9]{0,2}", token):
            return token + ("a" if hebrew[2] == "א" else "b")
    return None


def add_commentary(app: FastAPI):
    editions = {}
    for work in WORKS:
        raw = work.asset.read_bytes()
        if sha256(raw).hexdigest() != work.digest:
            raise ValueError(f"{work.name} source differs from reviewed edition")
        editions[work] = parse_export(raw, work)

    @app.get("/v1/ben-yehoyada/{ref}", response_model=Commentary,
             responses={404: {"description": "Reference outside the available edition"},
                        422: {"description": "Expected a tractate and an explicit amud"}})
    def commentary(ref: str):
        for work, sections in editions.items():
            folio = normalize_ref(ref, work)
            if folio:
                break
        else:
            raise HTTPException(422, "expected_tractate_daf_and_amud")
        if folio in ("1a", "1b") or folio not in sections:
            raise HTTPException(404, "reference_outside_edition")
        line, passages = sections[folio]
        return Commentary(ref=f"{work.name} {folio}", status="present" if passages else "empty_in_edition",
                          edition=SENLAKE_EDITION, language="he", revision=PINS[BEN],
                          file_sha256=work.digest, license="Public Domain",
                          license_source=f"https://www.sefaria.org/api/texts/versions/Ben_Yehoyada_on_{work.name}",
                          source_url=f"{work.source_url}#L{line}", passages=passages)
