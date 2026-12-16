// Cloudflare Pages Function: POST /api/feedback  ("did this help?" and searches that found nothing)
// Stores nothing unless a KV namespace is bound as FEEDBACK. No cookies, no names, no BA ids.
// Search text is cleaned of numbers and email addresses and kept for FEEDBACK_DAYS days (default 90, to agree).
// GET /api/feedback with "Authorization: Bearer <FEEDBACK_TOKEN>" returns the counts for the weekly report.
const TYPES = new Set(['helpful', 'not_helpful', 'no_result']);
const clean = s => String(s || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').replace(/\+?\d[\d ()+-]{4,}\d/g, '[number]').slice(0, 120);

export async function onRequestPost({ request, env }) {
  let d;
  try { d = JSON.parse(await request.text()); } catch { return new Response(null, { status: 400 }); }
  if (!TYPES.has(d.type)) return new Response(null, { status: 400 });
  if (!env.FEEDBACK) return new Response(null, { status: 204 });
  const rec = { t: d.type, cc: clean(d.cc).slice(0, 4), city: clean(d.city).slice(0, 40), id: clean(d.id).slice(0, 60), q: d.type === 'no_result' ? clean(d.query) : '' };
  const days = Number(env.FEEDBACK_DAYS || 90);
  const key = `${rec.t}:${new Date().toISOString().slice(0, 10)}:${crypto.randomUUID()}`;
  await env.FEEDBACK.put(key, '1', { expirationTtl: days * 86400, metadata: rec });
  return new Response(null, { status: 204 });
}

export async function onRequestGet({ request, env }) {
  if (!env.FEEDBACK || !env.FEEDBACK_TOKEN || request.headers.get('authorization') !== `Bearer ${env.FEEDBACK_TOKEN}`)
    return new Response(null, { status: 401 });
  const counts = {}, noResult = {};
  let cursor;
  do {
    const page = await env.FEEDBACK.list({ cursor });
    for (const k of page.keys) {
      const m = k.metadata || {};
      if (m.t === 'no_result') noResult[m.q.toLowerCase()] = (noResult[m.q.toLowerCase()] || 0) + 1;
      else { const id = `${m.cc}/${m.id}`; counts[id] = counts[id] || { helpful: 0, not_helpful: 0 }; counts[id][m.t]++; }
    }
    cursor = page.list_complete ? null : page.cursor;
  } while (cursor);
  return Response.json({ answers: counts, searches_with_no_answer: noResult });
}
