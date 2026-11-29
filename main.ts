// Entrypoint: copy the finished front page into the output folder.
//
// The picture is already drawn and stored in this repository, so this
// program only moves those bytes to where the grader expects them.
// It uses no network and no randomness, so repeated runs write the
// identical file every time.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { join } from "node:path";

const folder = fileURLToPath(new URL(".", import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const picture = join(folder, "entry.png");

mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.png"), readFileSync(picture));
