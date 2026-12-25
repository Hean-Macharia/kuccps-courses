"""Keyless course references from the catalogue and Wikipedia."""
import hashlib
import json
import logging
import re
import threading
import time
from urllib.parse import urlparse

import requests
from flask import jsonify, request
from itsdangerous import BadSignature, URLSafeSerializer


def course_info_data(course, flow):
    """Copy only public programme fields into the course panel."""
    def text(value, limit=300):
        return str(value).strip()[:limit] if isinstance(value, (str, int, float)) else ''

    requirements = course.get('minimum_subject_requirements') or {}
    if not isinstance(requirements, dict):
        requirements = {}
    minimum = course.get('minimum_grade') or {}
    if not isinstance(minimum, dict):
        minimum = {}
    institution = text(course.get('institution_name'))
    institution_key = ' '.join(re.findall(r'[a-z0-9]+', institution.lower()))
    try:
        from institution_reference import INSTITUTIONS
        verified_institution = INSTITUTIONS.get(institution_key, {})
    except (ImportError, AttributeError):
        verified_institution = {}

    def verified_https(value):
        parsed = urlparse(value if isinstance(value, str) else '')
        return value if parsed.scheme == 'https' and parsed.hostname else ''

    return {
        'name': text(course.get('programme_name') or course.get('course_name')),
        'institution': institution,
        'institution_programmes_url': verified_https(verified_institution.get('programmes_url')),
        'institution_contact_url': verified_https(verified_institution.get('contact_url')),
        'code': text(course.get('programme_code') or course.get('course_code'), 80),
        'category': text(flow or course.get('collection'), 80),
        'duration': text(course.get('duration'), 100),
        'minimum_grade': text(minimum.get('mean_grade'), 20),
        'cut_off_points': text(course.get('cut_off_points'), 40),
        'subjects': {text(k, 80): text(v, 40) for k, v in list(requirements.items())[:25] if text(k, 80) and text(v, 40)},
        'description': text(course.get('description') or course.get('course_description'), 1800),
    }


def subject_terms(name):
    """Remove qualification prefixes before looking up the subject area."""
    name = name.lower().strip()
    name = re.sub(r'^(?:bachelor|bachelors|master|masters|diploma|certificate|artisan|degree)\s+(?:of|in)\s+', '', name)
    name = re.sub(r'^(?:science|arts|education|engineering)\s+(?:in|with)\s+', '', name)
    return tuple(re.findall(r'[a-z0-9]+', name))


def wikipedia_reference(name):
    terms = subject_terms(name)
    if not terms:
        return None
    response = requests.get(
        'https://en.wikipedia.org/w/api.php',
        params={
            'action': 'query', 'format': 'json', 'generator': 'search',
            'gsrsearch': ' '.join(terms), 'gsrnamespace': 0, 'gsrlimit': 3,
            'prop': 'extracts|info|pageprops', 'exintro': 1, 'explaintext': 1,
            'exchars': 1400, 'exlimit': 3, 'inprop': 'url', 'ppprop': 'disambiguation',
        },
        headers={'User-Agent': 'CoursesChecker/1.0 (https://www.studentsplacement.co.ke)'},
        timeout=(2, 5),
    )
    response.raise_for_status()
    pages = response.json().get('query', {}).get('pages', {})
    candidates = []
    for page in pages.values():
        if 'disambiguation' in page.get('pageprops', {}):
            continue
        title = page.get('title', '')
        title_terms = tuple(re.findall(r'[a-z0-9]+', title.lower()))
        # Require the whole subject name. A broader or unrelated result can
        # mislead students about the programme they selected.
        if title_terms != terms and title_terms != terms + ('field',):
            continue
        url = page.get('fullurl', '')
        parsed = urlparse(url)
        extract = page.get('extract', '').strip()
        if parsed.scheme == 'https' and parsed.hostname == 'en.wikipedia.org' and extract:
            candidates.append({'title': title, 'text': extract[:1400], 'url': url})
    return candidates[0] if candidates else None


def register_course_information(app, cache):
    signer = URLSafeSerializer(app.secret_key, salt='course-information-v1')
    slots = threading.BoundedSemaphore(4)
    app.jinja_env.globals.update(course_info_data=course_info_data, course_info_token=signer.dumps)

    @app.post('/api/course-information')
    def course_information_api():
        payload = request.get_json(silent=True)
        token = payload.get('token') if isinstance(payload, dict) else None
        if not isinstance(token, str) or len(token) > 16000:
            return jsonify(error='Invalid course information request.'), 400
        try:
            info = signer.loads(token)
        except BadSignature:
            return jsonify(error='Invalid course information request.'), 400
        if not isinstance(info, dict) or not isinstance(info.get('name'), str) or not info['name']:
            return jsonify(error='Course name is unavailable.'), 400

        subject = ' '.join(subject_terms(info['name']))
        key = 'course_reference_v1_' + hashlib.sha256(subject.encode()).hexdigest()
        info_for_ai = {name: info.get(name) for name in
                       ('name', 'institution', 'category', 'duration', 'description')
                       if isinstance(info.get(name), str) and info.get(name).strip()}
        ai_key = 'course_ai_overview_v1_' + hashlib.sha256(
            json.dumps(info_for_ai, sort_keys=True, ensure_ascii=True).encode()
        ).hexdigest()
        cached_overview = cache.get(ai_key)
        reference_cached = cache.get(key)
        cached_text = cached_overview.get('overview') if isinstance(cached_overview, dict) else None
        if cached_text and reference_cached is not None:
            return jsonify(reference=reference_cached.get('reference'),
                           overview=cached_text, cached=True)

        lock_key = ai_key + '_busy'
        if not cache.add(lock_key, True, timeout=12):
            return jsonify(error='This reference is being fetched. Please try again shortly.'), 503
        if not slots.acquire(blocking=False):
            cache.delete(lock_key)
            return jsonify(error='The reference service is busy. Please try again shortly.'), 503
        try:
            # Bound upstream traffic per worker even when a shared cache is absent.
            rate_key = 'course_reference_requests_' + str(int(time.time() // 60))
            cache.add(rate_key, 0, timeout=70)
            try:
                count = cache.cache.inc(rate_key)
            except (AttributeError, ValueError, NotImplementedError):
                count = None
            if count is not None and count > 30:
                return jsonify(error='Please try again in a minute.'), 429
            overview = cached_text
            if not overview:
                from course_ai import explain_course
                overview = explain_course(info['name'], info_for_ai)
                # Do not hold a provider miss for an hour: the next request can
                # recover as soon as an AI provider is available again.
                cache.set(ai_key, {'overview': overview}, timeout=7 * 86400 if overview else 60)
            reference = reference_cached.get('reference') if reference_cached else None
            # Keep a separately labelled exact-match reference when one exists.
            if reference_cached is None:
                try:
                    reference = wikipedia_reference(info['name'])
                except (requests.RequestException, ValueError, TypeError, AttributeError) as exc:
                    # A public reference outage must not hide the generated
                    # course overview or the verified catalogue details.
                    logging.info('Wikipedia course reference unavailable (%s)', type(exc).__name__)
                    reference = None
                cache.set(key, {'reference': reference}, timeout=30 * 86400 if reference else 3600)
            return jsonify(reference=reference, overview=overview, cached=False)
        except (requests.RequestException, ValueError, TypeError, AttributeError) as exc:
            logging.warning('Course reference unavailable (%s)', type(exc).__name__)
            return jsonify(error='The reference service is temporarily unavailable.'), 503
        finally:
            slots.release()
            cache.delete(lock_key)
