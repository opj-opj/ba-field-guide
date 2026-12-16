"""Opens the built site in a headless browser and checks what a BA would see.
    python3 editor/tools/publish.py && python3 editor/tools/build_site.py && python3 editor/tools/test_site.py [screenshot folder]
Pickup sheets are served from reference/pickup-sheets, so the test runs without the internet."""
import datetime, os, subprocess, sys, time
from playwright.sync_api import sync_playwright

EDITOR = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); REPO = os.path.dirname(EDITOR)
PORT = 8093; URL = f'http://localhost:{PORT}/'
SHOTS = sys.argv[1] if len(sys.argv) > 1 else None
CSV = {'dk/aalborg': 'aalborg-pickups.csv', 'dk/copenhagen': 'copenhagen-pickups.csv'}
fails = 0
def check(ok, msg):
    global fails; fails += not ok; print(('PASS ' if ok else 'FAIL ') + msg)

srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT), '-d', os.path.join(EDITOR, 'site')],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
errors = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        def page(when):
            pg = b.new_page(viewport={'width': 420, 'height': 900})
            pg.on('pageerror', lambda e: errors.append(str(e)))
            def api(route):
                key = '/'.join(route.request.url.split('/api/pickups/')[1].split('/')[:2])
                f = CSV.get(key)
                route.fulfill(status=200, content_type='text/csv', body=open(os.path.join(REPO, 'reference', 'pickup-sheets', f)).read()) if f else route.fulfill(status=404, body='')
            pg.route('**/api/pickups/**', api)
            pg.route('**/api/feedback', lambda r: r.fulfill(status=204, body=''))
            pg.clock.set_fixed_time(when)
            return pg
        wed = datetime.datetime(2026, 12, 16, 10, 0)          # Wednesday 16 December, 10:00 AM Copenhagen time
        pg = page(wed)
        pg.goto(URL + '#/dk/copenhagen'); pg.wait_for_timeout(500)
        check(pg.locator('details.q').count() == 30, f"Copenhagen lists 30 answers (got {pg.locator('details.q').count()})")
        check(pg.locator('.miss').count() == 0, 'Copenhagen has no "not written yet" answers')
        order = pg.eval_on_selector_all('#m > section', 'els => els.map(e => e.className)')
        check(order[:2] == ['now', 'blk'], f'Urgent help comes first, then the check-in help (got {order[:3]})')
        check('app chat is open now' in pg.locator('#m').inner_text(), 'Check-in help: in app chat hours on a Wednesday morning')
        check(pg.locator('.blk.zero').count() == 1, '"A zero is always reviewed" is shown in Denmark')
        check(pg.locator('.msg').count() >= 17, f"Ready-to-send messages are there (got {pg.locator('.msg').count()} on the page)")
        check(pg.locator('.who-t td').count() >= 40, 'Who to message table is there')
        check(pg.locator('#move-spot svg').count() == 1, 'The Denmark location drawing is on "My spot is empty"')
        check(pg.locator('#hand-out video').count() == 1, 'The handing-out video is on "How do I hand out flyers"')
        check('No pickups posted yet' in pg.locator('[data-pickups]').first.inner_text(), 'Copenhagen: no pickups posted (its sheet stops at 7 December)')
        if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'site-copenhagen.png'))
        pg.fill('#payd', '2026-10-14'); pg.dispatch_event('#payd', 'change'); pg.wait_for_timeout(100)
        pay = pg.locator('#payout').inner_text()
        check('Wednesday 28 Oct' in pay and 'Friday 30 Oct' in pay, 'Pay day: missions on 14 October are invoiced Wednesday 28 and paid Friday 30 October (the stated example)')
        pg.fill('#s', 'what should I wear'); pg.wait_for_timeout(500)
        first = pg.locator('.results details.q').first.get_attribute('id')
        check(first == 'packs-and-jacket', f'Search "what should I wear" finds the jacket answer (got {first})')
        pg.fill('#s', 'my app wont let me check in'); pg.wait_for_timeout(500)
        check(pg.locator('.results details.q').first.get_attribute('id') == 'cant-check-in', 'Search "my app wont let me check in" finds "I can\'t check in"')
        pg.fill('#s', 'qwxz zzzz'); pg.wait_for_timeout(500)
        check(pg.locator('.empty').count() == 1, 'A search with no answer says so (and is logged, without personal details)')
        pg.goto(URL + '#/dk/aalborg/pickup-times'); pg.wait_for_timeout(600)
        live = pg.locator('#pickup-times .live').inner_text()
        check('Wednesday 16 Dec, 3:00 PM to 4:00 PM' in live, 'Aalborg pickup answer shows this week live from the team leader sheet')
        if SHOTS: pg.locator('#pickup-times').screenshot(path=os.path.join(SHOTS, 'site-aalborg-pickups.png'))
        pg.locator('#pickup-times [data-v="yes"]').click(); pg.wait_for_timeout(100)
        check('Thanks' in pg.locator('#pickup-times .fb').inner_text(), '"Did this help?" records an answer')
        pg.goto(URL + '#when-paid'); pg.wait_for_timeout(400)
        check(pg.url.endswith('#/dk/aalborg/when-paid'), f'Old Denmark link #when-paid opens the answer in the last city used (got {pg.url.split("#")[1]})')
        pg.goto(URL + '#pay-7'); pg.wait_for_timeout(400)
        check(pg.url.endswith('/tax'), f'Old link #pay-7 (tax-and-su) goes to tax (got {pg.url.split("#")[1]})')
        pg.goto(URL + '#/us/new-york'); pg.wait_for_timeout(400)
        check(pg.locator('.miss').count() == 16, f"New York shows its 16 answers still to write (got {pg.locator('.miss').count()})")
        check(pg.locator('.blk.zero').count() == 0, 'New York has not switched on the Denmark-only blocks')
        pg.goto(URL + '#/blocks'); pg.wait_for_timeout(300)
        check(pg.locator('.gal .blk').count() == 9, 'The block gallery shows all 9 blocks with who uses them')
        if SHOTS: pg.screenshot(path=os.path.join(SHOTS, 'site-blocks.png'), full_page=True)
        sat = page(datetime.datetime(2026, 12, 19, 11, 0))    # Saturday
        sat.goto(URL + '#/dk/odense'); sat.wait_for_timeout(400)
        check('Do a manual check-in' in sat.locator('#m').inner_text(), 'Check-in help: on a Saturday it shows the manual check-in message')
        b.close()
finally:
    srv.kill()
check(not errors, 'No script errors' + (': ' + '; '.join(errors[:3]) if errors else ''))
print('all passed' if not fails else f'{fails} failed'); sys.exit(1 if fails else 0)
