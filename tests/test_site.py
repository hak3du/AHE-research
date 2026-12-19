from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML_FILE = ROOT / "index.html"


class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.fragments = []
        self.external_blank_links = []
        self.media_sources = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        href = attrs.get("href", "")
        if href.startswith("#") and len(href) > 1:
            self.fragments.append(href[1:])
        if attrs.get("target") == "_blank":
            self.external_blank_links.append((href, attrs.get("rel", "")))
        if tag in {"img", "source", "audio", "video"} and attrs.get("src"):
            self.media_sources.append(attrs["src"])


class SiteContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = HTML_FILE.read_text(encoding="utf-8")
        cls.parser = SiteParser()
        cls.parser.feed(cls.html)

    def test_required_sections_exist(self):
        required = {"top", "work", "method", "archive"}
        self.assertTrue(required.issubset(set(self.parser.ids)))

    def test_ids_are_unique(self):
        duplicates = sorted({item for item in self.parser.ids if self.parser.ids.count(item) > 1})
        self.assertEqual([], duplicates, f"Duplicate HTML IDs: {duplicates}")

    def test_internal_navigation_targets_exist(self):
        missing = sorted(set(self.parser.fragments) - set(self.parser.ids))
        self.assertEqual([], missing, f"Broken in-page links: {missing}")

    def test_external_new_tabs_have_safe_rel(self):
        unsafe = [
            href for href, rel in self.parser.external_blank_links
            if not ({"noopener", "noreferrer"} & set(rel.split()))
        ]
        self.assertEqual([], unsafe, f"External links missing noopener/noreferrer: {unsafe}")

    def test_infinite_stack_layout_and_project_panels_exist(self):
        for marker in ("stack-list", "stack-card", "position:sticky", "ticker-track"):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.html)

    def test_hero_is_visual_only_and_uses_infinite_gallery(self):
        hero = self.html.split('<section class="hero">', 1)[1].split("</section>", 1)[0]
        self.assertIn('class="hero-gallery"', hero)
        self.assertIn("gallery-column up", hero)
        self.assertIn("gallery-column down", hero)
        self.assertNotIn("<h1", hero)
        self.assertNotIn("<p", hero)
        self.assertNotIn("hero-copy", hero)
        self.assertIn("@keyframes gallery-up", self.html)
        self.assertIn("@keyframes gallery-down", self.html)

    def test_real_repository_media_is_used(self):
        for asset in ("11.png", "12.png", "Analysis.mp3", "Sir.mp3", "premium-ui-results.png", "v3-tech-tab.png"):
            with self.subTest(asset=asset):
                self.assertIn(asset, self.parser.media_sources)

    def test_project_repositories_are_linked(self):
        for marker in (
            "RAG_security_workbench",
            "Web-exposure-scanner",
            "quantum-security-investigations",
            "zero-trust-policy-as-code",
            "AHE_SDK",
        ):
            with self.subTest(repository=marker):
                self.assertIn(f"github.com/hak3du/{marker}", self.html)

    def test_readme_matches_current_hero_and_media_sources(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for marker in ("wordless composition", "three vertical image columns", "Web-exposure-scanner", "quantum-security-investigations"):
            with self.subTest(marker=marker):
                self.assertIn(marker, readme)

    def test_ahe_scope_is_not_overstated(self):
        self.assertIn("experimental research", self.html.lower())
        self.assertIn("not a validated cryptographic product", self.html.lower())

    def test_responsive_and_reduced_motion_support(self):
        self.assertIn("@media(max-width:600px)", self.html)
        self.assertIn("prefers-reduced-motion:reduce", self.html)


if __name__ == "__main__":
    unittest.main()
