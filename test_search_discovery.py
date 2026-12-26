import contextlib
import io
import json
import os
import re
import unittest
from html.parser import HTMLParser
from unittest.mock import patch
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree

from search_guidance import GUIDE_SECTIONS, PATHWAY_HELP
from search_indexnow import CANONICAL_HOST, PUBLIC_PATHS, public_url, valid_key
from educational_guides import GUIDES


class PageSignals(HTMLParser):
    def __init__(self):
        super().__init__()
        self.descriptions = []
        self.canonicals = []
        self.robots = []
        self.headings = 0
        self.schemas = []
        self._schema = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta' and attrs.get('name', '').lower() == 'description':
            self.descriptions.append(attrs.get('content', ''))
        if tag == 'meta' and attrs.get('name', '').lower() == 'robots':
            self.robots.append(attrs.get('content', ''))
        if tag == 'link' and attrs.get('rel', '').lower() == 'canonical':
            self.canonicals.append(attrs.get('href'))
        if tag == 'h1':
            self.headings += 1
        if tag == 'script' and attrs.get('type') == 'application/ld+json':
            self._schema = []

    def handle_data(self, data):
        if self._schema is not None:
            self._schema.append(data)

    def handle_endtag(self, tag):
        if tag == 'script' and self._schema is not None:
            self.schemas.append(json.loads(''.join(self._schema)))
            self._schema = None


class SearchDiscoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        env = {'MONGODB_URI': '', 'REDIS_URL': '', 'CLOUDINARY_CLOUD_NAME': '',
               'GOOGLE_ANALYTICS_ID': '', 'INDEXNOW_KEY': 'abcdef1234567890'}
        cls.env = patch.dict(os.environ, env)
        cls.env.start()
        cls.addClassCleanup(cls.env.stop)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            with patch('pymongo.MongoClient', side_effect=RuntimeError('Database disabled for tests')):
                import app
            from flask.sessions import SecureCookieSessionInterface
            cls.sessions = patch.object(app.app, 'session_interface', SecureCookieSessionInterface())
            cls.sessions.start()
            cls.addClassCleanup(cls.sessions.stop)
            cls.client = app.app.test_client()

    def get(self, path):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return self.client.get(path)

    def test_public_pages_have_consistent_search_signals(self):
        for path in sorted(PUBLIC_PATHS):
            with self.subTest(path=path):
                response = self.get(path)
                self.assertEqual(response.status_code, 200)
                page = PageSignals()
                page.feed(response.get_data(as_text=True))
                self.assertEqual(len(page.descriptions), 1)
                self.assertGreaterEqual(len(page.descriptions[0]), 45)
                self.assertEqual(page.canonicals, ['https://' + CANONICAL_HOST + path])
                self.assertEqual(page.headings, 1)
                self.assertTrue(page.schemas)
                self.assertFalse(any('noindex' in r for r in page.robots))

    def test_all_public_pages_have_valid_unique_head_signals(self):
        from html import unescape
        titles, descriptions = {}, {}
        for path in sorted(PUBLIC_PATHS):
            with self.subTest(path=path):
                html = self.get(path).get_data(as_text=True)
                head, separator, _ = html.partition('</head>')
                self.assertTrue(separator)
                head_signals = PageSignals()
                head_signals.feed(head)
                self.assertEqual(len(head_signals.descriptions), 1)
                self.assertEqual(head_signals.canonicals, ['https://' + CANONICAL_HOST + path])
                description = head_signals.descriptions[0].strip()
                self.assertTrue(80 <= len(description) <= 160, description)
                title = re.findall(r'<title\b[^>]*>(.*?)</title\s*>', head, re.I | re.S)
                self.assertEqual(len(title), 1)
                title = unescape(title[0]).strip()
                self.assertTrue(title)
                self.assertNotIn(title, titles, f'Duplicate title with {titles.get(title)}')
                self.assertNotIn(description, descriptions, f'Duplicate description with {descriptions.get(description)}')
                titles[title], descriptions[description] = path, path
                self.assertRegex(html, r'(?is)<h1\b[^>]*>(?:(?!</?h[1-6]\b).)*</h1\s*>')

    def test_pathway_heading_and_description_markup(self):
        for path in ('degree', 'diploma', 'certificate', 'artisan', 'kmtc', 'ttc'):
            with self.subTest(path=path):
                html = self.get('/' + path).get_data(as_text=True)
                self.assertRegex(html, r'(?is)<h1\b[^>]*>(?:(?!</?h[1-6]\b).)*</h1\s*>')
                page = PageSignals()
                page.feed(html)
                self.assertEqual(len(page.descriptions), 1)
                self.assertTrue(80 <= len(page.descriptions[0]) <= 160)

    def test_legacy_guide_urls_redirect_to_current_pages(self):
        destinations = {
            '/guides/cluster-points': '/guides/cluster-points-explained',
            '/guides/kcse-requirements': '/guides/kcse-admission-requirements',
            '/guides/scholarships': '/guides/scholarships-opportunities',
        }
        for old_path, current_path in destinations.items():
            with self.subTest(path=old_path):
                response = self.client.get(old_path, follow_redirects=False)
                self.assertEqual(response.status_code, 301)
                self.assertEqual(response.headers.get('Location'), current_path)

    def test_published_news_has_clean_search_metadata(self):
        import app
        from unittest.mock import Mock
        article_id = '0123456789abcdef01234567'
        row = {'_id': article_id, 'title': 'Choosing a diploma programme',
               'excerpt': '<p>Diploma course selection</p>', 'is_published': True}
        collection = Mock()
        collection.find_one.return_value = row
        with patch.object(app, 'database_connected', True), patch.object(app, 'news_collection', collection):
            response = self.get('/news/' + article_id)
        self.assertEqual(response.status_code, 200)
        page = PageSignals()
        page.feed(response.get_data(as_text=True))
        self.assertEqual(len(page.descriptions), 1)
        self.assertTrue(80 <= len(page.descriptions[0]) <= 160)
        self.assertNotIn('<p>', page.descriptions[0])
        self.assertEqual(page.canonicals, ['https://' + CANONICAL_HOST + '/news/' + article_id])
        self.assertEqual(page.headings, 1)
        long = app.news_search_description({'excerpt': 'Course guidance ' * 40})
        self.assertLessEqual(len(long), 160)

    def test_guidance_covers_every_pathway_and_guide(self):
        self.assertEqual(set(PATHWAY_HELP), {'degree', 'diploma', 'certificate', 'artisan', 'kmtc', 'ttc'})
        self.assertEqual(set(GUIDE_SECTIONS), set(GUIDES))
        for path, help_data in PATHWAY_HELP.items():
            self.assertGreaterEqual(len(help_data['questions']), 3)
            self.assertIn(help_data['guide'][1], PUBLIC_PATHS)
            self.assertIn(help_data['title'], self.get('/' + path).get_data(as_text=True))

    def test_crawler_policy_and_sitemap(self):
        robots = self.get('/robots.txt')
        self.assertEqual(robots.status_code, 200)
        policy = RobotFileParser()
        policy.parse(robots.get_data(as_text=True).splitlines())
        for agent in ('Googlebot', 'Bingbot', 'OAI-SearchBot'):
            self.assertTrue(policy.can_fetch(agent, 'https://' + CANONICAL_HOST + '/degree'))
            self.assertFalse(policy.can_fetch(agent, 'https://' + CANONICAL_HOST + '/admin'))
            self.assertFalse(policy.can_fetch(agent, 'https://' + CANONICAL_HOST + '/api/chat'))
        root = ElementTree.fromstring(self.get('/sitemap.xml').data)
        urls = [node.text for node in root.iter() if node.tag.endswith('}loc')]
        guides = ElementTree.fromstring(self.get('/sitemap-guides.xml').data)
        urls.extend(node.text for node in guides.iter() if node.tag.endswith('}loc'))
        self.assertIn('https://' + CANONICAL_HOST + '/degree', urls)
        self.assertTrue(all(public_url(url) for url in urls))
        self.assertEqual(set(urls), {'https://' + CANONICAL_HOST + path for path in PUBLIC_PATHS})

    def test_indexnow_key_and_url_safety(self):
        self.assertTrue(valid_key('abcdef1234567890'))
        self.assertFalse(valid_key('../secret'))
        self.assertEqual(self.get('/abcdef1234567890.txt').get_data(as_text=True), 'abcdef1234567890')
        self.assertEqual(self.get('/deadbeef.txt').status_code, 404)
        for url in ('https://' + CANONICAL_HOST + '/results',
                    'https://' + CANONICAL_HOST + '/degree?index=123',
                    'https://example.org/degree'):
            self.assertFalse(public_url(url))

    def test_private_page_noindex(self):
        response = self.get('/basket')
        self.assertIn('noindex', response.headers.get('X-Robots-Tag', ''))


if __name__ == '__main__':
    unittest.main()
