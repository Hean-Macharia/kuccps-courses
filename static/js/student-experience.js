(function () {
  'use strict';

  // Keep grade drafts in this browser tab. Older versions used localStorage;
  // migrate existing drafts so students can still recover their entries.
  window.ccAssessmentDrafts = {
    get(key) {
      try {
        const current = sessionStorage.getItem(key);
        if (current !== null) return current;
        const legacy = localStorage.getItem(key);
        if (legacy !== null) {
          sessionStorage.setItem(key, legacy);
          localStorage.removeItem(key);
        }
        return legacy;
      } catch (_) { return null; }
    },
    set(key, value) {
      try { sessionStorage.setItem(key, value); } catch (_) { /* Storage may be disabled. */ }
    },
    remove(key) {
      try { sessionStorage.removeItem(key); } catch (_) { /* Storage may be disabled. */ }
    }
  };

  const page = document.body.dataset.page || '';
  const gradePages = new Set(['degree', 'diploma', 'kmtc', 'certificate', 'artisan', 'ttc']);
  const resultsPages = new Set(['results', 'show_results', 'verified_results_dashboard', 'show_verified_level_results']);
  const steps = ['Grades', 'Details', 'Payment', 'Results'];
  const draftKeys = {
    degree: 'degreeFormData', diploma: 'dipFormData', kmtc: 'kmtcFormData',
    certificate: 'certFormData', artisan: 'artFormData', ttc: 'ttcFormData'
  };

  function currentStep() {
    if (gradePages.has(page)) return 1;
    if (page === 'enter_details') return 2;
    if (page === 'payment' || page === 'payment_wait') return 3;
    if (resultsPages.has(page)) return 4;
    return 0;
  }

  function mountStepper() {
    const active = currentStep();
    if (!active) return;

    const main = document.querySelector('.main-wrapper') || document.querySelector('main');
    if (!main || main.querySelector('.cc-flow-wrap')) return;
    const nav = document.createElement('nav');
    nav.className = 'cc-flow-wrap';
    nav.setAttribute('aria-label', 'Assessment progress');
    const list = document.createElement('ol');
    list.className = 'cc-flow-stepper';
    steps.forEach((label, index) => {
      const number = index + 1;
      const item = document.createElement('li');
      item.className = 'cc-flow-step' + (number < active ? ' is-complete' : '') + (number === active ? ' is-current' : '');
      if (number === active) item.setAttribute('aria-current', 'step');
      const marker = document.createElement('span');
      marker.className = 'cc-flow-step-index';
      marker.setAttribute('aria-hidden', 'true');
      marker.textContent = number < active ? '✓' : String(number);
      const text = document.createElement('span');
      text.textContent = label;
      item.append(marker, text);
      list.appendChild(item);
    });
    nav.appendChild(list);
    main.insertBefore(nav, main.firstChild);
  }

  function mountAssessmentProgress(form) {
    if (!form || form.querySelector('.cc-assessment-progress')) return;
    const requiredFields = Array.from(form.querySelectorAll('input[required], select[required], textarea[required]'));
    if (!requiredFields.length) return;

    const panel = document.createElement('section');
    panel.className = 'cc-assessment-progress';
    panel.setAttribute('aria-label', 'Required fields progress');
    panel.setAttribute('role', 'group');
    const head = document.createElement('div');
    head.className = 'cc-assessment-progress-head';
    const label = document.createElement('span');
    label.textContent = 'Required information';
    const count = document.createElement('span');
    count.className = 'cc-assessment-progress-count';
    count.setAttribute('aria-live', 'polite');
    const track = document.createElement('div');
    track.className = 'cc-assessment-progress-track';
    track.setAttribute('role', 'progressbar');
    track.setAttribute('aria-label', 'Required fields completed');
    track.setAttribute('aria-valuemin', '0');
    track.setAttribute('aria-valuemax', String(requiredFields.length));
    const fill = document.createElement('div');
    fill.className = 'cc-assessment-progress-fill';
    track.appendChild(fill);
    head.append(label, count);
    const help = document.createElement('p');
    help.className = 'cc-assessment-help';
    help.append('Select the grades for the subjects you sat. ');
    const helpLink = document.createElement('a');
    helpLink.href = '/chat';
    helpLink.textContent = 'Ask the Courses Checker assistant';
    help.append(helpLink, '.');
    panel.append(head, track, help);
    form.insertBefore(panel, form.firstChild);

    const update = () => {
      const complete = requiredFields.filter((field) => field.validity.valid).length;
      count.textContent = `${complete} of ${requiredFields.length} required fields complete`;
      track.setAttribute('aria-valuenow', String(complete));
      fill.style.width = `${requiredFields.length ? (complete / requiredFields.length) * 100 : 0}%`;
    };
    requiredFields.forEach((field) => {
      field.addEventListener('input', update);
      field.addEventListener('change', update);
    });
    update();
  }

  function addInlineValidation(form) {
    let firstInvalid = null;
    form.addEventListener('invalid', (event) => {
      const field = event.target;
      if (!(field instanceof HTMLElement)) return;
      const disclosure = field.closest('details.cc-subject-disclosure');
      if (disclosure) disclosure.open = true;
      field.setAttribute('aria-invalid', 'true');
      const wrapper = field.closest('.form-group, .form-group-modern, .dipform-group, .kmtcform-group, .certform-group, .artform-group, .ttcform-group, .mb-3') || field.parentElement;
      if (wrapper && !wrapper.querySelector('.cc-field-error')) {
        const message = document.createElement('span');
        message.className = 'cc-field-error';
        message.id = `cc-error-${field.id || Math.random().toString(36).slice(2)}`;
        message.textContent = field.validity.valueMissing ? 'Please complete this required field.' : 'Please check the value entered.';
        message.setAttribute('role', 'alert');
        wrapper.appendChild(message);
        const describedBy = field.getAttribute('aria-describedby');
        field.setAttribute('aria-describedby', [describedBy, message.id].filter(Boolean).join(' '));
        wrapper.classList.add('cc-has-error');
      }
      if (!firstInvalid) {
        firstInvalid = field;
        window.requestAnimationFrame(() => {
          const target = firstInvalid;
          firstInvalid = null;
          if (target) target.focus();
        });
      }
    }, true);

    form.addEventListener('input', clearError);
    form.addEventListener('change', clearError);

    function clearError(event) {
      const field = event.target;
      if (!(field instanceof HTMLElement) || !field.validity?.valid) return;
      field.removeAttribute('aria-invalid');
      const wrapper = field.closest('.cc-has-error');
      if (!wrapper) return;
      wrapper.querySelectorAll('.cc-field-error').forEach((message) => message.remove());
      wrapper.classList.remove('cc-has-error');
      const ids = (field.getAttribute('aria-describedby') || '').split(/\s+/).filter((id) => !id.startsWith('cc-error-'));
      if (ids.length) field.setAttribute('aria-describedby', ids.join(' '));
      else field.removeAttribute('aria-describedby');
    }
  }

  function groupOptionalSubjects(form) {
    // Keep the existing controls in the form, with their original names and values.
    const groups = form.querySelectorAll('.dipsubject-group, .kmtcsubject-group, .certsubject-group, .artsubject-group, .ttcsubject-group');
    groups.forEach((group) => {
      const heading = group.querySelector('h2');
      if (!heading || group.querySelector('[required]') || group.parentElement?.matches('details')) return;
      const disclosure = document.createElement('details');
      disclosure.className = 'cc-subject-disclosure';
      disclosure.open = Array.from(group.querySelectorAll('select, input')).some((field) => Boolean(field.value));
      const summary = document.createElement('summary');
      const title = document.createElement('span');
      title.textContent = heading.textContent.trim();
      const hint = document.createElement('span');
      hint.className = 'cc-subject-hint';
      hint.textContent = 'Optional subjects';
      summary.append(title, hint);
      group.before(disclosure);
      disclosure.append(summary, group);
      heading.classList.add('cc-visually-hidden-heading');
    });
  }

  function associateAssessmentLabels(form) {
    form.querySelectorAll('.form-group-modern').forEach((group) => {
      const field = group.querySelector('input, select');
      const label = group.querySelector('label');
      if (!field || !label || !field.name) return;
      if (!field.id) field.id = `cc-${field.name}`;
      if (!label.htmlFor) label.htmlFor = field.id;
    });
  }

  function addResultsGuidance() {
    if (!resultsPages.has(page)) return;
    document.body.classList.add('cc-results-page');
    const heading = document.querySelector('.main-wrapper h1, main h1');
    if (!heading || document.querySelector('.cc-results-note')) return;
    const note = document.createElement('p');
    note.className = 'cc-results-note';
    note.textContent = 'These results are eligibility guidance based on your submitted grades and the programme information currently available. They do not guarantee official placement.';
    heading.insertAdjacentElement('afterend', note);
  }

  function enhanceResultSearch() {
    if (!resultsPages.has(page)) return;
    const search = document.getElementById('courseSearch');
    if (!search) return;
    search.setAttribute('aria-label', 'Search your results by course, code or institution');
    search.setAttribute('type', 'search');
    search.setAttribute('enterkeyhint', 'search');
  }

  function enhanceDetailsForm() {
    if (page !== 'enter_details') return;
    const form = document.querySelector('.main-wrapper form');
    if (!form) return;
    form.classList.add('cc-details-form');
    form.parentElement?.classList.add('cc-details-card');
    const email = form.querySelector('input[type="email"]');
    if (email) email.setAttribute('autocomplete', 'email');
    const index = form.querySelector('#index_number');
    if (index) {
      index.setAttribute('inputmode', 'numeric');
      index.setAttribute('autocomplete', 'off');
      index.setAttribute('aria-describedby', 'index_number_help');
      const help = index.parentElement?.querySelector('.form-text');
      if (help) help.id = 'index_number_help';
    }
  }

  function init() {
    mountStepper();
    if (resultsPages.has(page)) {
      const key = draftKeys[document.body.dataset.flow];
      if (key) window.ccAssessmentDrafts.remove(key);
    }
    const assessment = document.querySelector('#degreeForm, #dipForm, #kmtcForm, #certForm, #artForm, #ttcForm');
    if (assessment) {
      associateAssessmentLabels(assessment);
      mountAssessmentProgress(assessment);
      addInlineValidation(assessment);
      groupOptionalSubjects(assessment);
    }
    enhanceDetailsForm();
    addResultsGuidance();
    enhanceResultSearch();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, { once: true });
  else init();
})();
