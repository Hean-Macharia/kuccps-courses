/* Privacy-safe GA4 funnel events. Never read or send assessment field values. */
(() => {
  'use strict';

  const track = window.ccTrackAnalytics;
  if (typeof track !== 'function') return;

  const pathwayByFormId = Object.freeze({
    degreeForm: 'degree',
    dipForm: 'diploma',
    certForm: 'certificate',
    artForm: 'artisan',
    kmtcForm: 'kmtc',
    ttcForm: 'ttc'
  });
  const pathwayByPath = Object.freeze({
    '/degree': 'degree',
    '/diploma': 'diploma',
    '/certificate': 'certificate',
    '/artisan': 'artisan',
    '/kmtc': 'kmtc',
    '/ttc': 'ttc'
  });
  const startedForms = new WeakSet();
  const selector = '#degreeForm, #dipForm, #certForm, #artForm, #kmtcForm, #ttcForm';

  function assessmentForm(target) {
    return target instanceof Element ? target.closest(selector) : null;
  }

  function pathwayForForm(form) {
    return pathwayByFormId[form?.id] || '';
  }

  document.addEventListener('focusin', (event) => {
    const form = assessmentForm(event.target);
    if (!form || startedForms.has(form)) return;
    startedForms.add(form);
    track('assessment_started', pathwayForForm(form));
  });

  document.addEventListener('submit', (event) => {
    const form = assessmentForm(event.target);
    if (!form) return;
    track('assessment_submitted', pathwayForForm(form));
  }, true);

  document.addEventListener('click', (event) => {
    const target = event.target instanceof Element ? event.target : null;
    if (!target) return;

    if (target.closest('[data-course-info-token]')) {
      track('course_information_opened');
      return;
    }

    const link = target.closest('a[href]');
    if (!link) return;
    try {
      const destination = new URL(link.href, window.location.href);
      if (destination.origin !== window.location.origin) return;
      const pathname = destination.pathname.replace(/\/$/, '') || '/';
      const pathway = pathwayByPath[pathname];
      if (pathway) track('pathway_selected', pathway);
    } catch (_) {
      // Ignore malformed or non-web destinations.
    }
  });
})();
