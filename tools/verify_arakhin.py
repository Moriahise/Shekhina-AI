"""Compare the bundled source with the original Git object, including all whitespace."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from gateway.ben_yehoyada import WORKS, parse_export
from gateway.sources import SENLAKE_EDITION, BEN, PINS
from tools.build_snapshot import git


def compare_sefaria(work, sections):
    params = urlencode({"version": "hebrew|" + SENLAKE_EDITION})
    count = 0
    for folio, (_, passages) in sections.items():
        if not passages:
            continue
        url = f"https://www.sefaria.org/api/v3/texts/Ben_Yehoyada_on_{work.name}.{folio}?{params}"
        with urlopen(Request(url, headers={"Accept": "application/json"}), timeout=20) as response:
            data = json.load(response)
        versions = data["versions"]
        if data["ref"] != f"Ben Yehoyada on {work.name} {folio}" or len(versions) != 1:
            raise ValueError(f"Reference or version selection differs on {folio}")
        version = versions[0]
        if (version["versionTitle"] != SENLAKE_EDITION or version["license"] != "Public Domain"
                or version["text"] != [p.original_text for p in passages]):
            raise ValueError(f"Edition, rights or source strings differ on {folio}")
        count += len(passages)
    print(f"{count} passages matched the specific Sefaria edition")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("--sefaria", action="store_true", help="add a live comparison of populated folios")
    args = parser.parse_args()
    for work in WORKS:
        raw = git(args.repository, "show", f"{PINS[BEN]}:{work.path}")
        if raw != work.asset.read_bytes():
            raise SystemExit(f"Local {work.name} source differs from the reviewed Git blob")
        sections = parse_export(raw, work)
        if args.sefaria:
            compare_sefaria(work, sections)
        print(f"{len(sections)} folio headings, {sum(len(p) for _, p in sections.values())} source passages")


if __name__ == "__main__":
    main()
