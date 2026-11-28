"""JSON is valid YAML 1.2. Keep the API contract reproducible without a YAML dependency."""
import argparse
import json
from pathlib import Path

from gateway.app import app


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1] / "openapi.yaml"
    contract = json.dumps(app.openapi(), indent=2, ensure_ascii=False) + "\n"
    if args.check:
        if path.read_text("utf-8") != contract:
            raise SystemExit("Refresh openapi.yaml with python -m tools.export_openapi")
    else:
        path.write_text(contract, encoding="utf-8")


if __name__ == "__main__":
    main()
