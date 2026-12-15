// Draws the harbour scene. The right panel passes a set of active difference
// ids; each id toggles exactly one painted element, so the two panels are
// identical except where a difference says otherwise.
import { SCENE_W, SCENE_H } from "./levels.js";

const STARS = [
  [40, 40], [96, 84], [170, 34], [238, 66], [300, 28], [368, 52], [438, 30],
  [512, 58], [576, 36], [700, 130], [724, 52], [150, 118], [272, 104],
  [402, 92], [472, 128], [620, 140], [64, 150], [340, 140], [540, 104],
];

function circle(ctx, x, y, r, fill) {
  ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2);
  if (fill) { ctx.fillStyle = fill; ctx.fill(); }
}
function rect(ctx, x, y, w, h, fill) { ctx.fillStyle = fill; ctx.fillRect(x, y, w, h); }
function poly(ctx, pts, fill) {
  ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]);
  for (const [x, y] of pts.slice(1)) ctx.lineTo(x, y);
  ctx.closePath(); ctx.fillStyle = fill; ctx.fill();
}

function drawSky(ctx, pal, diffs) {
  const g = ctx.createLinearGradient(0, 0, 0, 330);
  g.addColorStop(0, pal.skyTop); g.addColorStop(0.55, pal.skyMid); g.addColorStop(1, pal.skyLow);
  rect(ctx, 0, 0, SCENE_W, 340, g);
  for (const [x, y] of STARS) {
    const big = x === 512 && y === 58;
    if (big && diffs.has("bigStar")) continue;
    circle(ctx, x, y, big ? 4.5 : 2, "rgba(255,244,214,0.9)");
    if (big) { // four-point sparkle
      ctx.strokeStyle = "rgba(255,244,214,0.85)"; ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(x - 13, y); ctx.lineTo(x + 13, y);
      ctx.moveTo(x, y - 13); ctx.lineTo(x, y + 13); ctx.stroke();
    }
  }
  // Moon with craters
  circle(ctx, 648, 74, 40, "#f6ead0");
  circle(ctx, 634, 60, 8, "#e3d3ae"); circle(ctx, 664, 92, 6, "#e3d3ae");
  if (diffs.has("moonCrater")) circle(ctx, 652, 72, 11, "#d9c69c");
  // Clouds
  ctx.fillStyle = "rgba(255,235,220,0.35)";
  for (const [x, y, s] of [[210, 84, 1], [470, 150, 0.8], [90, 190, 0.7]]) {
    ctx.beginPath();
    ctx.ellipse(x, y, 58 * s, 15 * s, 0, 0, Math.PI * 2);
    ctx.ellipse(x + 34 * s, y + 5 * s, 42 * s, 12 * s, 0, 0, Math.PI * 2);
    ctx.fill();
  }
  // Birds (one leaves when the difference is active)
  ctx.strokeStyle = "#1d2440"; ctx.lineWidth = 3; ctx.lineCap = "round";
  const birds = diffs.has("birds") ? [[392, 104], [448, 122]] : [[392, 104], [420, 92], [448, 122]];
  for (const [x, y] of birds) {
    ctx.beginPath();
    ctx.moveTo(x - 13, y + 5); ctx.quadraticCurveTo(x - 4, y - 6, x, y + 2);
    ctx.quadraticCurveTo(x + 4, y - 6, x + 13, y + 5); ctx.stroke();
  }
}

