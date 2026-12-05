"use strict";

const routeColumns = "ABCDE";
const routeChallenges = [
  { name: "Original guide route", start: { column: 0, row: 5 }, goal: "E2", blocked: ["B4"] },
  { name: "Practice 1 — Turn the corner", start: { column: 1, row: 5 }, goal: "D3", blocked: ["C4"] },
  { name: "Practice 2 — Find a detour", start: { column: 0, row: 3 }, goal: "E3", blocked: ["B2", "B3", "B4"] },
  { name: "Practice 3 — Through the gap", start: { column: 4, row: 5 }, goal: "A1", blocked: ["B3", "C3", "D3", "E3", "C2"] }
];
const routeMoves = { UP: [0, -1], DOWN: [0, 1], LEFT: [-1, 0], RIGHT: [1, 0] };
const routeSquare = ({ column, row }) => routeColumns[column] + row;

function traceRoute(commands, challenge = routeChallenges[0]) {
  let position = challenge.start;
  const squares = [routeSquare(position)];
  for (const [index, command] of commands.entries()) {
    const [across, down] = routeMoves[command];
    const next = { column: position.column + across, row: position.row + down };
    const step = `Step ${index + 1} (${command})`;
    if (next.column < 0 || next.column >= routeColumns.length || next.row < 1 || next.row > 5) {
      return { squares, message: `${step} would leave the grid. Robot stopped at ${routeSquare(position)}.` };
    }
    if (challenge.blocked.includes(routeSquare(next))) {
      return { squares, message: `${step} would enter blocked square ${routeSquare(next)}. Robot stopped at ${routeSquare(position)}.` };
    }
    position = next;
    squares.push(routeSquare(position));
  }
  const end = routeSquare(position);
  return { squares, message: end === challenge.goal ? `Goal reached at ${end}!` : `Route ended at ${end}. The goal is ${challenge.goal}.` };
}

function routeBoard(challenge) {
  const rows = Array.from({ length: 5 }, (_, index) => {
    const row = index + 1;
    const cells = [...routeColumns].map(column => {
      const id = column + row;
      const label = id === challenge.goal ? "Goal" : challenge.blocked.includes(id) ? "Blocked" : id === routeSquare(challenge.start) ? "Start" : "";
      return `<td data-square="${id}" data-label="${label}">${label}</td>`;
    });
    return `<tr><th scope="row">${row}</th>${cells.join("")}</tr>`;
  });
  return `<table class="route-board" aria-label="Robot route grid">
    <thead><tr><td></td>${[...routeColumns].map(c => `<th scope="col">${c}</th>`).join("")}</tr></thead>
    <tbody>${rows.join("")}</tbody>
  </table>`;
}

function routeActivity() {
  return `<div class="route-activity" aria-labelledby="route-heading">
    <h3 id="route-heading">Test Your Route</h3>
    <p>Your guide tells you when to use this. Type your commands, run the route and copy the result message into your guide.</p>
    <label for="route-challenge">Choose a route</label>
    <select id="route-challenge">
      ${routeChallenges.map((challenge, index) => `<option value="${index}">${challenge.name}</option>`).join("")}
    </select>
    <p class="route-goal"></p>
    <div class="route-layout">
      <div class="route-grid"></div>
      <form class="route-form">
        <label for="route-commands"><strong>Your commands</strong></label>
        <p id="route-help">Use UP, DOWN, LEFT, and RIGHT. Separate commands with spaces, commas, or a new line.</p>
        <textarea id="route-commands" rows="4" maxlength="500" aria-describedby="route-help" spellcheck="false"></textarea>
        <div class="route-buttons">
          <button class="btn" type="submit">Run route</button>
          <button class="btn ghost route-reset" type="button">Reset robot</button>
        </div>
        <p class="route-status" role="status">Robot at A5.</p>
      </form>
    </div>
  </div>`;
}

function connectRouteActivity(panel) {
  const form = panel.querySelector("form");
  const input = panel.querySelector("textarea");
  const run = form.querySelector('[type="submit"]');
  const status = panel.querySelector(".route-status");
  const selector = panel.querySelector("select");
  const grid = panel.querySelector(".route-grid");
  let challenge;
  let cells;
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let timer;

  function showSquare(square, started = false) {
    const old = panel.querySelector(".route-robot");
    if (old) {
      old.classList.remove("route-robot");
      old.textContent = old.dataset.label;
    }
    const cell = cells.get(square);
    cell.classList.add("route-robot");
    if (started) cell.classList.add("route-visited");
    cell.textContent = "Robot";
  }

  function reset() {
    clearTimeout(timer);
    for (const cell of cells.values()) cell.classList.remove("route-visited");
    showSquare(routeSquare(challenge.start));
    status.textContent = `Robot at ${routeSquare(challenge.start)}.`;
    run.disabled = false;
  }

  form.addEventListener("submit", event => {
    event.preventDefault();
    reset();
    const commands = input.value.toUpperCase().split(/[\s,]+/).filter(Boolean);
    const badIndex = commands.findIndex(command => !Object.hasOwn(routeMoves, command));
    if (!commands.length || badIndex !== -1) {
      status.textContent = commands.length ? `Command ${badIndex + 1} is unknown. Use UP, DOWN, LEFT, or RIGHT.` : "Enter at least one command.";
      input.focus();
      return;
    }

    const { squares, message } = traceRoute(commands, challenge);
    let index = 0;
    run.disabled = true;
    status.textContent = `Running from ${routeSquare(challenge.start)}…`;
    function advance() {
      if (!panel.isConnected) return;
      showSquare(squares[index++], true);
      if (index < squares.length && !reducedMotion) {
        timer = setTimeout(advance, 350);
      } else {
        for (; index < squares.length; index++) showSquare(squares[index], true);
        status.textContent = message;
        run.disabled = false;
      }
    }
    advance();
  });

  form.querySelector(".route-reset").addEventListener("click", reset);
  function loadChallenge() {
    challenge = routeChallenges[Number(selector.value)];
    grid.innerHTML = routeBoard(challenge);
    cells = new Map([...grid.querySelectorAll("[data-square]")].map(cell => [cell.dataset.square, cell]));
    panel.querySelector(".route-goal").textContent =
      `Start at ${routeSquare(challenge.start)}, finish at ${challenge.goal}, and avoid the blocked squares.`;
    input.value = "";
    reset();
  }

  selector.addEventListener("change", loadChallenge);
  loadChallenge();
}

// Interactive tools a lesson can show with extra: '<name>' (see grades/g6.js).
const EXTRAS = {
  route: { html: routeActivity, connect: root => connectRouteActivity(root.querySelector(".route-activity")) }
};
