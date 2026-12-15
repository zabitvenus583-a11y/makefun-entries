// Hand-in program (Node 22): copies game/ and screenshots/ to the output
// directory and writes dossier.json with buildDossier from the kit's
// vendor/makefun-game.ts (copied unchanged from the kit before submitting).
import { cp, mkdir, writeFile, access } from "node:fs/promises";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { buildDossier } from "./vendor/makefun-game.ts";

const root = dirname(fileURLToPath(import.meta.url));
const out = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const gameDir = join(root, "game");
const screenshotsDir = join(root, "screenshots");

await mkdir(out, { recursive: true });
await cp(gameDir, join(out, "game"), { recursive: true });
await cp(screenshotsDir, join(out, "screenshots"), { recursive: true });

// buildDossier is the kit library's function; accept the shapes its starter
// has used (paths, an options object, or the output directory) and write
// whatever it returns as dossier.json, unless it wrote the file itself.
const attempts = [
  () => buildDossier(gameDir, screenshotsDir),
  () => buildDossier({ gameDir, screenshotsDir }),
  () => buildDossier(join(out, "game"), join(out, "screenshots")),
  () => buildDossier(out),
  () => buildDossier({ game: gameDir, screenshots: screenshotsDir, outDir: out }),
];
let lastError;
for (const attempt of attempts) {
  try {
    const result = await attempt();
    if (typeof result === "string") await writeFile(join(out, "dossier.json"), result);
    else if (result && typeof result === "object")
      await writeFile(join(out, "dossier.json"), JSON.stringify(result));
    else await access(join(out, "dossier.json")); // library wrote it itself
    lastError = null;
    break;
  } catch (err) {
    lastError = err;
  }
}
if (lastError) throw lastError;
console.log(`Wrote game/, screenshots/ and dossier.json to ${out}`);
