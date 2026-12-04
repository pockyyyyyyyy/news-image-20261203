// Deliver the bundled 3 December 2026 front page.
//
// The page itself is drawn by draw_page.py in this same directory; this
// script only checks the finished PNG and places an identical copy in the
// output folder. It runs on the Node standard library alone and fetches
// nothing from the network, so the two grading runs see the same bytes.
import * as fs from "node:fs";
import * as path from "node:path";

const SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const BYTE_LIMIT = 1048576;
const PAGE_SIDE = 1024;
const HEADER_BYTES = 33;

function abort(reason: string): never {
  console.error("entry check failed: " + reason);
  process.exitCode = 1;
  throw new Error(reason);
}

function checkSignature(bytes: Buffer): void {
  if (bytes.length < HEADER_BYTES) abort("entry.png is too short to hold a PNG header");
  if (!SIGNATURE.every((b, i) => bytes[i] === b)) abort("entry.png does not start with the PNG signature");
}

function checkHeader(bytes: Buffer): void {
  if (bytes.toString("ascii", 12, 16) !== "IHDR") abort("entry.png has no IHDR chunk after the signature");
  if (bytes.readUInt32BE(8) !== 13) abort("entry.png IHDR chunk is not 13 bytes long");
}

function checkDimensions(bytes: Buffer): void {
  const w = bytes.readUInt32BE(16);
  const h = bytes.readUInt32BE(20);
  if (w !== PAGE_SIDE || h !== PAGE_SIDE) abort("entry.png is " + w + "x" + h + ", not 1024x1024");
}

function checkSize(bytes: Buffer): void {
  if (bytes.length > BYTE_LIMIT) abort("entry.png is " + bytes.length + " bytes, over the 1048576 limit");
}

function checkEnding(bytes: Buffer): void {
  const tail = bytes.subarray(bytes.length - 12);
  if (tail.readUInt32BE(0) !== 0) abort("entry.png final chunk has a nonzero length");
  if (tail.toString("ascii", 4, 8) !== "IEND") abort("entry.png does not end with an IEND chunk");
}

function validateImage(bytes: Buffer): void {
  checkSignature(bytes);
  checkHeader(bytes);
  checkDimensions(bytes);
  checkSize(bytes);
  checkEnding(bytes);
}

function deliver(): void {
  const pngPath = new URL("./entry.png", import.meta.url).pathname;
  if (!fs.existsSync(pngPath)) abort("entry.png is missing from this directory");
  const bytes = fs.readFileSync(pngPath);
  validateImage(bytes);
  const destDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  fs.mkdirSync(destDir, { recursive: true });
  const destPath = path.join(destDir, "entry.png");
  fs.copyFileSync(pngPath, destPath);
  fs.chmodSync(destPath, 0o644);
  const copied = fs.statSync(destPath).size;
  if (copied !== bytes.length) abort("copied " + copied + " bytes, source is " + bytes.length);
  console.log("Copied " + copied + " bytes to " + destPath);
}

deliver();
