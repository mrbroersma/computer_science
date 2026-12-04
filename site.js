"use strict";

const content = document.querySelector("#content");
const homeTitle = "Computer Science | DeMotte Christian Schools";
const gradePath = grade => "#/grade-" + grade.number;
const unitPath = (grade, unit) => gradePath(grade) + "/" + unit.id;
const topicTitle = topic => typeof topic === "string" ? topic : topic.title;
const topicId = topic => topicTitle(topic).toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/-$/, "");

function breadcrumbs(parents, current) {
  const links = [["Home", "#/"], ...parents];
  return `<nav class="crumbs" aria-label="Breadcrumb"><ol>
    ${links.map(([name, href]) => `<li><a href="${href}">${name}</a></li>`).join("")}
    <li aria-current="page">${current}</li>
  </ol></nav>`;
}

function heading(label, title, description = "") {
  return `<div class="page-heading"><p class="label">${label}</p><h1>${title}</h1>
    ${description ? `<p class="intro">${description}</p>` : ""}</div>`;
}

function home() {
  return `<section class="hero">
    <div class="hero-copy">
      <p class="label">DeMotte Christian Middle School</p>
      <h1>Computer<br>Science<span>.</span></h1>
      <p>Find your lessons, assignments, and activity guides.</p>
    </div>
    <div class="hero-art" aria-hidden="true">
      <div class="code-window">
        <div class="window-bar"><i></i><i></i><i></i></div>
        <div class="code-lines"><i></i><i></i><i></i><i></i></div>
        <span>{ }</span>
      </div>
    </div>
  </section>
  <section class="chooser" aria-labelledby="choose-grade">
    <h2 id="choose-grade">Choose your grade</h2>
    <div class="grade-grid">
      ${grades.map(grade => `<article class="grade-card grade-${grade.number}">
        <p class="label">Grade ${grade.number}</p>
        <h3>${grade.title}</h3><p>${grade.summary}</p>
        <a class="button" href="${gradePath(grade)}">Open Grade ${grade.number}</a>
      </article>`).join("")}
      <article class="grade-card">
        <p class="label">Grade 9</p>
        <h3>CFDA</h3>
        <p>Computing Foundations for a Digital Age</p>
        <a class="button" href="https://cfda.dmcsemail.org/">Open CFDA</a>
      </article>
    </div>
  </section>`;
}

function gradePage(grade) {
  return breadcrumbs([], "Grade " + grade.number)
    + heading("Grade " + grade.number, grade.title, grade.summary)
    + `<h2>Units</h2><ol class="rows">${grade.units.map((unit, index) => `<li>
      <a href="${unitPath(grade, unit)}"><span class="label">Unit ${index + 1}</span>
        <strong>${unit.title}</strong><span class="meta">${unit.topics.length} lessons</span></a>
    </li>`).join("")}</ol>`;
}

function unitPage(grade, unit) {
  return breadcrumbs([["Grade " + grade.number, gradePath(grade)]], unit.title)
    + heading(`Unit ${grade.units.indexOf(unit) + 1}`, unit.title, unit.summary)
    + `<h2>Lessons</h2><ol class="rows">${unit.topics.map((topic, index) => {
      const status = [topic.assessment, topic.plan ? "" : "Planned"].filter(Boolean).join(" · ");
      return `<li>
      <a href="${unitPath(grade, unit)}/${topicId(topic)}"><span class="label">Lesson ${index + 1}</span>
        <strong>${topicTitle(topic)}</strong>${status ? `<span class="meta">${status}</span>` : ""}</a>
    </li>`;
    }).join("")}</ol>`;
}

function lessonPage(grade, unit, topic) {
  const parents = [["Grade " + grade.number, gradePath(grade)], [unit.title, unitPath(grade, unit)]];
  const title = topicTitle(topic);
  const header = breadcrumbs(parents, title)
    + heading(unit.title, title, topic.question ?? topic.summary);
  if (!topic.plan) {
    return header + '<p class="panel">This lesson is planned. Directions and materials will be added here.</p>';
  }
  const guide = topic.guideKey && guideWebAppUrl
    ? `<p class="guide-link"><a class="button" href="${guideWebAppUrl}?a=${encodeURIComponent(topic.guideKey)}" target="_blank" rel="noopener">Open my activity guide</a></p>`
    : "";
  return header + `${guide}
  ${topic.routeActivity ? routeActivity() : ""}
  <div class="lesson-grid">
    <section class="panel"><h2>Work through the lesson</h2><ol class="steps">
      ${topic.plan.map(([name, instructions]) => `<li><strong>${name}</strong><p>${instructions}</p></li>`).join("")}
    </ol></section>
    <div>
      <section class="panel"><h2>Check your understanding</h2><p>${topic.check}</p>
        <details><summary>${topic.checkName ?? "Show answer"}</summary><p>${topic.answer}</p></details>
      </section>
      <section class="panel"><h2>Before you finish</h2><ul class="finish">${topic.finish.map(item => `<li>${item}</li>`).join("")}</ul></section>
    </div>
  </div><p class="meta">Indiana standards practiced · ${topic.standards.join(", ")}</p>`;
}

function render(moveFocus = false) {
  const hash = location.hash;
  if (hash === "#content" && content.firstElementChild) return;
  const parts = hash.slice(2).split("/");
  const grade = grades.find(item => parts[0] === "grade-" + item.number);
  let unit = grade?.units.find(item => parts[1] === item.id);
  const matchesTopic = item => parts[2] === topicId(item) || parts[2] === item.legacySlug;
  let topic = parts[2] && unit?.topics.find(matchesTopic);
  if (!topic && parts[2] && unit) {
    const matchesMovedTopic = item => item.legacyUnit === parts[1] && matchesTopic(item);
    const destination = grade.units.find(candidate => candidate.topics.some(matchesMovedTopic));
    if (destination) {
      unit = destination;
      topic = unit.topics.find(matchesMovedTopic);
    }
  }
  const title = topic ? topicTitle(topic) : unit?.title ?? (grade ? "Grade " + grade.number : "");
  document.title = title ? title + " | " + homeTitle : homeTitle;

  const unavailable = '<div class="page-heading"><h1>Page unavailable</h1><a href="#/">Return to Computer Science</a></div>';
  if (!hash || hash === "#/" || hash === "#content") content.innerHTML = home();
  else if (!hash.startsWith("#/")) content.innerHTML = unavailable;
  else if (topic && parts.length === 3) content.innerHTML = lessonPage(grade, unit, topic);
  else if (unit && parts.length === 2) content.innerHTML = unitPage(grade, unit);
  else if (grade && parts.length === 1) content.innerHTML = gradePage(grade);
  else content.innerHTML = unavailable;

  const route = content.querySelector(".route-activity");
  if (route) connectRouteActivity(route);

  if (moveFocus) {
    content.focus({ preventScroll: true });
    window.scrollTo(0, 0);
  }
}

render();
window.addEventListener("hashchange", () => render(true));
