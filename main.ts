// The World in One Day — make.fun news-image-20261204 entry (Node 22, stdlib only).
// The front page for Friday 4 December 2026 sits beside this file as entry.png.
// This program copies it to the grader's output folder and warns on stderr
// if the picture is past the gate's size limits.

import { copyFileSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const here = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
copyFileSync(here, join(outDir, "entry.png"));

const LIMIT_BYTES = 1048576;
const LIMIT_W = 1024;
const LIMIT_H = 1024;
const nBytes = statSync(here).size;
const headBytes = readFileSync(here).subarray(0, 65536);
const dims = readDims(headBytes);
if (nBytes > LIMIT_BYTES) console.error(`entry.png is ${nBytes} bytes (max ${LIMIT_BYTES})`);
if (dims === null) console.error("entry.png is neither a PNG nor a JPEG");
else if (dims.w > LIMIT_W || dims.h > LIMIT_H)
  console.error(`entry.png is ${dims.w}x${dims.h} pixels (max ${LIMIT_W}x${LIMIT_H})`);

/** Width and height from a PNG IHDR chunk or the first JPEG frame header. */
function readDims(b: Uint8Array): { w: number; h: number } | null {
  const be16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const be32 = (at: number): number =>
    ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length >= 24 && pngSig.every((v, i) => b[i] === v) &&
      String.fromCharCode(...b.subarray(12, 16)) === "IHDR")
    return { w: be32(16), h: be32(20) };
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let p = 2;
  while (p + 9 <= b.length && b[p] === 0xff) {
    const marker = b[p + 1]!;
    if (marker === 0xff) p += 1;
    else if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) p += 2;
    else if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc)
      return { w: be16(p + 7), h: be16(p + 5) };
    else if (marker === 0xd9 || marker === 0xda) return null;
    else p += 2 + be16(p + 2);
  }
  return null;
}
