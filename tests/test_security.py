from html.parser import HTMLParser
from pathlib import Path
import unittest


EXPECTED_SCRIPTS = {
    "https://code.jquery.com/jquery-3.7.1.min.js": (
        "sha384-1H217gwSVyLSIfaLxHbE7dRb3v4mYCKbpQvzx0cegeju1MVsGrX5xXxAvs/HgeFs"
    ),
    "https://cdn.jsdelivr.net/npm/react@18.3.1/umd/react.production.min.js": (
        "sha384-DGyLxAyjq0f9SPpVevD6IgztCFlnMF6oW/XQGmfe+IsZ8TqEiDrcHkMLKI6fiB/Z"
    ),
    "https://cdn.jsdelivr.net/npm/react-dom@18.3.1/umd/react-dom.production.min.js": (
        "sha384-gTGxhz21lVGYNMcdJOyq01Edg0jhn/c22nsx0kyqP0TxaV5WVdsSH1fSDUf5YJj1"
    ),
    "https://cdn.jsdelivr.net/npm/redux@4.2.1/dist/redux.min.js": (
        "sha384-rG4GKxh/ojcHqPD0zvAWGoTbdtGOR9jTH1oeTQ5pnRNDgts3oclAi9EI63TxXfMb"
    ),
    "https://cdn.jsdelivr.net/npm/react-redux@8.1.3/dist/react-redux.min.js": (
        "sha384-SolceUhVnIawRDbgCOJYlDOxNY288CfgrFwenvmpC4S9ucmE/Sd+rBLIKeoI/3u1"
    ),
}

EXPECTED_STYLESHEET = {
    "href": "https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css",
    "rel": "stylesheet",
    "integrity": (
        "sha384-T3c6CoIi6uLrA9TneNEoa7RxnatzjcDSCmG1MXxSR1GAsXEV/Dwwykc2MPK8M2HN"
    ),
    "crossorigin": "anonymous",
}


class AssetParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.scripts = []
        self.stylesheets = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "script" and attributes.get("src", "").startswith("https://"):
            self.scripts.append(attributes)
        if tag == "link" and "stylesheet" in attributes.get("rel", "").split():
            self.stylesheets.append(attributes)


class StaticSecurityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = AssetParser()
        cls.parser.feed((Path(__file__).parents[1] / "index.html").read_text())

    def test_external_scripts_are_exactly_pinned_and_integrity_checked(self):
        self.assertEqual(
            {script["src"]: script.get("integrity") for script in self.parser.scripts},
            EXPECTED_SCRIPTS,
        )
        self.assertTrue(all(
            script.get("crossorigin") == "anonymous"
            for script in self.parser.scripts
        ))

    def test_bootstrap_stylesheet_is_pinned_and_integrity_checked(self):
        bootstrap = [
            sheet for sheet in self.parser.stylesheets
            if sheet.get("href", "").startswith("https://")
        ]
        self.assertEqual(bootstrap, [EXPECTED_STYLESHEET])


if __name__ == "__main__":
    unittest.main()
