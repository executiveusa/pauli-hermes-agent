import unittest
from html.parser import HTMLParser
from pathlib import Path
from maxx_ab import evaluate

ROOT = Path(__file__).resolve().parents[1]

class ABTests(unittest.TestCase):
    def fixture(self, **changes):
        return dict({"experiment_id": "synthetic", "metric": "qualified_inquiries",
                     "window_hours": 168, "same_audience": True, "same_window": True,
                     "one_variable": True, "a": {"exposures": 200, "events": 10},
                     "b": {"exposures": 200, "events": 20}}, **changes)

    def test_directional_only(self):
        result = evaluate(self.fixture())
        self.assertEqual(result["decision"], "KEEP_B")
        self.assertFalse(result["publish_authorized"])
        self.assertIn("not statistical significance", result["reason"])

    def test_no_premature_winner(self):
        for changes in ({"window_hours": 24}, {"window_hours": 72},
                        {"a": {"exposures": 10, "events": 5}},
                        {"a": {"exposures": 200, "events": 19}}):
            with self.subTest(changes=changes):
                self.assertEqual(evaluate(self.fixture(**changes))["decision"], "INCONCLUSIVE")

    def test_retest_and_invalid(self):
        self.assertEqual(evaluate(self.fixture(one_variable=False))["decision"], "RETEST")
        for arm in ({"exposures": 10, "events": 11}, {"exposures": True, "events": 1}):
            with self.assertRaises(ValueError):
                evaluate(self.fixture(a=arm))

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.labels = []
        self.fields = []
        self.buttons = []
        self.headings = 0
        self.robots = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a":
            self.links.append(attrs.get("href", ""))
        if tag == "label":
            self.labels.append(attrs.get("for"))
        if tag in ("input", "select", "textarea"):
            self.fields.append(attrs)
        if tag == "button":
            self.buttons.append(attrs)
        if tag == "h1":
            self.headings += 1
        if tag == "meta" and attrs.get("name") == "robots":
            self.robots = attrs.get("content") == "noindex,nofollow"

class LandingTests(unittest.TestCase):
    def test_static_preview_contract(self):
        html = (ROOT / "landing" / "index.html").read_text(encoding="utf-8")
        page = PageParser()
        page.feed(html)
        self.assertEqual(page.headings, 1)
        self.assertEqual(len(page.ids), len(set(page.ids)))
        self.assertTrue(page.robots)
        self.assertTrue(all(href.startswith("#") and href[1:] in page.ids for href in page.links))
        self.assertEqual(set(page.labels), {field["id"] for field in page.fields})
        self.assertTrue(all("name" not in field for field in page.fields))
        self.assertTrue(all("disabled" in button for button in page.buttons))
        self.assertIn("Nothing was sent.", html)
        self.assertIn("Proposed launch price", html)
        self.assertNotIn("fetch(", html)
        self.assertNotIn("localStorage", html)
        self.assertNotIn("sendBeacon", html)
        self.assertIn("prefers-reduced-motion", html)

if __name__ == "__main__":
    unittest.main()
