// news-image-20261127 entry: the program writes the day's front page to /output/entry.png.
// The image (entry.png, beside this file) was researched and rendered by the agent during
// the build session (see render.py); the sandbox has no network, so the program copies
// the finished page. Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
// /output:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

copyFileSync(new URL('./entry.png', import.meta.url), join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png'));
