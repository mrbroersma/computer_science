// Pages for cs.dmcsemail.org. Same layout as the CFDA site: Home › Grade › Unit › Lesson.
// Addresses: #/ · #/g6 · #/g6/u2 · #/g6/u2/l1. Visit #/preview on a teacher Chromebook to see lessons before they open.
(function () {
  'use strict';
  const app = document.getElementById('app');
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  SITE.grades.sort((a, b) => a.n - b.n);

  const store = {
    get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set(k, v) { try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch (e) {} }
  };
  const preview = () => store.get('csPreview') === '1';

  // Breadcrumbs: each part is [short label, long label (hidden on small screens), link]. The last part is the current page.
  function crumbs(parts) {
    const all = [['CS', '', '#/']].concat(parts);
    document.getElementById('crumbs').innerHTML = all.map((p, i) => {
      const label = esc(p[0]) + (p[1] ? `<span class="long">: ${esc(p[1])}</span>` : '');
      return i === all.length - 1 && all.length > 1
        ? `<li><span aria-current="page">${label}</span></li>`
        : `<li><a href="${p[2]}">${label}</a></li>`;
    }).join('');
  }

  // Which lessons are open, from the registry's published "Website" tab (STATUS_URL in course.js).
  // No STATUS_URL: nothing is open. Sheet unreachable: show everything that's built, like CFDA.
  let OPEN = {};
  async function loadStatus() {
    if (!STATUS_URL) return;
    try {
      const r = await fetch(STATUS_URL + (STATUS_URL.includes('?') ? '&' : '?') + 't=' + Date.now(), { cache: 'no-store' });
      if (!r.ok) { OPEN = null; return; }
      const map = {};
      (await r.text()).split(/\r?\n/).slice(1).forEach(line => {
        const [key, open] = line.split(',').map(x => x.replace(/"/g, '').trim());
        if (key) map[key.toLowerCase()] = (open || '').toUpperCase() === 'TRUE';
      });
      OPEN = map;
    } catch (e) { OPEN = null; }
  }
  const isOpen = key => preview() || OPEN === null || OPEN[String(key).toLowerCase()] === true;
  const statusOf = l => l.status === 'soon' ? 'soon' : (isOpen(l.key) ? l.status : 'closed');
  // In preview, guide buttons open the master guide for the teacher (the script checks it's the teacher).
  const startUrl = key => SCRIPT_URL + '?a=' + encodeURIComponent(key) + (preview() ? '&preview=1' : '');

  function theme(u) {
    const c = (u && THEMES[u.theme]) || { main: '#0048B0', light: '#E6EEF9', dark: '#0B1F44' };
    const r = document.documentElement.style;
    r.setProperty('--main', c.main); r.setProperty('--light', c.light); r.setProperty('--dark', c.dark);
  }
  const unitStyle = u => { const c = THEMES[u.theme]; return c ? `style="--main:${c.main};--light:${c.light}"` : ''; };
  const g = n => '#/g' + n;

  function previewNote() {
    return preview() ? `<div class="note">Preview mode is on for this Chromebook, so lessons show before they open, and guide buttons open the master guide instead of making a copy. <a href="#/preview">Turn it off</a></div>` : '';
  }

  function home() {
    theme(null); crumbs([]);
    document.title = SITE.title + ' · ' + SITE.school;
    const row = gr => `<li><a href="${g(gr.n)}"><span class="n">${gr.n}</span><span class="t"><b>${esc(gr.title)}</b>
      <span class="small">${esc(gr.question)}</span></span></a></li>`;
    const soon = SITE.soon.filter(s => !SITE.grades.some(gr => gr.n === s.n)).map(s => ({ ...s, soon: true }));
    const rows = SITE.grades.concat(soon).sort((a, b) => a.n - b.n).map(gr => gr.soon
      ? `<li><span class="off"><span class="n">${gr.n}</span><span class="t"><b>${esc(gr.title)}</b><span class="small">${esc(gr.text)}</span></span><span class="pill soon">Coming soon</span></span></li>`
      : row(gr)).join('');
    app.innerHTML = `
      <div class="hero home"><img src="assets/ms-logo-white.png" alt="DeMotte Christian Middle School">
        <div class="words"><h1>${esc(SITE.title)}</h1>
        <div class="q">Pick your grade, then your unit and today’s lesson. Each lesson page tells you exactly what to do.</div></div></div>
      ${previewNote()}
      <h2>Middle school</h2>
      <ul class="lessons units">${rows}</ul>
      <h2>High school</h2>
      <ul class="lessons units"><li><a class="hs" href="${esc(SITE.cfda.url)}"><span class="n">HS</span><span class="t"><b>${esc(SITE.cfda.title)} ↗</b>
        <span class="small">${esc(SITE.cfda.text)}</span></span></a></li></ul>
      ${SITE.links ? `<h2>Websites</h2>
      <ul class="lessons units"><li><a class="web" href="#/links"><span class="n">🌐</span><span class="t"><b>Coding games and other sites</b>
        <span class="small">For every grade and CFDA.</span></span></a></li></ul>` : ''}`;
  }

  // Outside websites for all grades and CFDA (SITE.links in course.js). CFDA's home page links here too.
  function links() {
    theme(null); crumbs([['Websites', '', '#/links']]);
    document.title = 'Websites · ' + SITE.title;
    app.innerHTML = `
      <div class="hero"><div class="words"><h1>Websites</h1>
        <div class="q">Coding games and other sites to explore. They open in a new tab.</div></div></div>
      ${SITE.links.map(grp => `<h2>${esc(grp.group)}</h2>
        <ul class="resources">${grp.sites.map(r => `<li><a href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.title)} ↗</a>${r.text ? `<span class="small">${esc(r.text)}</span>` : ''}</li>`).join('')}</ul>`).join('')}
      <p><a href="#/">← Computer Science home</a></p>`;
  }

  // Grades whose units open as a drop-down on the grade page (trying it on Grade 6 first).
  // Only lessons that are open in the registry show, and the project name is a link only once it's open.
  const DROPDOWN_GRADES = [6];
  function unitDrop(gr, u) {
    const base = `${g(gr.n)}/u${u.n}`;
    const open = u.lessons.filter(l => !['soon', 'closed'].includes(statusOf(l)));
    const p = u.project;
    const projOpen = p && p.status !== 'soon' && isOpen(p.key);
    const proj = !p ? '' : projOpen
      ? `<a class="proj-link" href="${startUrl(p.key)}" target="_blank" rel="noopener">${esc('Project: ' + p.title)} ↗</a>`
      : esc('Project: ' + p.title);
    return `
        <li><details class="unit" ${unitStyle(u)}><summary><span class="n">${u.n}</span><span class="t"><b>Unit ${u.n}: ${esc(u.title)}</b>
        <span class="small">${esc(u.question)}</span><span class="small proj">${proj}</span></span></summary>
        <div class="drop">
          ${open.length ? `<ul class="lessons">${open.map(l => `<li><a href="${base}/l${l.n}"><span class="n">${l.n}</span><span class="t"><b>${esc(l.title)}</b>${l.q ? `<span class="small">${esc(l.q)}</span>` : ''}</span></a></li>`).join('')}</ul>`
                        : '<p class="small">No lessons are open yet.</p>'}
          <p class="small"><a href="${base}">Unit ${u.n} page: study guide, slides and quizzes →</a></p>
        </div></details></li>`;
  }

  function grade(gr) {
    theme(null); crumbs([['Grade ' + gr.n, '', g(gr.n)]]);
    document.title = gr.title;
    app.innerHTML = `
      <div class="hero"><div class="eyebrow">Grade ${gr.n}</div><h1>${esc(gr.title)}</h1><div class="q">${esc(gr.question)}</div></div>
      ${previewNote()}
      <div class="card">${gr.intro.map(t => `<p>${esc(t)}</p>`).join('')}</div>
      <h2>Units</h2>
      <ul class="lessons units">${gr.units.map(u => DROPDOWN_GRADES.includes(gr.n) ? unitDrop(gr, u) : `
        <li><a href="${g(gr.n)}/u${u.n}" ${unitStyle(u)}><span class="n">${u.n}</span><span class="t"><b>Unit ${u.n}: ${esc(u.title)}</b>
        <span class="small">${esc(u.question)}</span><span class="small proj">${u.project ? esc('Project: ' + u.project.title) : ''}</span></span></a></li>`).join('')}
      </ul>
      <h2>How your grade works</h2>
      <table><tr><th>Category</th><th>Weight</th><th>What counts</th></tr>
        ${gr.grading.map(r => `<tr><td><b>${esc(r[0])}</b></td><td>${esc(r[1])}</td><td>${esc(r[2])}</td></tr>`).join('')}</table>
      <h2>What you need</h2>
      <ul class="finish">${gr.needs.map(n => `<li>${esc(n)}</li>`).join('')}</ul>
      <h2>Using AI in this class</h2>
      <div class="note">${esc(gr.ai)}</div>`;
  }

  // A lesson's study guide: the big idea, a short writeup and the key words from its guide.
  function studyGuide(r) {
    return `<p class="big">${esc(r.big)}</p>${(r.text || []).map(t => `<p>${t}</p>`).join('')}
      ${(r.words || []).length ? `<table class="words"><tr><th>Word</th><th>What it means</th><th>Example</th></tr>
      ${r.words.map(([w, m, e]) => `<tr><td><b>${esc(w)}</b></td><td>${esc(m)}</td><td>${esc(e)}</td></tr>`).join('')}</table>` : ''}`;
  }

  // Lessons whose study guide students can see: written and open (or in preview).
  function studiedLessons(u) {
    return u.lessons.filter(l => l.review && !['soon', 'closed'].includes(statusOf(l)));
  }

  function study(gr, u) {
    const base = `${g(gr.n)}/u${u.n}`;
    theme(u); crumbs([['Grade ' + gr.n, '', g(gr.n)], ['Unit ' + u.n, u.title, base], ['Study guide', '', `${base}/study`]]);
    document.title = `Unit ${u.n} Study Guide: ${u.title}`;
    const ls = studiedLessons(u);
    app.innerHTML = `
      <div class="hero"><div class="eyebrow">Grade ${gr.n} · Unit ${u.n}</div><h1>Study Guide</h1><div class="q">${esc(u.title)}: the big ideas and key words from every lesson so far.</div></div>
      ${previewNote()}
      ${ls.length ? ls.map(l => `<div class="card study"><h3><a href="${base}/l${l.n}">Lesson ${l.n}: ${esc(l.title)}</a></h3>${studyGuide(l.review)}</div>`).join('')
                  : '<p class="small">The study guide fills in as lessons open.</p>'}
      <p><a href="${base}">← All Unit ${u.n} lessons</a></p>`;
  }

  function unit(gr, u) {
    theme(u); crumbs([['Grade ' + gr.n, '', g(gr.n)], ['Unit ' + u.n, u.title, `${g(gr.n)}/u${u.n}`]]);
    document.title = `Grade ${gr.n} Unit ${u.n}: ${u.title}`;
    const pill = l => ({
      ready: '<span class="pill ready">Ready</span>',
      teacher: '<span class="pill teacher">With your teacher</span>',
      closed: '<span class="pill closed">Not open yet</span>',
      soon: '<span class="pill soon">Coming soon</span>'
    })[statusOf(l)];
    const studied = studiedLessons(u);
    const p = u.project;
    const projOpen = p && p.status !== 'soon' && isOpen(p.key);
    app.innerHTML = `
      <div class="hero"><div class="eyebrow">Grade ${gr.n} · Unit ${u.n}</div><h1>${esc(u.title)}</h1><div class="q">${esc(u.question)}</div></div>
      ${previewNote()}
      <p>${esc(u.blurb)}</p>
      ${p ? `<div class="card step"><div class="num">★</div><div><h3>Unit project: ${esc(p.title)}</h3>
        <p class="small">${esc(p.text)}</p>
        ${projOpen ? `<a class="btn ghost" href="${startUrl(p.key)}" target="_blank" rel="noopener">Open my project guide</a>`
                   : `<span class="locked">${p.status === 'soon' ? 'Coming soon' : 'Not open yet'}</span>`}</div></div>` : ''}
      ${studied.length ? `<div class="card step"><div class="num">📖</div><div><h3>Study guide</h3>
        <p class="small">The big ideas and key words from every lesson so far, on one page. Use it to review for a quiz or test.</p>
        <a class="btn ghost" href="${g(gr.n)}/u${u.n}/study">Open the Unit ${u.n} study guide</a></div></div>` : ''}
      ${u.slides ? `<div class="card step"><div class="num">▶</div><div><h3>Unit slides</h3>
        <p class="small">The slides from class: each lesson's goal, key words and wrap-up question.</p>
        <a class="btn ghost" href="${esc(u.slides)}" target="_blank" rel="noopener">Open the Unit ${u.n} slides</a></div></div>` : ''}
      ${(u.quizzes || []).map(q => `<div class="card step"><div class="num">✎</div><div><h3>${esc(q.title)}</h3>
        <p class="small">${esc(q.text || '')}${studied.length ? ` Study with the <a href="${g(gr.n)}/u${u.n}/study">Unit ${u.n} study guide</a>.` : ''}</p>
        ${isOpen(q.key) ? `<a class="btn" href="${startUrl(q.key)}" target="_blank" rel="noopener">Start ${esc(q.title)}</a>
          <p class="small">Work on your own: no AI, notes or other tabs. You can submit once.</p>`
                        : '<span class="locked">Not open yet</span>'}</div></div>`).join('')}
      <h2>Lessons</h2>
      ${u.lessons.length ? '' : '<p class="small">Lessons for this unit will be posted here soon.</p>'}
      <ul class="lessons">${u.lessons.map(l => {
        const inner = `<span class="n">${l.n}</span><span class="t"><b>${esc(l.title)}</b>${l.q ? `<span class="small">${esc(l.q)}</span>` : ''}</span>${pill(l)}`;
        const st = statusOf(l);
        return `<li>${st === 'soon' || st === 'closed' ? `<span class="off">${inner}</span>` : `<a href="${g(gr.n)}/u${u.n}/l${l.n}">${inner}</a>`}</li>`;
      }).join('')}</ul>
      <p><a href="${g(gr.n)}">← All Grade ${gr.n} units</a></p>`;
  }

  function lesson(gr, u, l) {
    const base = `${g(gr.n)}/u${u.n}`;
    theme(u); crumbs([['Grade ' + gr.n, '', g(gr.n)], ['Unit ' + u.n, u.title, base], ['Lesson ' + l.n, l.title, `${base}/l${l.n}`]]);
    document.title = `Lesson ${l.n}: ${l.title}`;
    const checks = (l.checks || []).map((c, i) => `
      <details class="check"><summary>${esc(c.label)} <span class="small" style="font-weight:400;color:var(--muted)">(${esc(c.when)})</span></summary>
        <div class="gate" id="g${i}"><p><b>Stop.</b> Did you write your own answer in your guide first? Checking before you try is skipping the learning.</p>
        <button class="btn" data-show="${i}">Yes, show me</button></div>
        <div class="answer" id="a${i}" hidden>${c.html}</div></details>`).join('');
    let step = 1;
    app.innerHTML = `
      <div class="hero"><div class="eyebrow">Grade ${gr.n} · Unit ${u.n} · Lesson ${l.n}${l.status === 'teacher' ? ' · With your teacher' : ''}</div>
      <h1>${esc(l.title)}</h1>${l.q ? `<div class="q">${esc(l.q)}</div>` : ''}</div>
      ${previewNote()}
      ${l.status === 'teacher' ? `<div class="note">Your teacher runs today’s lesson. Open your guide and follow along.</div>` : ''}

      <div class="card step"><div class="num">${step++}</div><div>
        <h3>Sit with your partner and open your guide</h3>
        <p>Each person clicks the button. It makes <b>your own copy</b>, already shared with your teacher. Click it again any time to get back to the same copy.</p>
        <a class="btn" href="${startUrl(l.key)}" target="_blank" rel="noopener">Open my Lesson ${l.n} guide</a>
        <p class="small">Opens in a new tab. Keep this page open too. You’ll need it for the activities and to check answers.</p>
      </div></div>

      ${(l.resources || []).filter(r => r.url).length ? `<div class="card step"><div class="num">${step++}</div><div>
        <h3>Websites for this lesson</h3>
        <p>Your guide tells you when to open each one. They open in a new tab.</p>
        <ul class="resources">${l.resources.filter(r => r.url).map(r => `<li><a href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.title)} ↗</a>${r.text ? `<span class="small">${esc(r.text)}</span>` : ''}</li>`).join('')}</ul>
      </div></div>` : ''}

      ${l.extra && typeof EXTRAS === 'object' && EXTRAS[l.extra] ? `<div class="card step"><div class="num">${step++}</div><div>${EXTRAS[l.extra].html()}</div></div>` : ''}

      ${checks ? `<div class="card step"><div class="num">${step++}</div><div>
        <h3>Check your answers</h3>
        <p>Your guide tells you when to open each check. Don’t erase your first answers. Add a note if you missed something.</p>
        ${checks}</div></div>` : ''}

      ${l.finish ? `<div class="card step"><div class="num">${step++}</div><div>
        <h3>Before you finish</h3><ul class="finish">${l.finish.map(f => `<li>${esc(f)}</li>`).join('')}</ul>
        <p class="small">Your guide saves by itself. There is nothing to turn in.</p></div></div>` : ''}

      ${l.review ? `<details class="study"><summary>📖 Study guide for this lesson</summary>
        <div class="body">${studyGuide(l.review)}
        <p class="small"><a href="${base}/study">See the whole Unit ${u.n} study guide →</a></p></div></details>` : ''}

      <p><a href="${base}">← All Unit ${u.n} lessons</a></p>`;
    app.querySelectorAll('[data-show]').forEach(b => b.addEventListener('click', () => {
      document.getElementById('g' + b.dataset.show).hidden = true;
      document.getElementById('a' + b.dataset.show).hidden = false;
    }));
    if (l.extra && typeof EXTRAS === 'object' && EXTRAS[l.extra]) EXTRAS[l.extra].connect(app);
  }

  function route() {
    const h = location.hash;
    if (h === '#/preview') {
      store.set('csPreview', preview() ? null : '1');
      location.replace('#/');
      return;
    }
    // Old addresses from the first version of the site (#/grade-6/...) go to the grade page.
    if (h === '#/links' && SITE.links) { links(); window.scrollTo(0, 0); return; }
    const old = h.match(/^#\/grade-(\d)/);
    if (old) { location.replace('#/g' + old[1]); return; }
    const m = h.match(/^#\/g(\d)(?:\/u(\d+)(?:\/(?:l(\d+)|(study)))?)?\/?$/);
    const gr = m && SITE.grades.find(x => x.n === +m[1]);
    const u = gr && m[2] && gr.units.find(x => x.n === +m[2]);
    const l = u && m[3] && u.lessons.find(x => x.n === +m[3]);
    if (!gr) home();
    else if (!m[2] || !u) grade(gr);
    else if (m[4]) study(gr, u);
    else if (l && (statusOf(l) === 'ready' || statusOf(l) === 'teacher')) lesson(gr, u, l);
    else unit(gr, u);
    window.scrollTo(0, 0);
  }

  document.getElementById('foot').textContent = SITE.title + ' · ' + SITE.school;
  window.addEventListener('hashchange', route);
  loadStatus().then(route);
})();
