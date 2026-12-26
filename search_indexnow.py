"""IndexNow configuration and public URL validation. No network side effects."""
import re
from urllib.parse import urlsplit

CANONICAL_HOST = 'www.studentsplacement.co.ke'
PUBLIC_PATHS = frozenset({
    '/', '/degree', '/diploma', '/certificate', '/artisan', '/kmtc', '/ttc',
    '/about', '/contact', '/user-guide', '/install-app', '/news', '/chat', '/guides',
    '/guides/how-to-check-kuccps-courses-2027', '/guides/kuccps-cluster-points-explained',
    '/guides/kcse-grades-university-admission', '/guides/diploma-courses-kenya',
    '/guides/certificate-courses-requirements', '/guides/kmtc-courses-admission',
    '/guides/artisan-courses-kenya', '/guides/ttc-teacher-training-courses',
    '/guides/kuccps-application-process', '/guides/scholarships-opportunities',
})


def valid_key(value):
    """IndexNow accepts an 8–128 character key; use hexadecimal keys here."""
    return bool(isinstance(value, str) and re.fullmatch(r'[a-fA-F0-9]{8,128}', value))


def public_url(value):
    """Reject private routes, other hosts, fragments and query parameters."""
    try:
        url = urlsplit(value)
        return (url.scheme == 'https' and url.netloc == CANONICAL_HOST
                and not url.query and not url.fragment
                and (url.path in PUBLIC_PATHS or bool(re.fullmatch(r'/news/[a-fA-F0-9]{24}', url.path))))
    except (TypeError, ValueError):
        return False
