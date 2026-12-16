# Proof of concept (15 Dec): A to Z index for every build; with POC=1 also the connected and tailored previews.
# All personal data here is invented. Rules and amounts are the ones already in the guide.
_ID2={aid(s,i+1):(s,i,q) for s in SECTIONS for i,q in enumerate(s['qs'])}
def _num(k): s,i,q=_ID2[k]; return f"{s['n']}.{i+1}"

# ---------- A to Z index ----------
AZ_TERMS=[("8-mission bonus","weekly-bonus"),("Bank details","bank-details"),("Bonus","bonuses"),("Booking missions","when-to-book"),
 ("Campaign jacket","packs-and-jacket"),("Can't check in","cant-check-in"),("Change a mission","change-a-mission"),("Check-in","how-to-check-in"),
 ("Check-in times","check-in-times"),("Check-out","check-out"),("First-time eaters","your-results"),("Friend, missions with a","with-a-friend"),
 ("Group chat","who-to-message"),("Handing out flyers","hand-out"),("Invoice","when-paid"),("Late, running","check-in-times"),("Log in","cant-log-in"),
 ("Lost pack","packs-and-jacket"),("Manual check-in","manual-checklist"),("Mission card","mission-card"),("Mission length","mission-length"),
 ("Offer, the","the-offer"),("Packs, scanning","scan-packs"),("Pay day","when-paid"),("Pay per mission","how-much"),("Pickup times","pickup-times"),
 ("Pickup, can't make any","cant-make-pickup"),("Police or security","police-security"),("Quiet spot","move-spot"),("Red circle","move-spot"),
 ("Referrals","referrals"),("Results","your-results"),("Reviewed missions","how-checked"),("Sick","change-a-mission"),("SU","tax-and-su"),
 ("Tax","tax-and-su"),("Team leader","who-to-message"),("Weather","bad-weather"),("Zero results","how-checked")]
_az={}
for _t,_h in sorted(AZ_TERMS,key=lambda x:x[0].lower()):
    _az.setdefault(_t[0].upper() if _t[0].isalpha() else '#',[]).append((_t,_h))
AZ=("<section class='view sec kink' id='index' data-view='index' data-name='A to Z' hidden>"
 "<header class='page-h'><span class='page-ico'>"+ic('grid')+"</span><div class='page-t'><p class='eyebrow'>Index</p><h1>A to Z</h1>"
 "<p class='key'>Every topic in the guide, in alphabetical order.</p><p class='sub'>Tap a word to open its answer.</p></div></header><div class='az'>"
 +''.join("<div class='az-g'><h2>"+L+"</h2>"+''.join("<a href='#"+h+"'><span>"+esc(t)+"</span>"+("<span class='mono'>"+_num(h)+"</span>" if h in _ID2 else '')+"</a>" for t,h in items)+"</div>" for L,items in _az.items())
 +"</div></section>")

