// Double Dusk — a spot-the-difference game.
// Click either panel (or move the keyboard reticle and press Enter) on a spot
// that differs between the two pictures. Find them all before the bonus clock
// runs dry; wrong guesses cost time, hints cost score.
import { LEVELS, DIFFERENCES, SCENE_W, SCENE_H } from "./levels.js";
import { drawScene } from "./scene-painter.js";
import { playTone } from "./sound.js";

const $ = (id) => document.getElementById(id);
const panels = [$("panel-left"), $("panel-right")];
const ctxs = panels.map((c) => c.getContext("2d"));

const state = {
  levelIndex: 0, found: new Set(), score: 0, streak: 0,
  secondsLeft: 0, hintsLeft: 3, playing: false, won: false,
  reticle: { panel: 1, x: SCENE_W / 2, y: SCENE_H / 2 },
  flash: null, hintRing: null, timerId: null,
};

const level = () => LEVELS[state.levelIndex];
const remaining = () => level().diffs.length - state.found.size;

function startLevel(index, keepScore = false) {
  state.levelIndex = index;
  state.found = new Set();
  state.streak = 0; state.hintsLeft = 3;
  state.secondsLeft = level().timeBonus;
  state.playing = true; state.won = false;
  state.flash = null; state.hintRing = null;
  if (!keepScore) state.score = 0;
  $("level-name").textContent = `Level ${level().id} · ${level().name}`;
  $("level-blurb").textContent = level().blurb;
  document.querySelectorAll(".level-tab").forEach((tab, i) =>
    tab.classList.toggle("active", i === index));
  setMessage("Find every difference between the two pictures.");
  clearInterval(state.timerId);
  state.timerId = setInterval(tick, 1000);
  render();
}

function tick() {
  if (!state.playing || state.won) return;
  state.secondsLeft = Math.max(0, state.secondsLeft - 1);
  renderHud();
}

function setMessage(text) { $("message").textContent = text; }

function guess(x, y) {
  if (!state.playing || state.won) return;
  const hit = level().diffs.find((id) => {
    if (state.found.has(id)) return false;
    const d = DIFFERENCES[id];
    return Math.hypot(x - d.x, y - d.y) <= d.r + 14;
  });
  if (hit) {
    state.found.add(hit);
    state.streak += 1;
    const gained = 100 + state.streak * 20;
    state.score += gained;
    state.flash = { x: DIFFERENCES[hit].x, y: DIFFERENCES[hit].y, good: true, until: Date.now() + 650 };
    playTone(660 + state.streak * 60, 0.14, "sine");
    setMessage(`Found it — ${DIFFERENCES[hit].label.toLowerCase()}. +${gained}`);
    if (remaining() === 0) winLevel();
  } else {
    state.streak = 0;
    state.secondsLeft = Math.max(0, state.secondsLeft - 10);
    state.score = Math.max(0, state.score - 25);
    state.flash = { x, y, good: false, until: Date.now() + 650 };
    playTone(160, 0.18, "triangle");
    setMessage("Not a difference. −10s, −25 points. Look again…");
  }
  render();
  setTimeout(render, 700);
}

function winLevel() {
  state.won = true;
  const bonus = state.secondsLeft * 2;
  state.score += bonus;
  clearInterval(state.timerId);
  playTone(523, 0.16, "sine"); setTimeout(() => playTone(784, 0.22, "sine"), 140);
  const last = state.levelIndex === LEVELS.length - 1;
  setMessage(last
    ? `Harbour mastered! Time bonus +${bonus}. Final score ${state.score}. Press R to play again.`
    : `Level clear! Time bonus +${bonus}. Press N for the next picture.`);
}

function useHint() {
  if (!state.playing || state.won || state.hintsLeft === 0) return;
  const unfound = level().diffs.filter((id) => !state.found.has(id));
  if (!unfound.length) return;
  const d = DIFFERENCES[unfound[0]];
  state.hintsLeft -= 1;
  state.score = Math.max(0, state.score - 50);
  // A generous ring around the area, never the exact spot.
  state.hintRing = { x: d.x + 40, y: d.y - 30, r: 110, until: Date.now() + 2200 };
  playTone(440, 0.12, "sine");
  setMessage(`Hint: look inside the pale ring. (${state.hintsLeft} hints left, −50)`);
  render(); setTimeout(render, 2300);
}

