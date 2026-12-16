"""Opens the built site in a headless browser and checks what a BA would see.
    python3 editor/tools/test_site.py      (after publish.py and preview.py; needs playwright)
The pickup sheets are served from reference/pickup-sheets so the test runs without the internet."""
import os, sys, datetime
from playwright.sync_api import sync_playwright
EDITOR = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); REPO = os.path.dirname(EDITOR)
SITE = 'file://' + os.path.join(EDITOR, 'site', 'index.html')
SHOTS = sys.argv[1] if len(sys.argv) > 1 else None
CSV = {'15QWUHNdvsVFJ524wS2F-Bj127xmQGk9LRhwyyAHssxk': 'aalborg-pickups.csv', '1voqYBObakPX0c25Tdsor9Iip5ZZmi0ziNB7Ax4k1bVE': 'copenhagen-pickups.csv'}
fails = 0
def check(ok, msg):
    global fails; fails += not ok; print(('PASS ' if ok else 'FAIL ') + msg)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 420, 'height': 900})
    def sheet(route):
        sid = route.request.url.split('/d/')[1].split('/')[0]
        route.fulfill(status=200, content_type='text/csv', body=open(os.path.join(REPO, 'reference', 'pickup-sheets', CSV[sid])).read())
    pg.route('https://docs.google.com/**', sheet)
    pg.clock.set_fixed_time(datetime.datetime(2026, 12, 16, 10, 0))
    pg.goto(SITE + '#/dk/copenhagen'); pg.wait_for_timeout(400)
    check(pg.locator('details.q').count() == 30, f"Copenhagen page lists 30 answers (got {pg.locator('details.q').count()})")
    check(pg.locator('.miss').count() == 0, 'Copenhagen has no "we don\'t have this answer" boxes')
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'copenhagen.png'))
    pg.goto(SITE + '#/dk/aalborg/pickup-times'); pg.wait_for_timeout(600)
    pg.evaluate("document.getElementById('pickup-times').open=true"); pg.wait_for_timeout(300)
    live = pg.locator('#pickup-times .live').inner_text()
    check('Wednesday 16 Dec, 3:00 PM to 4:00 PM' in live, 'Aalborg pickup answer shows this week from the sheet: ' + live.replace('\n', ' | ')[:90])
    if SHOTS: pg.locator('#pickup-times').screenshot(path=os.path.join(SHOTS, 'aalborg-pickups.png'))
    pg.goto(SITE + '#/dk/copenhagen/pickup-times'); pg.wait_for_timeout(600)
    pg.evaluate("document.getElementById('pickup-times').open=true"); pg.wait_for_timeout(300)
    check('No pickups posted yet' in pg.locator('#pickup-times .live').inner_text(), 'Copenhagen says no pickups posted yet (its sheet stops at 7 December)')
    pg.goto(SITE + '#/us/new-york'); pg.wait_for_timeout(400)
    check(pg.locator('.miss').count() == 16, f"New York shows 16 answers still to write (got {pg.locator('.miss').count()})")
    if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'new-york.png'))
    pg.goto(SITE + '#/dk/odense'); pg.wait_for_timeout(300)
    check(pg.locator('.miss').count() == 1, 'Odense shows its one missing answer (pickup times not set up yet)')
    b.close()
print('all passed' if not fails else f'{fails} failed'); sys.exit(1 if fails else 0)
