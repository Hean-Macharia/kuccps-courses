import unittest
from urllib.parse import urlsplit

from educational_guides import GUIDES, SUPPORT_EMAIL


class EducationalGuidesTests(unittest.TestCase):
    def test_guides_have_distinct_routes_and_sources(self):
        self.assertEqual(len({g['route'] for g in GUIDES.values()}), len(GUIDES))
        for key, guide in GUIDES.items():
            with self.subTest(guide=key):
                self.assertTrue(guide['title'] and guide['summary'])
                self.assertGreaterEqual(len(guide['sections']), 3)
                self.assertTrue(guide['sources'])
                for _, url in guide['sources']:
                    self.assertEqual(urlsplit(url).scheme, 'https')
                    self.assertTrue(urlsplit(url).hostname)
                for _, path in guide['links']:
                    self.assertTrue(path.startswith('/') and not path.startswith('//'))

    def test_support_address(self):
        self.assertEqual(SUPPORT_EMAIL, 'info@studentsplacement.co.ke')


if __name__ == '__main__':
    unittest.main()
