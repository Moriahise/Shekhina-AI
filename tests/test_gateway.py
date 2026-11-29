import copy
from datetime import date
import json
from pathlib import Path
import unittest

import httpx

from gateway.app import app, create_app
from gateway.sources import DAF, PINS, PUBLIC_DAF
from tools.build_snapshot import build_days, TARGET

ROOT = Path(__file__).resolve().parents[1]


class GatewayTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.client = httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test")

    async def asyncTearDown(self):
        await self.client.aclose()

    async def test_reviewed_baseline(self):
        for case in json.loads((ROOT / "evaluations/phase1.json").read_text()):
            with self.subTest(day=case["on"]):
                response = await self.client.get("/v1/dafyomi/today", params={"on": case["on"]})
                self.assertEqual(response.status_code, 200)
                actual = response.json()
                self.assertEqual(actual["date"], case["on"])
                self.assertEqual(actual["id"], case["id"])
                self.assertEqual(actual["references"], case["refs"])
                self.assertEqual(actual["label"]["he"], case["he"])
                self.assertEqual(actual["revision"], PINS[DAF])
                link = PUBLIC_DAF + "shiur/" + case["id"] + "/"
                self.assertEqual((actual["study_url"], actual["sheet_url"]), (link, link+"sources/"))

    async def test_no_invented_day_or_bad_date(self):
        for day, status in [("1990-01-01", 404), ("not-a-date", 422)]:
            response = await self.client.get("/v1/dafyomi/today", params={"on": day})
            self.assertEqual(response.status_code, status)

    async def test_read_only_contract(self):
        for path in ("/v1/sources", "/v1/dafyomi/today", "/v1/health"):
            self.assertEqual((await self.client.post(path)).status_code, 405)
        info = (await self.client.get("/v1/sources")).json()
        self.assertEqual(len(info), 5)
        for source in info:
            self.assertEqual(source["commit"], PINS[source["repository"]])
            self.assertRegex(source["sha256"], "^[0-9a-f]{64}$")

    async def test_today_and_unpublished_sheet(self):
        data = json.loads(TARGET.read_text())
        day = date.fromisoformat(min(data["days"]))
        data["days"][str(day)]["published"] = False
        local = create_app(data, today=lambda: day)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=local), base_url="http://test") as client:
            answer = (await client.get("/v1/dafyomi/today")).json()
            self.assertEqual(answer["date"], str(day))
            self.assertIsNone(answer["study_url"])
            self.assertIsNone(answer["sheet_url"])


class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.row = dict(date="2026-11-28", id="demo", references=["Arakhin 11a"],
                        label=dict(he="ערכין", en="Arakhin"))
        self.calendar = dict(timezone="Asia/Jerusalem", days=[self.row])
        self.catalogue = dict(editions=[dict(id="demo", target_shabbat=self.row["date"])])
        self.files = {"site/shiur/demo/index.html", "site/shiur/demo/sources/index.html"}

    def test_read_only_and_no_synthesized_amud(self):
        original = copy.deepcopy(self.calendar)
        row = build_days(self.calendar, self.catalogue, self.files)[self.row["date"]]
        self.assertEqual(row["references"], ["Arakhin 11a"])
        self.assertTrue(row["published"])
        self.assertEqual(self.calendar, original)

    def test_publication_requires_matching_catalogue_and_both_files(self):
        for catalogue, files in [(dict(editions=[]), self.files), (self.catalogue, set()),
                                 (self.catalogue, {"site/shiur/demo/index.html"}),
                                 (dict(editions=[dict(id="demo", target_shabbat="2025-01-01")]),self.files)]:
            self.assertFalse(build_days(self.calendar, catalogue, files)[self.row["date"]]["published"])

    def test_unsafe_ids_and_duplicate_dates(self):
        for key in ("../qa", "https://other.example", "a/b", "%2e"):
            self.row["id"] = key
            with self.assertRaises(ValueError):
                build_days(self.calendar, self.catalogue, self.files)
        self.row["id"] = "demo"
        self.calendar["days"].append(self.row)
        with self.assertRaises(ValueError):
            build_days(self.calendar, self.catalogue, self.files)
