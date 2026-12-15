import { readdirSync, readFileSync, writeFileSync } from 'fs';

const name = readdirSync('/input')[0];
const rows = JSON.parse(readFileSync('/input/' + name, 'utf8'));

const colIndex = new Map(); // column name -> temporary index
const flatRows = new Array(rows.length);

for (let r = 0; r < rows.length; r++) {
  const cells = [];
  // Iterative flattening with an explicit stack: [object, prefix]
  const stack = [[rows[r], '']];
  while (stack.length) {
    const [obj, prefix] = stack.pop();
    for (const key of Object.keys(obj)) {
      const col = prefix ? prefix + '.' + key : key;
      const v = obj[key];
      if (v !== null && typeof v === 'object' && !Array.isArray(v)) {
        stack.push([v, col]);
      } else {
        let idx = colIndex.get(col);
        if (idx === undefined) {
          idx = colIndex.size;
          colIndex.set(col, idx);
        }
        let s;
        if (v === null) s = '';
        else if (typeof v === 'string') s = v;
        else if (typeof v === 'object') s = JSON.stringify(v); // array
        else s = String(v); // number (same form as JSON.stringify) or boolean
        cells.push(idx, s);
      }
    }
  }
  flatRows[r] = cells;
}

const cols = [...colIndex.keys()].sort();
const remap = new Array(cols.length);
for (let i = 0; i < cols.length; i++) remap[colIndex.get(cols[i])] = i;

const esc = s => /[",\n\r]/.test(s) ? '"' + s.replace(/"/g, '""') + '"' : s;

const lines = new Array(rows.length + 1);
lines[0] = cols.map(esc).join(',');
const width = cols.length;
for (let r = 0; r < rows.length; r++) {
  const out = new Array(width).fill('');
  const cells = flatRows[r];
  for (let i = 0; i < cells.length; i += 2) out[remap[cells[i]]] = esc(cells[i + 1]);
  lines[r + 1] = out.join(',');
}
writeFileSync('/output/' + name.slice(0, -3) + '.out', lines.join('\n') + '\n');
