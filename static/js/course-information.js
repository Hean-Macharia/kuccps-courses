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
})();
