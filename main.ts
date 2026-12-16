import { readdirSync, readFileSync, writeFileSync } from 'fs';

const name = readdirSync('/input')[0];
const text = readFileSync('/input/' + name, 'latin1');
const words = text.match(/[a-z]+/g);
const counts = new Map();
if (words) {
  for (let i = 0; i < words.length; i++) {
    const w = words[i];
    counts.set(w, (counts.get(w) || 0) + 1);
  }
}
// Keep only the top 10: count desc, then word asc.
const top = [];
for (const [w, c] of counts) {
  if (top.length === 10) {
    const last = top[9];
    if (c < last[1] || (c === last[1] && w > last[0])) continue;
  }
  let i = top.length;
  while (i > 0 && (top[i - 1][1] < c || (top[i - 1][1] === c && top[i - 1][0] > w))) i--;
  top.splice(i, 0, [w, c]);
  if (top.length > 10) top.pop();
}
writeFileSync('/output/' + name.slice(0, -3) + '.out',
  top.map(e => e[0] + ' ' + e[1]).join('\n') + (top.length ? '\n' : ''));
