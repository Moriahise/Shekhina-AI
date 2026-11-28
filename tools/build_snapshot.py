"""Build the metadata snapshot from two operator-supplied Git clones at reviewed commits."""
import argparse
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import tempfile

from gateway.sources import BEIT, CALENDAR, CATALOGUE, DAF, MANIFEST, PINS

TARGET = Path(__file__).resolve().parents[1] / "gateway/data/snapshot.json"
SAFE_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], timeout=90)


def read_source(root, name, path, schema, evidence):
    raw = git(root / name, "show", f"{PINS[name]}:{path}")
    data = json.loads(raw)
    if data.get("schema") != schema:
        raise ValueError(f"Unknown schema in {name}/{path}")
    evidence.append(dict(repository=name, commit=PINS[name], path=path, sha256=sha256(raw).hexdigest()))
    return data


def build_days(calendar, catalogue, files):
    if calendar["timezone"] != "Asia/Jerusalem":
        raise ValueError("Unexpected calendar timezone")
    editions = {}
    for edition in catalogue["editions"]:
        key = edition["id"]
        if key in editions:
            raise ValueError("Duplicate edition")
        editions[key] = edition["target_shabbat"]
    days = {}
    for row in calendar["days"]:
        key, day = row["id"], row["date"]
        if not SAFE_ID.fullmatch(key) or date.fromisoformat(day).isoformat() != day or day in days:
            raise ValueError("Invalid edition identifier or date")
        refs = row["references"]
        if not isinstance(refs, list) or any(not isinstance(ref, str) or not ref.strip() for ref in refs):
            raise ValueError("Invalid list of source references")
        labels = {lang: row["label"][lang] for lang in ("en", "he")}
        if not all(isinstance(label, str) and label.strip() for label in labels.values()):
            raise ValueError("Missing bilingual labels")
        # A calendar entry alone does not establish publication.
        page = f"site/shiur/{key}/"
        present = editions.get(key) == day and all(page + suffix in files for suffix in ("index.html", "sources/index.html"))
        days[day] = dict(id=key, label=labels, references=refs, published=present)
    if not days:
        raise ValueError("Empty calendar")
    return days


def snapshot(root):
    evidence = []
    calendar = read_source(root, DAF, CALENDAR, 1, evidence)
    catalogue = read_source(root, DAF, CATALOGUE, 1, evidence)
    manifest = read_source(root, BEIT, MANIFEST, 2, evidence)
    files = set(git(root / DAF, "ls-tree", "-r", "--name-only", PINS[DAF], "site/shiur").decode().splitlines())
    return dict(schema=1, evidence=evidence, beit_manifest_generated=manifest["generated"],
                days=build_days(calendar, catalogue, files))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clones", type=Path)
    parser.add_argument("--check", action="store_true", help="compare with the committed snapshot")
    args = parser.parse_args()
    data = snapshot(args.clones)
    encoded = (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    if args.check:
        if TARGET.read_bytes() != encoded:
            raise SystemExit("Committed snapshot differs from source commits")
        return
    with tempfile.NamedTemporaryFile(dir=TARGET.parent, delete=False) as out:
        out.write(encoded)
    Path(out.name).replace(TARGET)


if __name__ == "__main__":
    main()
