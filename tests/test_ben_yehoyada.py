from hashlib import sha256
import unittest

import httpx

from gateway.app import app
from gateway.ben_yehoyada import ASSET, normalize_ref, parse_export
from gateway.sources import ARAKHIN_SHA256


class TextTests(unittest.TestCase):
    def test_all_byte_ranges_and_ids(self):
        raw = ASSET.read_bytes()
        self.assertEqual(sha256(raw).hexdigest(), ARAKHIN_SHA256)
        sections = parse_export(raw)
        self.assertEqual(len(sections), 64)
        self.assertEqual(sum(bool(p) for _, p in sections.values()), 15)
        identities = set()
        for line, passages in sections.values():
            for p in passages:
                self.assertLess(line, p.line)
                self.assertTrue(p.source_url.endswith(f"#L{p.line}"))
                original = raw[p.byte_start:p.byte_end]
                self.assertEqual(original, p.original_text.encode())
                self.assertEqual(original, raw.splitlines()[p.line - 1])
                self.assertEqual(sha256(original).hexdigest(), p.sha256)
                self.assertNotIn(p.id, identities)
                identities.add(p.id)
        self.assertEqual(len(identities), 54)

    def test_no_fabricated_empty_text(self):
        refs = parse_export(ASSET.read_bytes())
        self.assertEqual([len(refs[k][1]) for k in ('2a','2b','6a','11a','11b')], [0,0,1,3,4])
        first = refs['6a'][1][0]
        self.assertIn('<b>', first.original_text)
        self.assertNotIn('<b>', first.display_text)
        self.assertIn('\n', first.display_text)
        self.assertIn('סֶלַע', first.display_text)

    def test_invalid_input_file_fails_closed(self):
        raw = ASSET.read_bytes()
        for candidate in (raw.replace(b'Daf 2b', b'Daf 2a'), raw.replace(b'Daf 2b', b'Daf 2x'),
                          raw.replace(b'Senlake edition', b'Other edition')):
            with self.assertRaises(ValueError):
                parse_export(candidate)

    def test_crlf_offsets_and_terminal_without_newline(self):
        lf = ASSET.read_bytes()
        crlf = lf.replace(b'\n', b'\r\n')
        parsed = parse_export(crlf)
        for p in parsed['32b'][1]:
            self.assertEqual(crlf[p.byte_start:p.byte_end], p.original_text.encode())
        self.assertEqual(parsed['32b'][1][-1].byte_end, len(crlf))

    def test_only_explicit_reference(self):
        for value in ('Arachin 6a','Arakhin.6a','ARAKHIN 6A','ערכין דף ו ע״א','ערכין ו ע"א'):
            self.assertEqual(normalize_ref(value), '6a')
        for value in ('Arakhin 6','6a','Berakhot 6a','../6a','ערכין ו','Arakhin 6a or 6b'):
            self.assertIsNone(normalize_ref(value))


class CommentaryAPITests(unittest.IsolatedAsyncioTestCase):
    async def test_direct_lookup(self):
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
            for value, status, total in [('Arakhin 2a',200,0),('ערכין דף ו ע״א',200,1),('Arakhin 33a',404,0),
                                        ('Arakhin 1a',404,0),('Arakhin 6',422,0),('Berakhot 6a',422,0)]:
                with self.subTest(ref=value):
                    res = await client.get('/v1/ben-yehoyada/'+value)
                    self.assertEqual(res.status_code, status)
                    if status == 200:
                        data = res.json()
                        self.assertEqual(data['status'], 'present' if total else 'empty_in_edition')
                        self.assertEqual(len(data['passages']), total)
                        self.assertEqual(data['license'], 'Public Domain')
                        self.assertEqual(data['file_sha256'], ARAKHIN_SHA256)

    async def test_bekhorot_provenance_and_aliases(self):
        from gateway.ben_yehoyada import BEKHOROT
        raw = BEKHOROT.asset.read_bytes()
        parsed = parse_export(raw, BEKHOROT)
        self.assertEqual(sum(len(rows) for _, rows in parsed.values()), 31)
        self.assertEqual(sum(bool(rows) for _, rows in parsed.values()), 17)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
            for ref, canonical in (("Bekhorot 4a", "4a"), ("Bechoros.5b", "5b"), ('בכורות נח ע״א', "58a"),
                                   ("Bekhorot 2a", "2a")):
                response = await client.get("/v1/ben-yehoyada/" + ref)
                self.assertEqual(response.status_code, 200, ref)
                data = response.json()
                self.assertEqual(data["ref"], "Bekhorot " + canonical)
                self.assertEqual(data["file_sha256"], sha256(raw).hexdigest())
                self.assertEqual(data["status"], "empty_in_edition" if canonical == "2a" else "present")
                for passage in data["passages"]:
                    self.assertIn("Bekhorot", passage["source_url"])
                    self.assertTrue(passage["id"].startswith("ben-yehoyada.bekhorot."))
                    self.assertEqual(raw[passage["byte_start"]:passage["byte_end"]].decode(), passage["original_text"])
            self.assertEqual((await client.get("/v1/ben-yehoyada/Bekhorot 58b")).status_code, 404)
