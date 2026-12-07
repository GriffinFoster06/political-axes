// Saves one finished quiz (or a results-page feedback note) to Netlify Blobs.
// The app POSTs the JSON body here (see app/src/app.js submit()), and only when the person
// ticked the consent box on the "Before you start" screen.
//
// Checks, in order: POST only; size; JSON object; a valid response id; the expected shape;
// then a rate limit of RATE_PER_HOUR saves per visitor per hour. The limit counts visitors by
// a salted hash of their IP address (salt: RATE_SALT environment variable). The IP address
// itself is never stored, and the counters are deleted after the hour is over.
import { getStore } from "@netlify/blobs";

const MAX_BODY = 400_000;
const RATE_PER_HOUR = 20;
const MAX_ANSWERS = 2000;

async function visitorKey(ip) {
  const salt = (globalThis.Netlify && Netlify.env.get("RATE_SALT")) || "where-you-stand";
  const bytes = new TextEncoder().encode(salt + "|" + (ip || "unknown"));
  const hash = await crypto.subtle.digest("SHA-256", bytes);
  return [...new Uint8Array(hash)].slice(0, 12).map((b) => b.toString(16).padStart(2, "0")).join("");
}

function shapeError(data) {
  if (!data || typeof data !== "object" || Array.isArray(data)) return "Not a JSON object.";
  if (typeof data.rid !== "string" || !/^[A-Z0-9]{6,32}$/.test(data.rid)) return "Missing response id.";
  if (data.feedback) {
    if (data.result_fit_text != null && (typeof data.result_fit_text !== "string" || data.result_fit_text.length > 800)) return "Feedback text too long.";
    return null;
  }
  if (!data.ans || typeof data.ans !== "object" || Array.isArray(data.ans)) return "Missing answers.";
  if (Object.keys(data.ans).length > MAX_ANSWERS) return "Too many answers.";
  return null;
}

async function overLimit(ip) {
  // Strong consistency: Netlify Blobs is eventually consistent by default (updates can take
  // up to 60 seconds to reach every edge), which would let quick repeat saves slip through.
  const store = getStore({ name: "ratelimit", consistency: "strong" });
  const hour = new Date().toISOString().slice(0, 13);
  const key = `${hour}/${await visitorKey(ip)}`;
  const n = Number((await store.get(key)) || 0) + 1;
  await store.set(key, String(n));
  // Clear out counters from earlier hours now and then (about 1 in 50 requests).
  if (Math.random() < 0.02) {
    const { blobs } = await store.list();
    await Promise.all(blobs.filter((b) => b.key.slice(0, 13) < hour).map((b) => store.delete(b.key)));
  }
  return n > RATE_PER_HOUR;
}

export default async (req, context) => {
  if (req.method !== "POST") return new Response("Send responses with POST.", { status: 405 });
  const body = await req.text();
  if (!body || body.length > MAX_BODY) return new Response("Empty or too large.", { status: 413 });
  let data;
  try {
    data = JSON.parse(body);
  } catch {
    return new Response("Not JSON.", { status: 400 });
  }
  const bad = shapeError(data);
  if (bad) return new Response(bad, { status: 400 });
  if (await overLimit(context && context.ip)) return new Response("Too many saves from here; try again later.", { status: 429 });
  const day = new Date().toISOString().slice(0, 10);
  const key = data.feedback
    ? `feedback/${day}/${data.rid}-${Date.now()}`
    : `responses/${day}/${data.rid}`;
  await getStore("quiz").set(key, body);
  return Response.json({ ok: true });
};

export const config = { path: "/api/submit" };
