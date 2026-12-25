/* Adds quick links to the existing subject groups without changing form fields. */
(function () {
  'use strict';

  const formSelector = '#degreeForm, #dipForm, #certForm, #artForm, #kmtcForm, #ttcForm';

  function initialiseGradeNavigation() {
    const form = document.querySelector(formSelector);
    const subjectList = form?.querySelector('.subjects');
    if (!subjectList || subjectList.querySelector('.grade-jump-nav')) return;

    const groups = Array.from(subjectList.children).filter((group) =>
      group.querySelector('h2') && group.querySelector('select[name]')
    );
    if (!groups.length) return;

    const nav = document.createElement('nav');
    nav.className = 'grade-jump-nav';
    nav.setAttribute('aria-label', 'Jump to KCSE subject group');

    const head = document.createElement('div');
    head.className = 'grade-jump-head';
    const title = document.createElement('p');
    title.className = 'grade-jump-title';
    title.textContent = 'Jump to a subject group';
    const progress = document.createElement('p');
    progress.className = 'grade-jump-progress';
    progress.setAttribute('role', 'status');
    progress.setAttribute('aria-live', 'polite');
    head.append(title, progress);

    const links = document.createElement('div');
    links.className = 'grade-jump-links';
    const subjectSelects = [];

    groups.forEach((group, index) => {
      const heading = group.querySelector('h2');
      const name = (heading.textContent || `Subject group ${index + 1}`).replace(/\s+/g, ' ').trim();
      const id = group.id || `grade-subject-group-${index + 1}`;
      group.id = id;
      group.classList.add('grade-subject-section');

      const selects = Array.from(group.querySelectorAll('select[name]'));
      subjectSelects.push(...selects);

      const link = document.createElement('a');
      link.className = 'grade-jump-link';
      link.href = `#${id}`;
      link.setAttribute('aria-label', name);
      const label = document.createElement('span');
      label.textContent = name;
      const count = document.createElement('span');
      count.className = 'grade-jump-count';
      count.setAttribute('aria-hidden', 'true');
      link.append(label, count);
      link.addEventListener('click', (event) => {
        event.preventDefault();
        group.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
        history.replaceState(null, '', `#${id}`);
      });

      link.dataset.gradeGroup = id;
      link.dataset.gradeCount = String(selects.length);
      links.appendChild(link);
    });

    function refreshProgress() {
      const completed = subjectSelects.filter((select) => select.value).length;
      progress.textContent = `${completed} subject grade${completed === 1 ? '' : 's'} entered`;
      groups.forEach((group) => {
        const groupSelects = Array.from(group.querySelectorAll('select[name]'));
        const filled = groupSelects.filter((select) => select.value).length;
        const link = links.querySelector(`[data-grade-group="${group.id}"]`);
        if (!link) return;
        const count = link.querySelector('.grade-jump-count');
        if (count) count.textContent = `${filled} entered`;
        link.classList.toggle('has-grades', filled > 0);
        link.setAttribute('aria-label', `${group.querySelector('h2').textContent.replace(/\s+/g, ' ').trim()}: ${filled} grades entered`);
      });
    }

    nav.append(head, links);
    subjectList.insertBefore(nav, subjectList.firstChild);
    subjectSelects.forEach((select) => select.addEventListener('change', refreshProgress));
    refreshProgress();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initialiseGradeNavigation, { once: true });
  } else {
    initialiseGradeNavigation();
  }
})();
