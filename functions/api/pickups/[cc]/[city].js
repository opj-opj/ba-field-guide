// Cloudflare Pages Function: GET /api/pickups/<country>/<city>
// Reads the city's team leader sheet on the server, so the sheet link never reaches the browser.
// The sheet ids come from functions/_sheets.js, written by editor/tools/build_site.py on every build.
import SHEETS from '../../../_sheets.js';

export async function onRequestGet({ params }) {
  const id = SHEETS[`${params.cc}/${params.city}`];
  if (!id) return new Response('No pickup sheet for this city', { status: 404 });
  const url = `https://docs.google.com/spreadsheets/d/${id}/gviz/tq?tqx=out:csv&sheet=Pickups`;
  const r = await fetch(url, { cf: { cacheTtl: 300, cacheEverything: true } });
  if (!r.ok) return new Response('Sheet not readable', { status: 502 });
  return new Response(await r.text(), {
    headers: { 'content-type': 'text/csv; charset=utf-8', 'cache-control': 'public, max-age=300' },
  });
}
