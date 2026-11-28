// Entry program for the news-image-20261127 bounty.
//
// The deliverable image is entry.png in this repository: a front page that
// sums up the world news of Friday 27 November 2026. It was researched and
// drawn during the build session (draw_page.py holds the drawing code).
// The grading sandbox has no network, so at run time this program simply
// places the finished page at /output/entry.png. When run locally, set
// MAKEFUN_OUTPUT_DIR to choose the destination folder instead.
import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
