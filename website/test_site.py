"""Exercise the transition from an existing project to a public deposit."""
from html.parser import HTMLParser
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET

import build


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.targets = [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for attr in ("href", "src"):
            if attr in attrs:
                self.targets.append(attrs[attr])


class Website(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.folder = self.root / "papers/QIN/QIN-123"
        for sub in ["paper", "alphaxiv", "review", "hal"]:
            (self.folder / sub).mkdir(parents=True)
        self.paper = dict(id="GTT-QIN-123", path="papers/QIN/QIN-123", title="Futures & memory",
                          series="QIN", publication_status="in progress", planned_authorship="AI")
        self.registry = dict(series=dict(QIN={"name": "Quantum information"}),
                             papers={self.paper["id"]: self.paper})
        (self.folder / "paper/main.pdf").write_bytes(b"working paper")
        (self.folder / "alphaxiv/metadata.json").write_text(json.dumps({
            "authors": ["Grand Tensor AI", "Example Author"], "abstract": "<strong>Content</strong>"
        }), encoding="utf8")

    def render(self, dest="out"):
        (self.root / "registry.json").write_text(json.dumps(self.registry), encoding="utf8")
        out = self.root / dest
        build.build(self.root, out)
        return out, (out / "index.html").read_text(encoding="utf8"), ET.parse(out / "feed.xml")

    def test_new_publication_and_revision(self):
        out, page, feed = self.render("draft")
        self.assertFalse((out / "papers").exists())
        self.assertNotIn("<article", page)
        self.assertNotIn("Example Author", page)
        self.assertEqual(feed.findall(".//item"), [])
        self.paper.update(publication_status="preprint", public_url="https://example.org/abc")
        (self.folder / "provenance.json").write_text('{"release":{"date":"2027-01-01"}}', encoding="utf8")
        (self.folder / "review/report.pdf").write_bytes(b"referees")
        out, page, feed = self.render("v1")
        self.assertEqual(page.count("<article"), 1)
        self.assertIn("Grand Tensor AI, Example Author", page)
        self.assertIn("1 Jan 2027", page)
        self.assertIn("Futures &amp; memory", page)
        self.assertIn("&lt;strong&gt;Content&lt;/strong&gt;", page)
        self.assertEqual((out / "papers/GTT-QIN-123/review.pdf").read_bytes(), b"referees")
        self.assertEqual(feed.findtext(".//item/title"), "Futures & memory")
        self.assertEqual(feed.findtext(".//item/link"), self.paper["public_url"])
        self.paper.update(publication_status="published", title="Updated paper")
        (self.folder / "paper/main.pdf").write_bytes(b"revised paper")
        out, page, updated = self.render("v2")
        self.assertEqual(page.count("<article"), 1)
        self.assertEqual(feed.findtext(".//item/guid"), updated.findtext(".//item/guid"))
        self.assertEqual(updated.findtext(".//item/title"), "Updated paper")
        self.assertEqual((out / "papers/GTT-QIN-123/paper.pdf").read_bytes(), b"revised paper")

    def test_zenodo_and_alphaxiv_share_one_publication(self):
        doi = "https://doi.org/10.5281/zenodo.123"
        self.paper.update(publication_status="preprint", public_url=doi, alphaxiv="2701.example")
        _, page, feed = self.render()
        link = 'href="https://www.alphaxiv.org/abs/2701.example"'
        self.assertIn(f'href="{doi}">{build.icon("external")}Zenodo</a>', page)
        self.assertEqual(page.count(link), 1)
        self.assertEqual([item.text for item in feed.findall(".//item/link")], [doi])
        del self.paper["public_url"]
        _, page, _ = self.render("alphaxiv-only")
        self.assertEqual(page.count('>alphaXiv</a>'), 1)

    def test_human_deposit_wins_over_working_copy(self):
        self.paper.update(publication_status="preprint", hal="hal-example", authors=["Example Author"])
        (self.folder / "hal/hal-example.pdf").write_bytes(b"published")
        out, page, _ = self.render()
        self.assertIn('data-author="human"', page)
        self.assertIn("https://hal.science/hal-example", page)
        self.assertEqual((out / "papers/GTT-QIN-123/paper.pdf").read_bytes(), b"published")

    def test_missing_hal_pdf_never_serves_working_revision(self):
        self.paper.update(publication_status="preprint", hal="hal-example")
        out, _, _ = self.render()
        self.assertFalse((out / "papers/GTT-QIN-123/paper.pdf").exists())

    def test_version_and_deposit_digest(self):
        self.paper.update(publication_status="preprint", version="2701.memoryv12",
                          pdf_sha256=hashlib.sha256(b"working paper").hexdigest())
        _, page, _ = self.render()
        self.assertIn('<small class="version">v12</small>', page)
        (self.folder / "paper/main.pdf").write_bytes(b"unpublished revision")
        with self.assertRaisesRegex(ValueError, "differs from the confirmed deposit"):
            self.render("changed")

    def test_reject_unsafe_metadata(self):
        self.paper.update(publication_status="published")
        for key, value in (("public_url", "javascript:alert(1)"), ("path", "papers/../../other"),
                           ("pdf", "../draft.pdf")):
            with self.subTest(key=key):
                original = self.paper.copy()
                self.paper[key] = value
                with self.assertRaises(ValueError):
                    self.render()
                self.paper.clear()
                self.paper.update(original)

    def test_registry_and_all_local_links(self):
        out = self.root / "live"
        build.build(build.ROOT, out)
        registry, papers = build.catalog(build.ROOT)
        parser = Links()
        page = (out / "index.html").read_text(encoding="utf8")
        parser.feed(page)
        self.assertEqual(len(parser.ids), len(set(parser.ids)))
        self.assertEqual(page.count("<article"), len(papers))
        self.assertEqual(page.count("<li>"), len(registry["papers"]))
        self.assertEqual(len(ET.parse(out / "feed.xml").findall(".//item")), len(papers))
        for link in parser.targets:
            if link.startswith("#"):
                self.assertIn(link[1:], parser.ids)
            elif not link.startswith(("https://", "mailto:")):
                self.assertTrue(build.inside(out, link).is_file(), link)
        self.assertFalse(any(out.rglob("provenance.json")))
        self.assertFalse(any(out.rglob("research-archive")))


if __name__ == "__main__":
    unittest.main()
