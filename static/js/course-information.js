(function () {
  'use strict';
  const references = new Map();
  let dialog, activeRequest, opener;

  function element(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text) node.textContent = text;
    return node;
  }

  function createDialog() {
    dialog = element('dialog', 'course-info-dialog');
    dialog.setAttribute('aria-labelledby', 'course-info-title');
    const top = element('div', 'course-info-top');
    const label = element('span', 'course-info-eyebrow', 'COURSE GUIDE');
    const close = element('button', 'course-info-close', '×');
    close.type = 'button';
    close.setAttribute('aria-label', 'Close course information');
    close.addEventListener('click', () => dialog.close());
    top.append(label, close);
    const title = element('h2', 'course-info-title');
    title.id = 'course-info-title';
    const subtitle = element('p', 'course-info-subtitle');
    const facts = element('div', 'course-info-facts');
    const explanation = element('section', 'course-info-explanation');
    explanation.setAttribute('aria-live', 'polite');
    dialog.append(top, title, subtitle, facts, explanation);
    document.body.appendChild(dialog);
    dialog.addEventListener('close', () => {
      activeRequest?.abort();
      activeRequest = null;
      opener?.focus();
    });
    dialog.addEventListener('click', (event) => {
      if (event.target === dialog) {
        const box = dialog.getBoundingClientRect();
        if (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom) dialog.close();
      }
    });
  }

  function showFacts(info) {
    const facts = dialog.querySelector('.course-info-facts');
    facts.replaceChildren();
    facts.append(element('p', 'course-info-match',
      'Why this appears: Courses Checker returned this programme for the results you submitted in this category.'));
    const summary = [info.category, info.duration].filter(Boolean).join(' · ');
    if (summary) facts.append(element('p', 'course-info-summary', summary));

    const items = [['Programme code', info.code], ['Minimum mean grade', info.minimum_grade],
      ['Cluster cut-off', info.cut_off_points]];
    const subjects = Object.entries(info.subjects || {});
    if (subjects.length) items.push(['Subject requirements', subjects.map(([name, grade]) => `${name}: ${grade}`).join(' · ')]);
    const list = element('dl', 'course-info-fact-list');
    items.forEach(([name, value]) => {
      if (!value) return;
      const row = element('div', 'course-info-fact');
      row.append(element('dt', '', name), element('dd', '', String(value)));
      list.appendChild(row);
    });
    if (list.children.length) {
      const details = element('details', 'course-info-details');
      details.append(element('summary', '', 'Entry requirements and programme details'), list);
      facts.appendChild(details);
    }
    if (info.description) {
      const details = element('details', 'course-info-details');
      details.append(element('summary', '', 'Published course description'),
        element('p', 'course-info-description', info.description));
      facts.appendChild(details);
    }

    const actions = element('div', 'course-info-links');
    const links = [
      ['institution_programmes_url', 'Official institution programmes'],
      ['institution_contact_url', 'Contact institution']
    ];
    links.forEach(([key, label]) => {
      if (!info[key]) return;
      try {
        const url = new URL(info[key]);
        if (url.protocol !== 'https:') return;
        const link = element('a', 'course-info-link', label);
        link.href = url.href;
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        actions.appendChild(link);
      } catch (_) { /* Ignore malformed institution URLs. */ }
    });
    if (info.name) {
      const ask = element('a', 'course-info-link course-info-ask', 'Ask about this course');
      const question = `Tell me about ${info.name}${info.institution ? ` at ${info.institution}` : ''}`;
      ask.href = `/chat?${new URLSearchParams({ask: question}).toString()}`;
      actions.appendChild(ask);
    }
    if (actions.children.length) facts.appendChild(actions);
  }

  function showReference(data, overview) {
    const section = dialog.querySelector('.course-info-explanation');
    section.replaceChildren();
    if (overview) {
      section.append(element('h3', '', 'About this course'),
        element('p', 'course-info-generated', overview),
        element('p', 'course-info-note', 'General course overview. Published requirements are in the expandable details above.'));
    }
    if (!data && !overview) {
      section.replaceChildren(element('p', 'course-info-note', 'A course overview is unavailable right now. The published entry details are still available above.'));
      return;
    }
    if (!data) return;
    const details = element('details', 'course-info-reference');
    details.append(element('summary', '', `Further reading: ${data.title}`), element('p', '', data.text));
    const credit = element('p', 'course-info-note', 'Source: ');
    const source = element('a', '', 'Wikipedia');
    source.href = data.url;
    source.target = '_blank';
    source.rel = 'noopener noreferrer';
    const license = element('a', '', 'CC BY-SA 4.0');
    license.href = 'https://creativecommons.org/licenses/by-sa/4.0/';
    license.target = '_blank';
    license.rel = 'noopener noreferrer';
    credit.append(source, ' · ', license, ' · Excerpt shortened for display. This describes the subject generally.');
    details.append(credit);
    section.append(details);
  }

  async function loadExplanation(token) {
    const section = dialog.querySelector('.course-info-explanation');
    if (references.has(token)) {
      const cached = references.get(token);
      showReference(cached.reference, cached.overview);
      return;
    }
    section.replaceChildren(element('p', 'course-info-loading', 'Preparing a course overview…'));
    const controller = new AbortController();
    activeRequest = controller;
    const timer = window.setTimeout(() => controller.abort(), 30000);
    try {
      const response = await fetch('/api/course-information', {
        method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({token}), signal: controller.signal
      });
      const result = await response.json();
      if (!response.ok || !Object.prototype.hasOwnProperty.call(result, 'overview') ||
          !Object.prototype.hasOwnProperty.call(result, 'reference')) throw new Error('Unavailable');
      if (activeRequest !== controller || !dialog.open) return;
      references.set(token, {reference: result.reference, overview: result.overview});
      showReference(result.reference, result.overview);
    } catch (_) {
      if (activeRequest !== controller || !dialog.open) return;
      section.replaceChildren(element('p', 'course-info-note', 'The reference could not be loaded. Catalogue details remain available above.'));
      const retry = element('button', 'course-info-retry', 'Try reference again');
      retry.type = 'button';
      retry.addEventListener('click', () => loadExplanation(token));
      section.appendChild(retry);
    } finally {
      window.clearTimeout(timer);
      if (activeRequest === controller) activeRequest = null;
    }
  }

  function compareDetails(info) {
    return {
      name: info.name || 'Programme',
      institution: info.institution || 'Not listed',
      category: info.category || 'Not listed',
      duration: info.duration || 'Not listed',
      minimum_grade: info.minimum_grade || 'Not listed',
      cut_off_points: info.cut_off_points || 'Not listed',
      subjects: Object.entries(info.subjects || {}).map(([name, grade]) => `${name}: ${grade}`).join(' · ') || 'Not listed'
    };
  }

  function initCompare() {
    const infoButtons = Array.from(document.querySelectorAll('[data-course-info-token]'));
    if (!infoButtons.length) return;

    const selected = new Map();
    const compareBar = element('section', 'course-compare-bar');
    compareBar.hidden = true;
    compareBar.setAttribute('aria-label', 'Course comparison');
    const status = element('p', 'course-compare-status', 'Select up to three courses to compare.');
    status.setAttribute('aria-live', 'polite');
    const compare = element('button', 'course-compare-action', 'Compare selected (0)');
    compare.type = 'button';
    compare.disabled = true;
    const clear = element('button', 'course-compare-clear', 'Clear');
    clear.type = 'button';
    compareBar.append(status, compare, clear);
    const results = document.querySelector('#courses-display, #courses-container, #courses-grid');
    if (results?.parentNode) results.parentNode.insertBefore(compareBar, results);

    let compareDialog;
    const updateBar = () => {
      const count = selected.size;
      compareBar.hidden = count === 0;
      compare.textContent = `Compare selected (${count})`;
      compare.disabled = count < 2;
      status.textContent = count === 1 ? 'Select one more course to compare.' : `${count} of 3 courses selected.`;
      infoButtons.forEach((infoButton) => {
        const button = infoButton.parentElement?.querySelector('.course-info-compare-trigger');
        if (!button) return;
        const key = button.dataset.compareKey;
        const isSelected = selected.has(key);
        button.textContent = isSelected ? 'Selected for compare' : 'Compare';
        button.setAttribute('aria-pressed', String(isSelected));
      });
    };

    const renderComparison = () => {
      if (!compareDialog) {
        compareDialog = element('dialog', 'course-compare-dialog');
        compareDialog.setAttribute('aria-labelledby', 'course-compare-title');
        const header = element('div', 'course-compare-header');
        const title = element('h2', '', 'Compare courses');
        title.id = 'course-compare-title';
        const close = element('button', 'course-compare-close', 'Close');
        close.type = 'button';
        close.addEventListener('click', () => compareDialog.close());
        header.append(title, close);
        compareDialog.appendChild(header);
        document.body.appendChild(compareDialog);
      }
      const oldTable = compareDialog.querySelector('.course-compare-table-wrap');
      oldTable?.remove();
      const wrap = element('div', 'course-compare-table-wrap');
      wrap.setAttribute('role', 'region');
      wrap.setAttribute('aria-label', 'Comparison details');
      wrap.tabIndex = 0;
      const table = document.createElement('table');
      table.className = 'course-compare-table';
      const head = document.createElement('thead');
      const headRow = document.createElement('tr');
      const blank = document.createElement('th');
      blank.scope = 'col';
      blank.textContent = 'Details';
      headRow.appendChild(blank);
      const courses = Array.from(selected.values());
      courses.forEach((course) => {
        const th = document.createElement('th');
        th.scope = 'col';
        th.textContent = course.name;
        headRow.appendChild(th);
      });
      head.appendChild(headRow);
      table.appendChild(head);
      const body = document.createElement('tbody');
      const fields = [
        ['Institution', 'institution'], ['Category', 'category'], ['Duration', 'duration'],
        ['Minimum mean grade', 'minimum_grade'], ['Cluster cut-off', 'cut_off_points'],
        ['Subject requirements', 'subjects']
      ];
      fields.forEach(([label, key]) => {
        const row = document.createElement('tr');
        const th = document.createElement('th');
        th.scope = 'row';
        th.textContent = label;
        row.appendChild(th);
        courses.forEach((course) => {
          const cell = document.createElement('td');
          cell.textContent = course[key];
          row.appendChild(cell);
        });
        body.appendChild(row);
      });
      table.append(head, body);
      wrap.appendChild(table);
      compareDialog.appendChild(wrap);
      if (!compareDialog.open) compareDialog.showModal();
    };

    infoButtons.forEach((infoButton) => {
      let info;
      try { info = JSON.parse(infoButton.dataset.courseInfo); } catch (_) { return; }
      const actionGroup = element('div', 'course-info-card-actions');
      const parent = infoButton.parentNode;
      if (!parent) return;
      parent.insertBefore(actionGroup, infoButton);
      actionGroup.appendChild(infoButton);
      const button = element('button', 'course-info-compare-trigger', 'Compare');
      button.type = 'button';
      const course = compareDetails(info);
      const key = [course.name, course.institution, course.category].join('|').toLowerCase();
      button.dataset.compareKey = key;
      button.addEventListener('click', () => {
        if (selected.has(key)) selected.delete(key);
        else if (selected.size >= 3) status.textContent = 'Compare up to three courses at a time.';
        else selected.set(key, course);
        updateBar();
      });
      actionGroup.appendChild(button);
    });
    compare.addEventListener('click', renderComparison);
    clear.addEventListener('click', () => { selected.clear(); updateBar(); });
    updateBar();
  }

  document.addEventListener('click', (event) => {
    const button = event.target.closest('[data-course-info-token]');
    if (!button) return;
    let info;
    try { info = JSON.parse(button.dataset.courseInfo); } catch (_) { return; }
    if (!dialog) createDialog();
    activeRequest?.abort();
    opener = button;
    dialog.querySelector('.course-info-title').textContent = info.name;
    dialog.querySelector('.course-info-subtitle').textContent = info.institution || '';
    showFacts(info);
    if (!dialog.open) dialog.showModal();
    loadExplanation(button.dataset.courseInfoToken);
  });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initCompare, {once: true});
  else initCompare();
})();
