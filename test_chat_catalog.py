import unittest
from unittest.mock import MagicMock, patch

import chat_catalog as chat


class CatalogueChatTests(unittest.TestCase):
    def test_read_only_lookup_uses_public_fields(self):
        collection = MagicMock()
        cursor = collection.find.return_value.max_time_ms.return_value.limit.return_value
        cursor.__iter__.return_value = iter([{'programme_name': 'Bachelor of Medicine',
            'institution_name': 'Example University', 'minimum_subject_requirements': {'Biology': 'B+'}}])
        rows, complete = chat.lookup('Tell me about Bachelor of Medicine', [('degree', {'cluster_1': collection}, ['cluster_1'])])
        self.assertTrue(complete)
        self.assertEqual(rows[0][1]['institution_name'], 'Example University')
        query, projection = collection.find.call_args.args
        self.assertIn('$and', query)
        self.assertEqual(projection['_id'], 0)
        self.assertNotIn('email', projection)

    @patch.dict('institution_reference.INSTITUTIONS', {}, clear=True)
    def test_institution_search_excludes_similar_names(self):
        import re
        class Collection:
            def find(self, query, projection):
                names = query['institution_name']['$in']
                rows = [{'programme_name': 'Bachelor of Medicine', 'institution_name': 'UNIVERSITY OF NAIROBI', 'town': 'Nairobi'},
                        {'programme_name': 'Electrical Engineering', 'institution_name': 'NAIROBI TECHNICAL TRAINING INSTITUTE'}]
                class Cursor(list):
                    def max_time_ms(self, _): return self
                    def limit(self, _): return self
                return Cursor(row for row in rows if row['institution_name'] in names)
        answer = chat.answer('Tell me about University of Nairobi', [('degree', {'cluster_1': Collection()}, ['cluster_1'])])
        self.assertIn('UNIVERSITY OF NAIROBI', answer)
        self.assertNotIn('TECHNICAL TRAINING', answer)

    @patch('chat_catalog.lookup')
    @patch.dict('institution_reference.INSTITUTIONS', {}, clear=True)
    def test_wrong_institution_is_never_presented(self, lookup):
        lookup.return_value = ([('diploma', {'programme_name': 'Engineering',
            'institution_name': 'Nairobi Technical Training Institute'})], True)
        answer = chat.answer('Tell me about University of Nairobi')
        self.assertNotIn('Technical Training', answer)
        self.assertIn('could not find an exact match', answer)

    @patch('chat_catalog.lookup')
    @patch.dict('institution_reference.INSTITUTIONS', {}, clear=True)
    def test_location_followup_uses_previous_named_institution(self, lookup):
        lookup.return_value = ([('degree', {'programme_name': 'Bachelor of Medicine',
            'institution_name': 'University of Nairobi', 'town': 'Nairobi'})], True)
        answer = chat.answer('Where is it located?', history=['Tell me about University of Nairobi'])
        self.assertIn('Listed location: Nairobi', answer)
        self.assertEqual(lookup.call_args.kwargs['institution'], 'University of Nairobi')

    @patch('chat_catalog.lookup')
    def test_course_followup_uses_previous_question(self, lookup):
        lookup.return_value = ([('degree', {'programme_name': 'Bachelor of Medicine',
            'institution_name': 'Example University', 'minimum_subject_requirements': {'Biology': 'B+'}})], True)
        answer = chat.answer('What are its requirements?', history=['Tell me about Bachelor of Medicine'])
        self.assertIn('Biology: B+', answer)
        self.assertIn('Bachelor of Medicine', lookup.call_args.args[0])

    @patch('chat_catalog.lookup')
    @patch.dict('institution_reference.INSTITUTIONS', {}, clear=True)
    def test_course_at_named_institution_is_scoped(self, lookup):
        lookup.return_value = ([
            ('degree', {'programme_name': 'Bachelor of Engineering', 'institution_name': 'University of Nairobi',
                        'minimum_grade': {'mean_grade': 'C+'}}),
            ('degree', {'programme_name': 'Bachelor of Engineering', 'institution_name': 'Other University'}),
            ('degree', {'programme_name': 'Bachelor of Medicine', 'institution_name': 'University of Nairobi'})
        ], True)
        answer = chat.answer('Tell me about engineering at University of Nairobi')
        self.assertIn('University of Nairobi', answer)
        self.assertIn('Minimum mean grade: C+', answer)
        self.assertNotIn('Other University', answer)
        self.assertNotIn('Bachelor of Medicine', answer)

    def test_verified_universities_work_without_database(self):
        for name, location, url in (
            ('University of Nairobi', 'Nairobi, Kenya', 'https://www.uonbi.ac.ke/'),
            ('Laikipia University', 'Laikipia County', 'https://www.laikipia.ac.ke/'),
        ):
            with self.subTest(name=name):
                answer = chat.answer('Tell me about ' + name)
                self.assertIn(location, answer)
                self.assertIn(url, answer)
                self.assertIn('Programmes', answer.title())
                followup = chat.answer('Where is it located?', history=['Tell me about ' + name])
                self.assertIn(location, followup)
                self.assertNotIn('Examples of programmes', followup)

    def test_verified_course_does_not_claim_unlisted_programme(self):
        answer = chat._verified_institution_answer('University of Nairobi', 'engineering', {'engineering'})
        self.assertIn('Civil Engineering', answer)
        self.assertIsNone(chat._verified_institution_answer('University of Nairobi', 'astronomy', {'astronomy'}))

    def test_price_and_categories(self):
        self.assertIn('KSh 200', chat.answer('How much does Courses Checker cost?'))
        self.assertIn('KSh 100', chat.answer('What is the price for another category?'))
        self.assertIn('/ttc', chat.answer('Which course categories are available?'))

    def test_greetings_are_handled_without_catalogue_or_provider(self):
        for question in ('Hello', 'How are you?', 'How you doing', 'Good morning!'):
            with self.subTest(question=question):
                self.assertIn('Hello!', chat.answer(question))

    def test_cluster_does_not_explain_calculation(self):
        answer = chat.answer('How do I calculate cluster points?')
        self.assertIn('/degree', answer)
        self.assertNotIn('formula', answer.lower())

    @patch('chat_catalog.lookup')
    def test_course_uses_catalogue_facts(self, lookup):
        lookup.return_value = ([('degree', {'programme_name': 'Bachelor of Medicine',
            'institution_name': 'Example University',
            'minimum_subject_requirements': {'Biology': 'B+'}})], True)
        answer = chat.answer('Tell me about Bachelor of Medicine')
        self.assertIn('Example University', answer)
        self.assertIn('Biology: B+', answer)
        self.assertIn('/degree', answer)

    @patch('chat_catalog._public_school_location', return_value=('Nairobi', 'https://www.wikidata.org/wiki/Q1'))
    @patch('chat_catalog.lookup')
    @patch.dict('institution_reference.INSTITUTIONS', {}, clear=True)
    def test_school_location_uses_public_source(self, lookup, location):
        lookup.return_value = ([('degree', {'programme_name': 'Bachelor of Medicine',
            'institution_name': 'University of Nairobi'})], True)
        answer = chat.answer('Where is University of Nairobi located?')
        self.assertIn('Public location: Nairobi', answer)
        self.assertIn('Wikidata', answer)
        location.assert_called_once_with('University of Nairobi')

    @patch('chat_catalog.lookup')
    def test_school_search_for_a_course(self, lookup):
        lookup.return_value = ([('degree', {'programme_name': 'Bachelor of Medicine',
            'institution_name': 'Example University'})], True)
        self.assertIn('Example University', chat.answer('Which schools offer medicine?'))

    @patch('chat_catalog.lookup', return_value=([], False))
    def test_unavailable_catalogue_does_not_invent(self, lookup):
        self.assertIn('unavailable or incomplete', chat.answer('Tell me about Bachelor of Medicine'))

    def test_unrelated_question_stays_in_scope(self):
        self.assertIn('Courses Checker', chat.answer('Who won the football match?'))

    def test_provider_cannot_return_cluster_or_external_links(self):
        answer = chat.answer('Explain Courses Checker in simple terms', generate=lambda *_: 'Visit https://example.com for cluster points')
        self.assertNotIn('example.com', answer)
        self.assertNotIn('cluster', answer)

    def test_tuition_is_not_checker_fee(self):
        self.assertIn('does not verify institution tuition', chat.answer('What are university tuition fees?'))

    def test_resource_navigation(self):
        self.assertIn('info@studentsplacement.co.ke', chat.answer('How do I contact support?'))
        self.assertIn('/guides/scholarships-opportunities', chat.answer('Tell me about scholarships'))
        self.assertIn('/guides/kcse-admission-requirements', chat.answer('KCSE requirements'))
        self.assertIn('/news', chat.answer('Show me news and updates'))


if __name__ == '__main__':
    unittest.main()