function drawHillsAndSea(ctx, pal, diffs) {
  poly(ctx, [[0, 330], [150, 210], [300, 330]], pal.hill);
  poly(ctx, [[210, 330], [400, 190], [590, 330]], pal.hill);
  poly(ctx, [[470, 330], [640, 225], [760, 330]], pal.hill);
  poly(ctx, [[400, 190], [368, 232], [400, 222], [432, 232]], pal.snow);
  poly(ctx, [[150, 210], [126, 242], [150, 234], [174, 242]], pal.snow);
  const g = ctx.createLinearGradient(0, 330, 0, SCENE_H);
  g.addColorStop(0, pal.seaHi); g.addColorStop(1, pal.sea);
  rect(ctx, 0, 330, SCENE_W, SCENE_H - 330, g);
  // Moon glitter + wave strokes
  ctx.strokeStyle = "rgba(246,234,208,0.5)"; ctx.lineWidth = 3; ctx.lineCap = "round";
  for (let i = 0; i < 7; i++) {
    const y = 346 + i * 20, w = 26 + i * 9;
    ctx.beginPath(); ctx.moveTo(648 - w / 2 + (i % 2) * 8, y); ctx.lineTo(648 + w / 2, y); ctx.stroke();
  }
  ctx.strokeStyle = "rgba(255,255,255,0.28)"; ctx.lineWidth = 2.5;
  for (const [x, y, w] of [[60, 368, 44], [150, 428, 52], [420, 380, 48], [520, 452, 56], [90, 478, 60], [330, 486, 46]]) {
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + w, y); ctx.stroke();
  }
  // Jumping fish
  if (!diffs.has("fish")) {
    ctx.save(); ctx.translate(196, 392); ctx.rotate(-0.5);
    ctx.fillStyle = "#f2a65a";
    ctx.beginPath(); ctx.ellipse(0, 0, 22, 10, 0, 0, Math.PI * 2); ctx.fill();
    poly(ctx, [[-20, 0], [-36, -12], [-36, 12]], "#e07b39");
    circle(ctx, 12, -3, 3, "#22304a");
    ctx.restore();
    ctx.strokeStyle = "rgba(255,255,255,0.7)"; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.arc(196, 414, 18, Math.PI * 1.1, Math.PI * 1.9); ctx.stroke();
  }
}

function drawLighthouse(ctx, diffs) {
  poly(ctx, [[40, 360], [86, 300], [170, 300], [205, 360]], "#2c3550"); // cliff
  for (let i = 0; i < 4; i++) rect(ctx, 100, 176 + i * 32, 38, 32, i % 2 ? "#f3ead8" : "#c94f4f");
  poly(ctx, [[94, 176], [119, 148], [144, 176]], "#22304a");
  const lit = !diffs.has("lighthouse");
  rect(ctx, 108, 152, 22, 24, lit ? "#ffd76a" : "#3a4358");
  if (lit) {
    const g = ctx.createLinearGradient(130, 164, 330, 164);
    g.addColorStop(0, "rgba(255,215,106,0.55)"); g.addColorStop(1, "rgba(255,215,106,0)");
    poly(ctx, [[130, 152], [340, 118], [340, 216], [130, 176]], g);
    circle(ctx, 119, 164, 17, "rgba(255,215,106,0.35)");
  }
  rect(ctx, 112, 262, 14, 26, "#22304a"); // door
}

function drawBoat(ctx, x, y, s, sailColour, hull) {
  poly(ctx, [[x - 52 * s, y], [x + 52 * s, y], [x + 36 * s, y + 24 * s], [x - 36 * s, y + 24 * s]], hull);
  rect(ctx, x - 2 * s, y - 96 * s, 4 * s, 96 * s, "#4a3428");
  poly(ctx, [[x + 5 * s, y - 94 * s], [x + 5 * s, y - 8 * s], [x + 48 * s, y - 8 * s]], sailColour);
  poly(ctx, [[x - 5 * s, y - 80 * s], [x - 5 * s, y - 8 * s], [x - 38 * s, y - 8 * s]], "#f3ead8");
}

function drawHouses(ctx, diffs) {
  const houses = [
    { x: 520, w: 84, h: 92, wall: "#e8d8b8", roof: "#8e4a3a" },
    { x: 612, w: 76, h: 116, wall: "#d9c6e8", roof: "#4a5a8e" },
    { x: 694, w: 62, h: 80, wall: "#cfe3d0", roof: "#3f6b54" },
  ];
  for (const hs of houses) {
    const top = 444 - hs.h;
    rect(ctx, hs.x, top, hs.w, hs.h, hs.wall);
    poly(ctx, [[hs.x - 8, top], [hs.x + hs.w / 2, top - 34], [hs.x + hs.w + 8, top]], hs.roof);
    for (let r = 0; r < 2; r++) for (let c = 0; c < 2; c++) {
      const wx = hs.x + 14 + c * (hs.w - 40), wy = top + 18 + r * 40;
      const dark = diffs.has("window") && hs.x === 612 && r === 1 && c === 0;
      rect(ctx, wx, wy, 18, 24, dark ? "#2c3550" : "#ffd76a");
      ctx.strokeStyle = "#5a4a3a"; ctx.lineWidth = 2; ctx.strokeRect(wx, wy, 18, 24);
    }
  }
  // Rooftop flag on the first house
  rect(ctx, 558, 300, 4, 30, "#4a3428");
  if (diffs.has("flag")) poly(ctx, [[562, 300], [562, 318], [592, 309]], "#2a9d8f");
  else poly(ctx, [[562, 300], [562, 318], [592, 309]], "#e4572e");
  // Market stall with striped awning
  rect(ctx, 470, 444, 92, 44, "#7a5230");
  for (let i = 0; i < 6; i++) {
    const plain = diffs.has("awning") && i === 3;
    rect(ctx, 462 + i * 19, 408, 19, 30, plain || i % 2 ? "#f3ead8" : "#c94f4f");
  }
  circle(ctx, 492, 458, 9, "#f2a65a"); circle(ctx, 516, 458, 9, "#e4572e"); circle(ctx, 540, 458, 9, "#8ecae6");
}

