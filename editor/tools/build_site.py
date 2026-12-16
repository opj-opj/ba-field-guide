"""Build the website from the published files.

    python3 editor/tools/publish.py && python3 editor/tools/build_site.py

editor/site/ then holds:
  index.html            the guide: a page for every country and city, each country's blocks in its own order
  published/*.json      what the chat agent and the BA app can read (public content only)
  media/, icons/        pictures, the handing-out video, app icons
  sw.js, manifest       so BAs can install it and use it with a weak signal
  admin/                the editor
And at the repo root, functions/_sheets.js: the team leader sheet ids, for the pickup proxy
(functions/api/pickups). They never reach the browser, unless PUBLIC_SHEET_LINKS=1 (for hosting without functions).

Optional settings (environment variables, for example in Cloudflare Pages):
  CF_ANALYTICS_TOKEN   turns on Cloudflare Web Analytics (no cookies)
  PUBLIC_SHEET_LINKS=1 lets the browser read team leader sheets directly when /api/pickups isn't available
"""
import glob, hashlib, json, os, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ROOT)
PUB = os.path.join(ROOT, 'published')
SRC = os.path.join(ROOT, 'site-src')
SITE = os.path.join(ROOT, 'site')
TEMPLATE = os.path.join(REPO, 'reference', 'draft-website', 'field-guide-website.html')

def read(p): return open(p, encoding='utf-8').read()

def main():
    countries = {os.path.basename(p)[:-5]: json.load(open(p, encoding='utf-8')) for p in sorted(glob.glob(os.path.join(PUB, '*.json')))
                 if os.path.basename(p) not in ('index.json', 'ids.lock.json', 'search.json', 'redirects.json')}
    private = json.load(open(os.path.join(ROOT, 'build', 'private.json'), encoding='utf-8'))
    blocks = json.load(open(os.path.join(ROOT, 'content', 'blocks.json'), encoding='utf-8'))['blocks']
    media_dir = os.path.join(ROOT, 'content', 'media')
    svgs = {}
    for d in countries.values():   # drawings go inline, so they scale and stay sharp
        for c in d['cities'].values():
            for a in c['answers']:
                p = a.get('picture', '')
                if p.endswith('.svg') and p.startswith('/media/') and os.path.exists(os.path.join(media_dir, p[7:])):
                    svgs[p] = read(os.path.join(media_dir, p[7:]))
    G = {'countries': countries, 'search': json.load(open(os.path.join(PUB, 'search.json'))),
         'redirects': json.load(open(os.path.join(PUB, 'redirects.json'))), 'blocks': blocks, 'svgs': svgs}
    if os.environ.get('PUBLIC_SHEET_LINKS') == '1':
        G['sheets'] = private['sheets']
    ref = read(TEMPLATE)
    base_css = ref[ref.index('<style>') + 7:ref.index('</style>')]
    i = ref.index('<svg role="img" aria-label="Oppizi"'); logo = ref[i:ref.index('</svg>', i) + 6]
    tok = os.environ.get('CF_ANALYTICS_TOKEN', '').strip()
    analytics = ("<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='"
                 + json.dumps({'token': tok}) + "'></script>") if tok else ''
    data = json.dumps(G, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    html = read(os.path.join(SRC, 'template.html'))
    for k, v in (('/*BASE_CSS*/', base_css), ('/*BLOCKS_CSS*/', read(os.path.join(SRC, 'blocks.css'))), ('/*LOGO*/', logo),
                 ('/*DATA*/', data), ('/*PICKUPS_JS*/', read(os.path.join(SRC, 'pickups.js'))),
                 ('/*APP_JS*/', read(os.path.join(SRC, 'app.js'))), ('/*ANALYTICS*/', analytics)):
        html = html.replace(k, v)
    if os.path.exists(SITE): shutil.rmtree(SITE)
    os.makedirs(SITE)
    open(os.path.join(SITE, 'index.html'), 'w', encoding='utf-8').write(html)
    version = hashlib.sha1(html.encode()).hexdigest()[:10]
    open(os.path.join(SITE, 'sw.js'), 'w').write(read(os.path.join(SRC, 'sw.js')).replace('/*VERSION*/', version))
    json.dump({'name': 'Oppizi field guide', 'short_name': 'Field guide', 'start_url': '/', 'display': 'standalone',
               'background_color': '#121527', 'theme_color': '#121527',
               'icons': [{'src': '/icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                         {'src': '/icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]},
              open(os.path.join(SITE, 'manifest.webmanifest'), 'w'), indent=1)
    os.makedirs(os.path.join(SITE, 'published'))
    for f in glob.glob(os.path.join(PUB, '*.json')):
        if not f.endswith('ids.lock.json'): shutil.copy(f, os.path.join(SITE, 'published'))
    shutil.copytree(os.path.join(REPO, 'src', 'icons'), os.path.join(SITE, 'icons'))
    shutil.copytree(os.path.join(ROOT, 'admin'), os.path.join(SITE, 'admin'))
    if os.path.exists(media_dir): shutil.copytree(media_dir, os.path.join(SITE, 'media'))
    fn = os.path.join(REPO, 'functions'); os.makedirs(fn, exist_ok=True)
    open(os.path.join(fn, '_sheets.js'), 'w').write('// Written by editor/tools/build_site.py. Not committed.\nexport default '
                                                    + json.dumps(private['sheets'], indent=1) + ';\n')
    n = sum(len(c['answers']) for d in countries.values() for c in d['cities'].values())
    print(f'{n} answers across {sum(len(d["cities"]) for d in countries.values())} cities -> {SITE} ({len(html) // 1024} KB page)')

if __name__ == '__main__':
    main()
