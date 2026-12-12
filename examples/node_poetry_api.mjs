/**
 * Zero-framework Node.js Arabic Poetry REST API powered by Bayt Al-Qaseed Dataset!
 *
 * Run immediately using the included in-repo samples (no download required):
 *   node examples/node_poetry_api.mjs
 *
 * Endpoints:
 *   GET /api/stats             -> Dataset overview
 *   GET /api/random            -> Random classical Arabic poem
 *   GET /api/search?q=الحب      -> Diacritic-insensitive Arabic search
 *   GET /api/eras              -> All 13 literary eras
 */

import http from "node:http";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
import { normalizeArabic } from "../sdk/javascript/bayt_qaseed.mjs";

const __dir = dirname(fileURLToPath(import.meta.url));
const root = join(__dir, "..");

const poems = JSON.parse(readFileSync(join(root, "samples/poems_sample.json"), "utf8"));
const eras = JSON.parse(readFileSync(join(root, "data/taxonomies/eras.json"), "utf8"));

const PORT = Number(process.env.PORT || 3030);

const server = http.createServer((req, res) => {
  const url = new URL(req.url ?? "/", `http://localhost:${PORT}`);
  res.setHeader("Content-Type", "application/json; charset=utf-8");
  res.setHeader("Access-Control-Allow-Origin", "*");

  if (url.pathname === "/api/eras") {
    res.end(JSON.stringify({ count: eras.length, eras }));
    return;
  }

  if (url.pathname === "/api/random") {
    const pick = poems[Math.floor(Math.random() * poems.length)];
    res.end(JSON.stringify(pick));
    return;
  }

  if (url.pathname === "/api/search") {
    const q = normalizeArabic(url.searchParams.get("q") ?? "");
    const hits = q
      ? poems.filter(
          (p) =>
            normalizeArabic(p.title).includes(q) ||
            normalizeArabic(p.poet_name).includes(q) ||
            p.verses.some(
              (v) => normalizeArabic(v.sadr).includes(q) || normalizeArabic(v.ajuz).includes(q)
            )
        )
      : [];
    res.end(JSON.stringify({ query: q, count: hits.length, results: hits.slice(0, 20) }));
    return;
  }

  res.end(
    JSON.stringify({
      name: "Bayt Al-Qaseed Sample API",
      loaded_sample_poems: poems.length,
      endpoints: ["/api/eras", "/api/random", "/api/search?q=الحب"],
    })
  );
});

server.listen(PORT, () => {
  console.log(`Bayt Al-Qaseed API listening on http://localhost:${PORT}`);
});
