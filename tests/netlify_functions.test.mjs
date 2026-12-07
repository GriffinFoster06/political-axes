// Tests the Netlify functions with an in-memory stand-in for Netlify Blobs.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, writeFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const MOCK = `const __mem = globalThis.__mem || (globalThis.__mem = new Map());
const getStore = (opts) => {
  const name = typeof opts === "string" ? opts : opts.name;
  const m = __mem.get(name) || (__mem.set(name, new Map()), __mem.get(name));
  return { set: async (k, v) => m.set(k, v), get: async (k) => m.get(k), delete: async (k) => m.delete(k),
    list: async ({ prefix = "" } = {}) => ({ blobs: [...m.keys()].filter(k => k.startsWith(prefix)).map(key => ({ key })) }) };
};`;
const dir = mkdtempSync(join(tmpdir(), "fn-"));
for (const f of ["submit.mjs", "export.mjs"]) {
  const src = readFileSync(new URL(`../netlify/functions/${f}`, import.meta.url), "utf8");
  writeFileSync(join(dir, f), src.replace('import { getStore } from "@netlify/blobs";', MOCK));
}
globalThis.Netlify = { env: { get: (k) => (k === "EXPORT_KEY" ? "secret-key" : undefined) } };
const submit = (await import(join(dir, "submit.mjs"))).default;
const exp = (await import(join(dir, "export.mjs"))).default;
let ipN = 0;
const post = (b, ip = "10.0.0." + (++ipN)) => submit(new Request("https://x/api/submit", { method: "POST", body: b }), { ip });
const get = (q = "", key = "secret-key") => exp(new Request("https://x/api/export" + q, key ? { headers: { authorization: "Bearer " + key } } : {}));

test("stores responses and feedback separately, rejects bad input", async () => {
  assert.equal((await post(JSON.stringify({ rid: "ABCDEFGH1234", ans: { a: { c: 1 } } }))).status, 200);
  assert.equal((await post(JSON.stringify({ rid: "ABCDEFGH1234", feedback: true }))).status, 200);
  assert.equal((await post("nope")).status, 400);
  assert.equal((await post(JSON.stringify({ rid: "bad id!" }))).status, 400);
  assert.equal((await post(JSON.stringify({ rid: "ABCDEFGH1234" }))).status, 400, "a response needs answers");
  assert.equal((await post(JSON.stringify([1, 2]))).status, 400);
  assert.equal((await post(JSON.stringify({ rid: "ABCDEFGH1234", feedback: true, result_fit_text: "x".repeat(900) }))).status, 400);
  assert.equal((await submit(new Request("https://x/api/submit"))).status, 405);
});

test("rate limit: about 20 saves per visitor per hour, counted without storing the IP", async () => {
  const body = JSON.stringify({ rid: "RATELIMIT01", ans: { a: { c: 0 } } });
  for (let i = 0; i < 20; i++) assert.equal((await post(body, "203.0.113.9")).status, 200);
  assert.equal((await post(body, "203.0.113.9")).status, 429);
  assert.equal((await post(body, "203.0.113.10")).status, 200, "other visitors are unaffected");
  const keys = [...globalThis.__mem.get("ratelimit").keys()].join(" ");
  assert.ok(!keys.includes("203.0.113"), "IP addresses are never stored");
});

test("export needs the key in a header and returns JSON lines", async () => {
  assert.equal((await get("", "wrong")).status, 403);
  assert.equal((await get("", null)).status, 403);
  assert.equal((await exp(new Request("https://x/api/export?key=secret-key"))).status, 403, "keys in the URL are refused");
  const lines = (await (await get()).text()).trim().split("\n").map((l) => JSON.parse(l));
  assert.ok(lines.some((l) => l.rid === "ABCDEFGH1234"));
  const fb = (await (await get("?what=feedback")).text()).trim();
  assert.ok(JSON.parse(fb.split("\n")[0]).feedback);
});

test("export pages through large stores with a cursor", async () => {
  for (let i = 0; i < 7; i++) await post(JSON.stringify({ rid: "PAGE" + String(i).padStart(4, "0"), ans: { a: { c: 1 } } }));
  const seen = new Set();
  let cursor = "", pages = 0;
  for (;;) {
    const res = await get("?limit=3" + (cursor ? "&cursor=" + encodeURIComponent(cursor) : ""));
    (await res.text()).trim().split("\n").filter(Boolean).forEach((l) => seen.add(JSON.parse(l).rid));
    pages++;
    cursor = res.headers.get("x-next-cursor");
    if (!cursor) break;
  }
  assert.ok(pages >= 3);
  for (let i = 0; i < 7; i++) assert.ok(seen.has("PAGE" + String(i).padStart(4, "0")));
});