function drawOverlays(ctx, panelIndex) {
  for (const id of state.found) {
    const d = DIFFERENCES[id];
    ctx.strokeStyle = "#37e08b"; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.arc(d.x, d.y, d.r, 0, Math.PI * 2); ctx.stroke();
    ctx.strokeStyle = "rgba(255,255,255,0.85)"; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.arc(d.x, d.y, d.r + 5, 0, Math.PI * 2); ctx.stroke();
  }
  if (state.hintRing && Date.now() < state.hintRing.until) {
    ctx.strokeStyle = "rgba(255,240,180,0.9)"; ctx.lineWidth = 4; ctx.setLineDash([12, 9]);
    ctx.beginPath(); ctx.arc(state.hintRing.x, state.hintRing.y, state.hintRing.r, 0, Math.PI * 2); ctx.stroke();
    ctx.setLineDash([]);
  }
  if (state.flash && Date.now() < state.flash.until) {
    ctx.strokeStyle = state.flash.good ? "#37e08b" : "#ff5a5a"; ctx.lineWidth = 6;
    ctx.beginPath(); ctx.arc(state.flash.x, state.flash.y, 30, 0, Math.PI * 2); ctx.stroke();
  }
  if (state.reticle.panel === panelIndex && document.activeElement === document.body) {
    const { x, y } = state.reticle;
    ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.arc(x, y, 22, 0, Math.PI * 2); ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(x - 32, y); ctx.lineTo(x - 12, y); ctx.moveTo(x + 12, y); ctx.lineTo(x + 32, y);
    ctx.moveTo(x, y - 32); ctx.lineTo(x, y - 12); ctx.moveTo(x, y + 12); ctx.lineTo(x, y + 32);
    ctx.stroke();
  }
  if (state.won) {
    ctx.fillStyle = "rgba(16,22,44,0.45)"; ctx.fillRect(0, 0, SCENE_W, SCENE_H);
    ctx.fillStyle = "#ffffff"; ctx.textAlign = "center";
    ctx.font = "bold 54px Georgia, serif";
    ctx.fillText("All differences found!", SCENE_W / 2, SCENE_H / 2 - 10);
    ctx.font = "26px Georgia, serif";
    ctx.fillText(`Score ${state.score} · press N for next, R to replay`, SCENE_W / 2, SCENE_H / 2 + 38);
  }
}

function renderHud() {
  $("counter").textContent = `${remaining()} of ${level().diffs.length} differences remain`;
  $("found-dots").textContent = level().diffs.map((id) => state.found.has(id) ? "●" : "○").join(" ");
  const m = Math.floor(state.secondsLeft / 60), s = String(state.secondsLeft % 60).padStart(2, "0");
  $("clock").textContent = `⏱ ${m}:${s}`;
  $("clock").classList.toggle("urgent", state.secondsLeft <= 30 && !state.won);
  $("score").textContent = `Score ${state.score}`;
  $("hints").textContent = `Hints ${state.hintsLeft} (H)`;
}

function render() {
  drawScene(ctxs[0], level(), new Set());
  drawScene(ctxs[1], level(), new Set(level().diffs));
  drawOverlays(ctxs[0], 0);
  drawOverlays(ctxs[1], 1);
  renderHud();
}

// Mouse: click either panel.
panels.forEach((canvas, panelIndex) => {
  canvas.addEventListener("click", (ev) => {
    const r = canvas.getBoundingClientRect();
    const x = (ev.clientX - r.left) * SCENE_W / r.width;
    const y = (ev.clientY - r.top) * SCENE_H / r.height;
    state.reticle = { panel: panelIndex, x, y };
    guess(x, y);
  });
});

// Keyboard: arrows/WASD move the reticle, Tab swaps panel, Enter guesses.
document.addEventListener("keydown", (ev) => {
  const step = ev.shiftKey ? 42 : 14;
  const r = state.reticle;
  const move = { ArrowLeft: [-step, 0], ArrowRight: [step, 0], ArrowUp: [0, -step], ArrowDown: [0, step],
                 a: [-step, 0], d: [step, 0], w: [0, -step], s: [0, step] }[ev.key];
  if (move) {
    r.x = Math.min(SCENE_W, Math.max(0, r.x + move[0]));
    r.y = Math.min(SCENE_H, Math.max(0, r.y + move[1]));
    ev.preventDefault(); render();
  } else if (ev.key === "Tab") { r.panel = 1 - r.panel; ev.preventDefault(); render(); }
  else if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); guess(r.x, r.y); }
  else if (ev.key === "h" || ev.key === "H") useHint();
  else if (ev.key === "r" || ev.key === "R") startLevel(state.levelIndex, true);
  else if ((ev.key === "n" || ev.key === "N") && state.won && state.levelIndex < LEVELS.length - 1)
    startLevel(state.levelIndex + 1, true);
  else if (["1", "2", "3"].includes(ev.key)) startLevel(Number(ev.key) - 1, true);
});

$("hint-btn").addEventListener("click", useHint);
$("restart-btn").addEventListener("click", () => startLevel(state.levelIndex, true));
document.querySelectorAll(".level-tab").forEach((tab, i) =>
  tab.addEventListener("click", () => startLevel(i, true)));

// Reproducible demo states for screenshots, e.g. ?demo=level2-partway
const demo = new URLSearchParams(location.search).get("demo");
if (demo === "level2-partway") {
  startLevel(1); state.found = new Set(["sail", "lantern", "fish"]);
  state.score = 420; state.secondsLeft = 187;
  setMessage("Found it — the jumping fish vanished. +160");
  render();
} else if (demo === "level3-hint") {
  startLevel(2); state.found = new Set(["cat", "window", "sail", "lighthouse"]);
  state.score = 610; state.secondsLeft = 96; state.hintsLeft = 2;
  const d = DIFFERENCES.moonCrater;
  state.hintRing = { x: d.x + 40, y: d.y - 30, r: 110, until: Date.now() + 60000 };
  setMessage("Hint: look inside the pale ring. (2 hints left, −50)");
  render();
} else if (demo === "won") {
  startLevel(0); state.found = new Set(level().diffs);
  state.score = 940; state.secondsLeft = 121; state.won = true;
  clearInterval(state.timerId);
  setMessage("Level clear! Time bonus +242. Press N for the next picture.");
  render();
} else if (demo === "cover") {
  startLevel(0);
  state.found = new Set(["sail", "cat"]);
  state.score = 240; state.secondsLeft = 154;
  setMessage("Found it — the pier cat wandered off. +140");
  render();
} else {
  startLevel(0);
}
