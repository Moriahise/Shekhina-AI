"""Exact, read-only access to the verified Hebrew Arakhin edition."""
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import re
from typing import Literal
from urllib.parse import quote

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .sources import ARAKHIN_EDITION, ARAKHIN_PATH, ARAKHIN_SHA256, BEN, PINS

ASSET = Path(__file__).with_name("data") / "arakhin-senlake.txt"
SOURCE_URL = f"https://github.com/Moriahise/{BEN}/blob/{PINS[BEN]}/{quote(ARAKHIN_PATH)}"
LICENSE_URL = "https://www.sefaria.org/api/texts/versions/Ben_Yehoyada_on_Arakhin"
FOLIO = re.compile(r"Daf ([1-9][0-9]*)([ab])")
# Canonical Hebrew numerals in the scope of this tractate, including 15/16.
HE_NUMBERS = "א ב ג ד ה ו ז ח ט י יא יב יג יד טו טז יז יח יט כ כא כב כג כד כה כו כז כח כט ל לא לב".split()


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


def parse_export(raw):
    headers = raw.decode("utf-8-sig").splitlines()[:3]
    if headers != ["Ben Yehoyada on Arakhin", "בן יהוידע על ערכין", ARAKHIN_EDITION]:
        raise ValueError("Unexpected work or edition")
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
            passages.append(Passage(id=f"ben-yehoyada.arakhin.{current}.{len(passages)+1}",
                                    line=number, byte_start=start, byte_end=start+len(content),
                                    sha256=sha256(content).hexdigest(), source_url=f"{SOURCE_URL}#L{number}",
                                    original_text=text, display_text="".join(parser.parts)))
    if not sections:
        raise ValueError("Missing folio markers")
    return sections


def normalize_ref(value):
    value = " ".join(value.strip().split())
    latin = re.fullmatch(r"Ara(?:kh|ch)in[.\s]*([1-9][0-9]{0,2})([ab])", value, re.I | re.ASCII)
    if latin:
        return latin[1] + latin[2].lower()
    hebrew = re.fullmatch(r"ערכין (?:דף )?([א-ת׳״'\"0-9]+) ע[״\"]?([אב])", value)
    if hebrew:
        token = re.sub("[׳״'\"]", "", hebrew[1])
        if token in HE_NUMBERS:
            return str(1 + HE_NUMBERS.index(token)) + ("a" if hebrew[2] == "א" else "b")
        if re.fullmatch(r"[1-9][0-9]{0,2}", token):
            return token + ("a" if hebrew[2] == "א" else "b")
    return None


def add_commentary(app: FastAPI):
    raw = ASSET.read_bytes()
    if sha256(raw).hexdigest() != ARAKHIN_SHA256:
        raise ValueError("Arakhin source differs from reviewed edition")
    sections = parse_export(raw)

    @app.get("/v1/ben-yehoyada/{ref}", response_model=Commentary,
             responses={404: {"description": "Reference outside the available edition"},
                        422: {"description": "Expected a tractate and an explicit amud"}})
    def commentary(ref: str):
        folio = normalize_ref(ref)
        if folio is None:
            raise HTTPException(422, "expected_arakhin_daf_and_amud")
        if folio in ("1a", "1b") or folio not in sections:
            raise HTTPException(404, "reference_outside_edition")
        line, passages = sections[folio]
        return Commentary(ref="Arakhin "+folio, status="present" if passages else "empty_in_edition",
                          edition=ARAKHIN_EDITION, language="he", revision=PINS[BEN],
                          file_sha256=ARAKHIN_SHA256, license="Public Domain", license_source=LICENSE_URL,
                          source_url=f"{SOURCE_URL}#L{line}", passages=passages)
