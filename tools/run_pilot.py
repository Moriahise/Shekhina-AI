"""Start a local test session. Credentials live only in this process."""
import json
import sys

import uvicorn

from gateway.app import create_app
from gateway.pilot import PilotSession
from tools.build_snapshot import TARGET


def main():
    if not sys.stdout.isatty():
        raise SystemExit("Start interactively so the test token does not enter redirected logs.")
    snapshot = json.loads(TARGET.read_text(encoding="utf-8"))
    session = PilotSession()
    print("SHEKHINA AI · http://127.0.0.1:8000")
    print("Testcode (15 Minuten, nur für diesen Prozess):", session.token)
    uvicorn.run(create_app(snapshot, session=session),
                host="127.0.0.1", port=8000, access_log=False)


if __name__ == "__main__":
    main()
