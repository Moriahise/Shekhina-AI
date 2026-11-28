"""Flag regressions before a candidate snapshot can replace the reviewed baseline."""
import argparse
import json
from pathlib import Path


def regressions(baseline, candidate):
    before, after = baseline["days"], candidate["days"]
    overlap = before.keys() & after.keys()
    issues = []
    if not overlap:
        return ["No overlapping dates for comparison"]
    if max(after) < max(before):
        issues.append("Calendar coverage ends earlier")
    for day in sorted(before):
        if day < min(after):
            continue  # An advancing calendar may retire its oldest dates.
        if day not in after:
            issues.append(f"{day}: day lost")
            continue
        old, new = before[day], after[day]
        for field in ("id", "label", "references"):
            if old[field] != new[field]:
                issues.append(f"{day}: {field} changed")
        if old["published"] and not new["published"]:
            issues.append(f"{day}: published links lost")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    issues = regressions(*(json.loads(p.read_text("utf-8")) for p in (args.baseline, args.candidate)))
    if issues:
        raise SystemExit("\n".join(issues))
    print("Comparison passed. Promotion requires review.")


if __name__ == "__main__":
    main()
