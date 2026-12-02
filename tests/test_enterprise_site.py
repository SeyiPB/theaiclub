import html.parser
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGES = ["index.html", "programs.html", "employers.html", "partners.html", "about.html", "contact.html"]

class Parser(html.parser.HTMLParser):
    def error(self, message):
        raise AssertionError(message)

class SiteTests(unittest.TestCase):
    def read(self, name):
        return (ROOT / name).read_text(encoding="utf-8")

    def test_all_enterprise_pages_exist_and_parse(self):
        for page in PAGES:
            path = ROOT / page
            self.assertTrue(path.exists(), page)
            Parser().feed(path.read_text(encoding="utf-8"))

    def test_homepage_positioning(self):
        home = self.read("index.html")
        self.assertIn("Workforce development for the AI era", home)
        self.assertIn("Turn AI change into", home)
        self.assertIn("role-based learning", home.lower())
        self.assertIn("outcome measurement", home.lower())

    def test_experience_names_are_present_without_trusted_by_claim(self):
        pages = self.read("index.html") + self.read("partners.html") + self.read("about.html")
        for name in ["Verizon", "Civic Hall", "NY Tech Alliance", "FedCap", "Build In Tulsa"]:
            self.assertIn(name, pages)
        self.assertNotIn("Trusted by", pages)

    def test_navigation_is_consistent(self):
        for page in PAGES:
            text = self.read(page)
            for href in ["/programs.html", "/employers.html", "/partners.html", "/about.html", "/course.html", "/contact.html"]:
                self.assertIn(f'href="{href}"', text, f"{page}: {href}")

    def test_programs_and_audiences(self):
        self.assertIn("AI Workforce Essentials", self.read("programs.html"))
        self.assertIn("AI for Business Operations", self.read("programs.html"))
        self.assertIn("For employers and teams", self.read("employers.html"))
        self.assertIn("For workforce and community partners", self.read("partners.html"))

    def test_assets_and_shared_files(self):
        for path in ["styles.css", "site.js", "assets/aiclub-logo.png", "assets/favicon.png", "course.html", "signup.html"]:
            self.assertTrue((ROOT / path).exists(), path)

    def test_contact_paths_are_real_email_links(self):
        contact = self.read("contact.html")
        self.assertGreaterEqual(contact.count("mailto:hello@theaiclub.cc"), 5)
        self.assertNotIn("calendly.com", contact.lower())

    def test_accessibility_basics(self):
        for page in PAGES:
            text = self.read(page)
            self.assertIn('class="skip-link"', text)
            self.assertIn('aria-label="Open navigation"', text)
            self.assertIn('alt="The AI Club"', text)

    def test_metadata(self):
        home = self.read("index.html")
        self.assertIn('<link rel="canonical" href="https://www.theaiclub.cc/">', home)
        self.assertIn('application/ld+json', home)
        self.assertIn('og:title', home)

if __name__ == "__main__":
    unittest.main()
