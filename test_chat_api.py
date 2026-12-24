"""Exercise the actual chat route without contacting MongoDB or AI providers."""
import contextlib
import io
import unittest
from unittest.mock import patch

with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    with patch('pymongo.MongoClient', side_effect=RuntimeError('Database disabled for tests')):
        import app as application


class ChatApiTests(unittest.TestCase):
    def setUp(self):
        self.client = application.app.test_client()

    def test_basic_questions_return_success(self):
        for question, expected in [('How are you?', 'Hello!'),
                                   ('What is Courses Checker?', 'eligibility guidance'),
                                   ('How much does checking cost?', 'KSh 200')]:
            with self.subTest(question=question):
                response = self.client.post('/api/chat', json={'message': question},
                                            base_url='https://www.studentsplacement.co.ke')
                self.assertEqual(response.status_code, 200)
                self.assertTrue(response.json['success'])
                self.assertIn(expected, response.json['response'])

    def test_invalid_requests_are_rejected(self):
        for payload, status in [(['hello'], 400), ({'message': 42}, 400),
                                ({'message': ''}, 400), ({'message': 'x' * 2001}, 413)]:
            with self.subTest(status=status):
                response = self.client.post('/api/chat', json=payload,
                                            base_url='https://www.studentsplacement.co.ke')
                self.assertEqual(response.status_code, status)
                self.assertFalse(response.json['success'])


if __name__ == '__main__':
    unittest.main()
