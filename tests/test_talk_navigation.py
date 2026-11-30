import importlib.util
from pathlib import Path
import unittest

SPEC = importlib.util.spec_from_file_location(
    "talk_navigation", Path(__file__).resolve().parents[1] / "assets" / "talk_navigation.py",
)
navigation = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(navigation)


class TalkNavigationTest(unittest.TestCase):
    def test_existing_header_is_replaced_without_changing_content(self):
        body = '<main><h1>A talk</h1><a href="deck.html">Open deck</a></main>'
        page = '<html><head><style>nav {padding:1rem}a {border:1px solid}</style></head><body><header>Old links</header>' + body + '</body></html>'
        result = navigation.with_navigation(page)
        self.assertIn(body, result)
        self.assertNotIn("Old links", result)
        self.assertEqual(result.count('<header class="site-header">'), 1)
        self.assertIn('href="/"', result)
        self.assertIn('href="/talks/" aria-current="page"', result)
        self.assertIn('href="https://www.linkedin.com/in/johanwallquist/"', result)
        self.assertIn('href="/assets/site-header.css"', result)
        self.assertNotIn('href="/assets/site.css"', result)
        self.assertIn(":where(main, footer) nav", result)
        self.assertIn(":where(main, footer) a", result)
        self.assertEqual(navigation.with_navigation(result), result)

    def test_header_is_added_to_a_page_without_navigation(self):
        page = '<html><head><style>nav a:first-child{color:red}</style></head><body><main><a href="deck.html">Open</a></main></body></html>'
        result = navigation.with_navigation(page)
        self.assertLess(result.index('<header class="site-header">'), result.index("<main>"))
        self.assertIn(":where(main, footer) nav a:first-child", result)
        self.assertEqual(result.count("talk-navigation-styles"), 1)
        self.assertEqual(navigation.with_navigation(result), result)

    def test_actual_decks_are_not_wrapped_in_site_navigation(self):
        with self.assertRaisesRegex(ValueError, "landing page"):
            navigation.with_navigation('<main class="deck"><section>A slide</section></main>')


if __name__ == "__main__":
    unittest.main()
