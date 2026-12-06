// Downloads saved responses as JSON Lines, for scripts/pilot_responses.py.
// Protected by the EXPORT_KEY environment variable (set it in Netlify: Site configuration -> Environment variables).
// Send the key in a header, not the URL, so it never lands in logs or browser history:
//   curl -H "Authorization: Bearer YOUR_KEY" https://YOUR-SITE.netlify.app/api/export > responses.jsonl
//   curl -H "Authorization: Bearer YOUR_KEY" "https://YOUR-SITE.netlify.app/api/export?what=feedback" > feedback.jsonl
// Large stores come back in pages of up to `limit` responses (default 500). When more remain,
// the response carries an `x-next-cursor` header: repeat the request with ?cursor=THAT_VALUE.
import { getStore } from "@netlify/blobs";

const PAGE = 500;
const PARALLEL = 25;

function authorized(req, secret) {
  if (!secret) return false;
  const h = req.headers.get("authorization") || "";
  const given = h.startsWith("Bearer ") ? h.slice(7) : req.headers.get("x-export-key") || "";
  if (given.length !== secret.length) return false;
  let diff = 0;
  for (let i = 0; i < secret.length; i++) diff |= given.charCodeAt(i) ^ secret.charCodeAt(i);
  return diff === 0;
}

export default async (req) => {
  const url = new URL(req.url);
  if (!authorized(req, Netlify.env.get("EXPORT_KEY"))) return new Response("Not allowed.", { status: 403 });
  const prefix = url.searchParams.get("what") === "feedback" ? "feedback/" : "responses/";
  const limit = Math.max(1, Math.min(PAGE, Number(url.searchParams.get("limit")) || PAGE));
  const cursor = url.searchParams.get("cursor") || "";
  const store = getStore("quiz");
  const { blobs } = await store.list({ prefix });
  const keys = blobs.map((b) => b.key).filter((k) => k > cursor).sort();
  const page = keys.slice(0, limit);
  const lines = [];
  for (let i = 0; i < page.length; i += PARALLEL) {
    const vals = await Promise.all(page.slice(i, i + PARALLEL).map((k) => store.get(k)));
    vals.forEach((v) => { if (v) lines.push(v); });
  }
  const headers = {
    "content-type": "application/x-ndjson; charset=utf-8",
    "content-disposition": `attachment; filename="${prefix.slice(0, -1)}.jsonl"`,
    "cache-control": "no-store",
  };
  if (keys.length > page.length) headers["x-next-cursor"] = page[page.length - 1];
  return new Response(lines.join("\n") + (lines.length ? "\n" : ""), { headers });
};

export const config = { path: "/api/export" };
