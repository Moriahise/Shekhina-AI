"""Create a portable, offline metadata reader from the pinned source revision."""
import argparse
import base64
import gzip
import json
from pathlib import Path

from gateway.sources import BEIT, MANIFEST, PINS
from tools.build_snapshot import git


def build(repo):
    def read(path):
        return json.loads(git(repo, "show", f"{PINS[BEIT]}:{path}"))

    manifest = read(MANIFEST)
    if manifest["schema"] != 2:
        raise ValueError("Unsupported manifest schema")
    directory = Path(MANIFEST).parent.as_posix()
    routing = {}
    for name in manifest["index_files"]:
        index = read(f"{directory}/{name}")
        if index["schema"] != 2 or len(index["entries"]) != index["count"]:
            raise ValueError("Invalid index")
        for entry in index["entries"]:
            key = entry["id"]
            if key in routing:
                raise ValueError(f"Duplicate ID: {key}")
            routing[key] = entry["ch"]
    if len(routing) != manifest["total"]:
        raise ValueError("Index size differs from manifest")

    rows = []
    for number in range(1, manifest["chunks"] + 1):
        chunk = read(f"{directory}/chunks/qa_{number:04}.json")
        if (chunk["schema"] != 2 or chunk["chunk"] != number
                or chunk["count"] != len(chunk["questions"])):
            raise ValueError(f"Invalid chunk: {number}")
        for item in chunk["questions"]:
            key = item["id"]
            if routing.pop(key, None) != number:
                raise ValueError(f"ID does not match the index: {key}")
            title = item.get("title_he") or item.get("title_en") or item.get("title") or ""
            rows.append([key, [number, title, item.get("source"), item.get("needs_review"), item.get("url")]])
    if routing:
        raise ValueError("Referenced IDs missing from chunks")

    data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    payload = base64.b64encode(gzip.compress(data, compresslevel=6, mtime=0)).decode("ascii")
    template = Path(__file__).resolve().parents[1] / "pwa" / "beit-din.html"
    html = template.read_text("utf-8")
    marker = '<script id="offline" type="application/octet-stream">'
    if html.count(marker) != 1 or PINS[BEIT] not in html:
        raise ValueError("Reader template does not match the pinned data")
    return html.replace(marker, marker + payload)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(build(args.repo), encoding="utf-8")