function drawPier(ctx, diffs) {
  rect(ctx, 120, 470, 470, 14, "#6b4a2f");
  for (let x = 140; x < 580; x += 56) rect(ctx, x, 484, 10, 36, "#54381f");
  for (let x = 132; x < 580; x += 28) rect(ctx, x, 470, 3, 14, "rgba(0,0,0,0.18)");
  // Lantern posts along the pier; one lantern can go missing
  for (const x of [158, 238, 318, 398, 478]) {
    rect(ctx, x - 2, 428, 5, 42, "#33415e");
    if (x === 238 && diffs.has("lantern")) continue;
    circle(ctx, x, 420, 13, "rgba(255,183,71,0.35)");
    circle(ctx, x, 420, 8, "#ffb347");
  }
  // Crates and a barrel
  rect(ctx, 356, 440, 30, 30, "#a9743f"); rect(ctx, 386, 448, 24, 22, "#8e5f33");
  ctx.strokeStyle = "#6b4a2f"; ctx.lineWidth = 2; ctx.strokeRect(356, 440, 30, 30);
  ctx.fillStyle = "#7a4a3a";
  ctx.beginPath(); ctx.ellipse(428, 454, 13, 17, 0, 0, Math.PI * 2); ctx.fill();
  // The pier cat, sitting and judging everyone
  if (!diffs.has("cat")) {
    ctx.fillStyle = "#22304a";
    ctx.beginPath(); ctx.ellipse(452, 456, 15, 13, 0, 0, Math.PI * 2); ctx.fill();
    circle(ctx, 452, 438, 11, "#22304a");
    poly(ctx, [[443, 432], [445, 420], [451, 429]], "#22304a");
    poly(ctx, [[461, 432], [459, 420], [453, 429]], "#22304a");
    circle(ctx, 448, 438, 2, "#ffd76a"); circle(ctx, 457, 438, 2, "#ffd76a");
    ctx.strokeStyle = "#22304a"; ctx.lineWidth = 5; ctx.lineCap = "round";
    ctx.beginPath(); ctx.moveTo(465, 464); ctx.quadraticCurveTo(484, 458, 480, 440); ctx.stroke();
  }
  // Signpost; its arrow can flip
  rect(ctx, 686, 424, 7, 62, "#54381f");
  const dir = diffs.has("sign") ? -1 : 1;
  poly(ctx, [[666, 424], [666 + 44 * dir, 424], [666 + 58 * dir, 436], [666 + 44 * dir, 448], [666, 448]], "#e8d8b8");
  ctx.fillStyle = "#54381f"; ctx.font = "bold 15px Georgia, serif";
  ctx.textAlign = "center"; ctx.fillText("PIER", dir > 0 ? 689 : 637, 442);
  // Pine trees on the right shore
  for (const [x, s] of [[500, 1], [742, 1.2]]) {
    rect(ctx, x - 4, 452, 8, 26, "#4a3428");
    poly(ctx, [[x - 24 * s, 456], [x, 396 * s + 20], [x + 24 * s, 456]], "#2f5d46");
    poly(ctx, [[x - 18 * s, 424], [x, 380 * s + 24], [x + 18 * s, 424]], "#386b50");
  }
}

export function drawScene(ctx, level, diffs) {
  ctx.clearRect(0, 0, SCENE_W, SCENE_H);
  drawSky(ctx, level.palette, diffs);
  drawHillsAndSea(ctx, level.palette, diffs);
  drawLighthouse(ctx, diffs);
  drawBoat(ctx, 330, 372, 1, diffs.has("sail") ? "#2a9d8f" : "#e4572e", "#5a3a2a");
  drawBoat(ctx, 140, 404, 0.62, "#f3ead8", "#33415e");
  drawHouses(ctx, diffs);
  drawPier(ctx, diffs);
}