POCBAR=''; POCVIEWS=''
if POC_ON:
    POCBAR=("<div class='pocbar' role='note'><b>Proof of concept</b><span>Sample data. See:</span><a href='#home'>Today</a><a href='#my-week'>Connected</a>"
            "<a href='#campaigns'>Campaign cards</a><a href='#countries'>Every country</a><a href='#index'>A to Z</a></div>")
    def _hd(icn,eye,h1,key,sub):
        return ("<header class='page-h'><span class='page-ico'>"+ic(icn)+"</span><div class='page-t'><p class='eyebrow'>"+eye+"</p><h1>"+h1+"</h1>"
                "<p class='key'>"+key+"</p><p class='sub'>"+sub+"</p></div></header>")
    def _c(k,src,body,cls=''):
        return "<section class='poc-c "+cls+"'><p class='poc-k'><span>"+k+"</span><em>"+src+"</em></p>"+body+"</section>"
    MYWEEK=("<section class='view sec k3' id='my-week' data-view='my-week' data-name='Your week' hidden>"
     +_hd('cal','Proof of concept: connected','Hi Maja, here&#39;s your week','The same guide, plus what each answer means for you this week.',
          'Everything on this page is sample data for a made-up BA. In the connected version it comes from the platform. Each card names where.')
     +"<div class='poc-g'>"
     +_c('Booked this week','From: bookings',
        "<p class='poc-big'>3 of 8 missions</p><div class='poc-bar' role='img' aria-label='3 of 8 missions booked'><i style='width:37.5%'></i></div>"
        "<p class='poc-m'>Book 5 more this week for the 400 DKK bonus. It&#39;s paid with the following week&#39;s pay.</p>"
        "<ul class='poc-rows'><li><b>Tue 3:00 PM</b><span>N&oslash;rreport Station</span></li><li><b>Thu 11:00 AM</b><span>Amagerbro Metro</span></li><li><b>Sat 12:00 PM</b><span>Nytorv</span></li></ul>"
        "<p><a class='more-link' href='#when-to-book'>How booking works "+ic('right')+"</a></p>")
     +_c('Your packs','From: Pick Ups',
        "<p class='poc-big'>2 packs for 3 missions</p><p>Come to a pickup before Saturday. One pack per mission.</p>"
        "<p class='poc-m'>Next pickup: Thu 3:00 to 4:00 PM, [pickup place], with your team leader.</p>"
        "<p><a class='more-link' href='#city'>All pickup times "+ic('right')+"</a></p>",'poc-warn')
     +_c('Your next pay day','From: invoices',
        "<p class='poc-big'>Fri 18 Dec &middot; 2,415 DKK</p>"
        "<ul class='poc-rows'><li><span>5 missions, 30 Nov to 6 Dec</span><b>2,250 DKK</b></li><li><span>22 first-time eaters so far</span><b>165 DKK</b></li></ul>"
        "<p class='poc-m'>The bonus for these missions can still grow. Orders count for 2 weeks, so the rest comes with a later payment.</p>"
        "<p><a class='more-link' href='#when-paid'>How pay days work "+ic('right')+"</a></p>",'poc-dark')
     +_c('Your results','From: Performance',
        "<p class='poc-big'>You hand out 78% of each pack</p><div class='poc-bar' role='img' aria-label='You: 78 percent. Campaign average: 85 percent'><i style='width:78%'></i><u style='left:85%'></u></div>"
        "<p class='poc-m'>The line is the campaign average, 85%.</p>"
        "<div class='poc-bars' aria-hidden='true'><i style='height:38%'></i><i style='height:78%'></i><i style='height:100%'></i><i style='height:70%'></i></div>"
        "<div class='poc-lab'><span>23 scans</span><span>48 scans</span><span>61 scans</span><span>43 scans</span></div><p class='poc-m'>Your last 4 weeks.</p>")
     +_c('Reviewed','From: Performance',
        "<p class='poc-big'>Saturday&#39;s mission had 0 scans</p><p>A zero is always reviewed. Here&#39;s what to check before your next mission.</p>"
        "<p><a class='more-link' href='#good-mission'>What a good mission looks like "+ic('right')+"</a></p>",'poc-zero')
     +_c('Need to move a mission?','From: the request page',
        "<p>Tick the mission, say when you can do it instead, and it goes to the Oppizi team as one complete request.</p>"
        "<ul class='poc-rows'><li><span>Thu 11:00 AM, Amagerbro Metro</span><a href='#change-a-mission'>Ask to move</a></li><li><span>Sat 12:00 PM, Nytorv</span><a href='#change-a-mission'>Ask to move</a></li></ul>")
     +_c('Before your first mission','From: OB Tracker',
        "<ul class='poc-rows'><li><span>Documents checked</span><b class='poc-ok'>Done</b></li><li><span>Bank details in your Profile</span><a href='#bank-details'>Add them</a></li><li><span>First missions booked</span><b class='poc-ok'>Done</b></li></ul>"
        "<p class='poc-m'>New BAs land here from the welcome message when their profile is approved.</p>")
     +"</div></section>")
    CAMPS=("<section class='view sec k4' id='campaigns' data-view='campaigns' data-name='Campaign cards' hidden>"
     +_hd('star','Proof of concept: tailored','Your campaigns','One card per campaign: the offer, what to say and the bonus.',
          'BAs see the cards for the campaigns they&#39;re booked on. Countries with several campaigns add a card for each one.')
     +"<div class='poc-g'>"
     +_c('Uber Eats &middot; Denmark','In the guide today',
        "<p class='poc-big'>200 DKK off Uber Eats</p><p>Across the first 2 orders, for new customers. 150 DKK minimum on every order. Expires 31 March 2027.</p>"
        "<p class='poc-say' lang='da'>Hej! 200 kr. rabat p&aring; din Uber Eats-bestilling.</p>"
        "<ul class='poc-rows'><li><span>Bonus</span><b>7.5 DKK per first-time eater</b></li><li><span>Bonus window</span><b>2 weeks from your mission</b></li></ul>"
        "<p><a class='more-link' href='#the-offer'>The offer, and what people ask "+ic('right')+"</a></p>")
     +_c('[Client] &middot; [Country]','Example: a second campaign',
        "<p class='poc-big'>[The offer, in one line]</p><p>[Who it&#39;s for, the minimum order and the expiry date.]</p>"
        "<p class='poc-say'>[The line to say, in the local language]</p>"
        "<ul class='poc-rows'><li><span>Bonus</span><b>[Bonus rule]</b></li><li><span>Dates</span><b>[Start to end]</b></li></ul>"
        "<p class='poc-m'>The country manager fills this in. The rest of the guide stays the same.</p>",'poc-ex')
     +"</div></section>")
    KIND={'shared':('Shared','Written once, used in every country'),'fill':('Fill in','Same wording, the country adds its numbers and names'),
          'own':('Write your own','Every country has the question, and writes its own answer'),'opt':('Optional','Switched on only where it applies'),
          'city':('City','Set per city'),'camp':('Campaign','Comes from the campaign card')}
    KMAP={'when-to-book':'fill','change-a-mission':'own','pickup-times':'city','cant-make-pickup':'fill','packs-and-jacket':'fill','cant-check-in':'fill',
          'check-in-times':'fill','the-offer':'camp','mission-length':'fill','bad-weather':'own','when-paid':'own','how-much':'fill','bonuses':'fill',
          'bank-details':'own','tax-and-su':'own','weekly-bonus':'opt','referrals':'fill'}
    _rows=''.join("<li><span class='mono'>"+_num(k)+"</span><span>"+esc(q[0])+"</span><b class='poc-b poc-b-"+KMAP.get(k,'shared')+"'>"+KIND[KMAP.get(k,'shared')][0]+"</b></li>" for k,(s,i,q) in _ID2.items())
    _cnt={k:sum(1 for x in _ID2 if KMAP.get(x,'shared')==k) for k in KIND}
    _tiles=''.join("<div class='poc-t'><b class='poc-b poc-b-"+k+"'>"+KIND[k][0]+"</b><span class='poc-big'>"+str(_cnt[k])+"</span><span class='poc-m'>"+KIND[k][1]+"</span></div>" for k in KIND)
    _set=[('Language','English','[Language]'),('Currency','DKK','[Currency]'),('Clock','12-hour','[12 or 24-hour]'),('Pay per mission','450 DKK','[Amount]'),
          ('Bonus','7.5 DKK per first-time eater','[Bonus rule]'),('Check-in window','20 minutes before to 30 minutes after','[Window]'),
          ('Pay day','A Friday, two weeks after the week of your missions','[Pay rule]'),('Referral','1,400 kr each, after 8 missions','[Amount and rule]'),
          ('Who to message','Group chat, then team leader, then the Oppizi app chat','[Order]'),('Cities','Copenhagen, Aarhus, Odense, Aalborg','[Cities]'),
          ('Optional answers','SU, 8-mission bonus','[On or off]')]
    COUNTRIES=("<section class='view sec k6' id='countries' data-view='countries' data-name='Every country' hidden>"
     +_hd('users','Proof of concept: tailored','One guide, every country','The answers are written once. Each country, city and campaign changes only what&#39;s different.',
          'This is what a country manager would see when setting up their country.')
     +"<h2 class='poc-h'>Four layers</h2><ol class='poc-layers'>"
      "<li><b>Global</b><span>The answers, the design, search and the guided fixes.</span></li>"
      "<li><b>Country</b><span>Language, currency, clock, pay rule, check-in window, who to message.</span></li>"
      "<li><b>City</b><span>Pickup times and address, team leaders, group chat.</span></li>"
      "<li><b>Campaign</b><span>The offer, the line to say, the bonus rule and dates.</span></li></ol>"
     +"<h2 class='poc-h'>Country settings</h2><div class='poc-tw'><table class='poc-tb'><thead><tr><th scope='col'>Setting</th><th scope='col'>Denmark</th><th scope='col'>Example country</th></tr></thead><tbody>"
     +''.join("<tr><th scope='row'>"+a+"</th><td>"+b+"</td><td class='poc-ph'>"+c+"</td></tr>" for a,b,c in _set)+"</tbody></table></div>"
     +"<h2 class='poc-h'>Every answer has a type</h2><div class='poc-tiles'>"+_tiles+"</div><ul class='poc-ans'>"+_rows+"</ul>"
     +"<h2 class='poc-h'>How Denmark uses the guide today</h2><ul class='poc-use'>"
      "<li><b>In the app chat.</b> Questions get the guide&#39;s answer and its link, with Copy answer and Copy link.</li>"
      "<li><b>In one-to-ones.</b> New BAs are walked through the guide, so they know it from day one.</li>"
      "<li><b>By team leaders.</b> They send answer links, and their page writes the weekly pickup post.</li>"
      "<li><b>As the first stop.</b> BAs search first, then message the right person with a ready-made message.</li></ul>"
     +"</section>")
    POCVIEWS=MYWEEK+CAMPS+COUNTRIES
