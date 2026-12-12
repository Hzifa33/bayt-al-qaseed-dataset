/**
 * Bayt Al-Qaseed Zero-Dependency JavaScript / Node.js ESM SDK.
 *
 * Includes:
 *  - Lossless `arabic1b` binary decoder (`unpackArabic`, `decodeBio`)
 *  - Arabic diacritic & hamza normalizer (`normalizeArabic`)
 *  - Canonical verse splitter (`parseVerses`)
 *  - Async streaming JSONL reader (`streamJsonl`)
 */

import { createReadStream } from "node:fs";
import { createInterface } from "node:readline";
import { inflateSync } from "node:zlib";

const textDecoder = new TextDecoder("utf-8");

const DIACRITICS_RE =
  /[\u0610-\u061A\u061C\u064B-\u065F\u0670\u06D6-\u06ED\u0640\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF]/g;
const NON_ARABIC_RE = /[^\u0621-\u064A0-9\s]+/g;
const MULTI_SPACE_RE = /\s+/g;

const NORM_MAP = {
  أ: "ا",
  إ: "ا",
  آ: "ا",
  ٱ: "ا",
  ى: "ي",
  ی: "ي",
  ة: "ه",
  ک: "ك",
  "ﻵ": "لا",
  "ﻶ": "لا",
  "ﻷ": "لا",
  "ﻸ": "لا",
  "ﻹ": "لا",
  "ﻺ": "لا",
  "ﻻ": "لا",
  "ﻼ": "لا",
};

/**
 * Normalizes Arabic text for diacritic-insensitive search (100% compatible with FTS5 index).
 * @param {string} text
 * @returns {string}
 */
export function normalizeArabic(text) {
  if (!text) return "";
  let out = text.replace(DIACRITICS_RE, "");
  out = out.replace(/[أإآٱىیةکﻵﻶﻷﻸﻹﻺﻻﻼ]/g, (ch) => NORM_MAP[ch] ?? ch);
  return out.replace(NON_ARABIC_RE, " ").replace(MULTI_SPACE_RE, " ").trim();
}

/**
 * Decodes Bayt Al-Qaseed lossless 1-byte Arabic (`arabic1b`) buffer to UTF-8 string.
 * @param {Uint8Array} data
 * @param {number} [offset=0]
 * @param {number} [length]
 * @returns {string}
 */
export function unpackArabic(data, offset = 0, length) {
  const end = length == null ? data.length : offset + length;
  if (offset < 0 || end > data.length || offset >= end) return "";
  const parts = [];
  let i = offset;
  while (i < end) {
    const b = data[i];
    if (b < 0x7f) {
      parts.push(String.fromCharCode(b));
      i++;
    } else if (b >= 0x80) {
      parts.push(String.fromCharCode(0x0600 + (b & 0x7f)));
      i++;
    } else {
      if (i + 1 >= end) break;
      const ln = data[i + 1];
      const sliceEnd = Math.min(i + 2 + ln, end);
      parts.push(textDecoder.decode(data.subarray(i + 2, sliceEnd)));
      i = sliceEnd;
    }
  }
  return parts.join("");
}

/**
 * Decodes a zlib-compressed `poets.bio_z` BLOB from the compact SQLite edition.
 * @param {Uint8Array | null | undefined} blob
 * @returns {string}
 */
export function decodeBio(blob) {
  if (!blob || blob.length === 0) return "";
  const inflated = inflateSync(blob);
  return unpackArabic(inflated);
}

/**
 * Parses canonical tab/newline poem text into an array of `{ sadr, ajuz }` verses.
 * @param {string} body
 * @returns {Array<{ sadr: string, ajuz: string }>}
 */
export function parseVerses(body) {
  if (!body) return [];
  const verses = [];
  for (const line of body.split("\n")) {
    if (!line.trim()) continue;
    const tab = line.indexOf("\t");
    if (tab === -1) {
      verses.push({ sadr: line.trim(), ajuz: "" });
    } else {
      verses.push({
        sadr: line.slice(0, tab).trim(),
        ajuz: line.slice(tab + 1).trim(),
      });
    }
  }
  return verses;
}

/**
 * Async generator that streams a `.jsonl` file record-by-record with constant RAM.
 * @param {string} filePath
 */
export async function* streamJsonl(filePath) {
  const rl = createInterface({
    input: createReadStream(filePath, { encoding: "utf8" }),
    crlfDelay: Infinity,
  });
  for await (const line of rl) {
    const trimmed = line.trim();
    if (trimmed) yield JSON.parse(trimmed);
  }
}
