# ---------- v89 (OPJ 19 Nov): the same eight topics, rewritten as a how-to guide ----------
# Each topic opens with its steps (tips sit inside the step they belong to), then a few fuller answers, all open.
# Nothing new is said: every line comes from the answers before, or from OPJ (19 Nov: no break rule, "the Oppizi team",
# the 400 DKK comes on the Friday straight after that week, a mission's bonus "can come over more than one payday").
OLDQ={q[0]:q[1] for _s in SECTIONS for q in _s['qs']}
def _b(t): return _body(OLDQ[t])
def _cut(t,start,end=None):
    a=OLDQ[t]; i=a.index(start); j=a.index(end,i) if end else len(a); return a[i:j]
FREE=[("is the job","is what makes a mission count"),("Perseverance is part of the job.","Perseverance pays off."),
      ("Uniform on the whole time.","Your campaign jacket on the whole time."),("selfie wearing the jacket","selfie wearing your campaign jacket"),
      ("the week you work","the week of your missions")]
def _free(h):
    for a,b in FREE: h=h.replace(a,b)
    return h
CHECKVIZ=("<div class='tv-tl tv-tl-a'><p class='tv-tl-k'>Checking in</p><div class='tl-bar'><span class='tl-z tl-early'>Too early</span><span class='tl-z tl-win'><b>Check in now</b><i class='tl-start' aria-hidden='true'></i></span><span class='tl-z tl-late'>Cancelled</span></div>"
 "<div class='tl-ticks'><span style='left:20.7%'>20 min before</span><span style='left:43.4%'><b>Start</b></span><span style='left:77.6%'>30 min after</span></div>"
 "<p class='tv-tl-k'>Checking out</p><div class='tl-run'><span class='tl-fill'></span><span class='tl-pin tl-pin-a'><b>Pack empty?</b> Check out</span><span class='tl-pin tl-pin-b'><b>3 hours?</b> Check out</span></div>"
 "<div class='tl-ticks tl-ticks2'><span style='left:0'>Check in</span><span style='left:100%'>3 hours</span></div></div>")

# ---- check-in, as pictures (OPJ 26 Nov, from her training slide "The 4 steps to checking in") ----
# Drawn phones, no real photos: no faces, no brands, no euro amounts. Nothing here tells anyone to open the pack.
_PH_BODY="<rect x='1' y='1' width='122' height='234' rx='22' class='ph-b'/>"
def _phone(k,label,inner,p):
    cid=f"{p}{k}"
    return (f"<svg class='ph' viewBox='0 0 124 236' role='img' aria-label='{label}'><defs><clipPath id='{cid}'><rect x='6' y='6' width='112' height='224' rx='17'/></clipPath></defs>"
            f"{_PH_BODY}<g clip-path='url(#{cid})'>{inner}</g><rect x='46' y='11' width='32' height='7' rx='3.5' class='ph-n'/></svg>")
_SHUT="<circle cx='62' cy='207' r='14' fill='none' stroke='#fff' stroke-width='2'/><circle cx='62' cy='207' r='10.5' fill='#fff'/>"
_CAM="<rect x='6' y='6' width='112' height='224' fill='#2A3A52'/><rect x='6' y='166' width='112' height='64' fill='#1E293B'/>"
_PH1=(_CAM+"<ellipse cx='62' cy='163' rx='36' ry='4' fill='#000' opacity='.3'/>"
  "<rect x='32' y='78' width='60' height='84' rx='5' fill='#E8D5AE'/><rect x='32' y='78' width='60' height='13' rx='5' fill='#D6BE8C'/>"
  "<rect x='58' y='73' width='8' height='24' rx='1.5' fill='#F8FAFC' opacity='.8'/>"
  "<rect x='32' y='112' width='60' height='28' class='ci-sec'/><rect x='38' y='119' width='26' height='4' rx='2' fill='#fff' opacity='.9'/><rect x='38' y='127' width='18' height='3' rx='1.5' fill='#fff' opacity='.7'/>"
  "<rect x='71' y='117' width='16' height='16' rx='1.5' fill='#fff'/><path d='M73 119h5v5h-5zM80 119h5v5h-5zM73 126h5v5h-5zM81 127h3v3h-3z' fill='#0F172B'/>"
  "<path d='M22 80V66h14M88 66h14v14M102 156v14H88M36 170H22v-14' fill='none' stroke='#fff' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/>"+_SHUT)
_PH2=(_CAM+"<rect x='12' y='52' width='100' height='128' rx='6' fill='#F8FAFC'/><path d='M12 58a6 6 0 0 1 6-6h88a6 6 0 0 1 6 6v26H12z' class='ci-sec'/>"
  "<rect x='20' y='62' width='42' height='6' rx='3' fill='#fff'/><rect x='20' y='72' width='26' height='4' rx='2' fill='#fff' opacity='.7'/>"
  "<rect x='20' y='108' width='56' height='20' rx='3' fill='#fff' stroke='#94A3B8'/>"
  +''.join(f"<rect x='{25+k*8.2:.1f}' y='114' width='5.4' height='8' rx='1' fill='#0F172B'/>" for k in range(6))+
  "<rect x='86' y='104' width='19' height='19' rx='1.5' fill='#0F172B'/><path d='M88 106h5v5h-5zM98 106h5v5h-5zM88 116h5v5h-5zM97 115h2v2h-2zM100 118h3v3h-3z' fill='#fff'/>"
  "<rect x='20' y='140' width='76' height='4' rx='2' fill='#CBD5E1'/><rect x='20' y='149' width='58' height='4' rx='2' fill='#CBD5E1'/><rect x='20' y='158' width='66' height='4' rx='2' fill='#CBD5E1'/>"
  "<path d='M14 110v-8h8M74 102h8v8M82 126v8h-8M22 134h-8v-8' fill='none' stroke='#FBBF24' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/>"+_SHUT)
def _bars(y,cls): return ''.join(f"<rect x='{24+k*7}' y='{y}' width='4.4' height='7' rx='1' {cls}/>" for k in range(6))
_PH3=("<rect x='6' y='6' width='112' height='224' fill='#F1F5F9'/><rect x='6' y='6' width='112' height='32' class='ci-sec'/><rect x='38' y='20' width='48' height='5' rx='2.5' fill='#fff' opacity='.9'/>"
  "<rect x='16' y='46' width='92' height='30' rx='6' fill='#2A3A52'/><rect x='20' y='53' width='50' height='16' rx='2.5' fill='#fff'/>"+_bars(57,"class='ci-sec'")+
  "<rect x='12' y='86' width='100' height='94' rx='8' fill='#fff' stroke='#E2E8F0'/>"
  +_bars(98,"fill='#CBD5E1'")+"<circle cx='97' cy='101.5' r='6' fill='none' stroke='#CBD5E1' stroke-width='1.6'/>"
  "<rect x='16' y='117' width='92' height='28' rx='7' class='ci-selr'/>"+_bars(127,"class='ci-sec'")+
  "<circle cx='97' cy='131' r='7.5' class='ci-sec'/><path d='M93.4 131.2l2.5 2.5 4.7-5' fill='none' stroke='#fff' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'/>"
  +_bars(157,"fill='#CBD5E1'")+"<circle cx='97' cy='160.5' r='6' fill='none' stroke='#CBD5E1' stroke-width='1.6'/>"
  "<rect x='26' y='194' width='72' height='22' rx='11' class='ci-sec'/><rect x='49' y='203' width='26' height='4' rx='2' fill='#fff'/>")
_PH4=("<rect x='6' y='6' width='112' height='224' fill='#D6E6F5'/><path d='M6 124h20V96h18v28h12v-22h22v22h14V88h26v148H6z' fill='#B5C5D8'/>"
  "<path d='M97 44c-5.8 0-10 4.3-10 9.8 0 7 10 16.2 10 16.2s10-9.2 10-16.2c0-5.5-4.2-9.8-10-9.8z' class='ci-sec'/><circle cx='97' cy='53.8' r='3.6' fill='#fff'/>"
  "<path d='M16 236c0-40 19-60 46-62 27 2 46 22 46 62z' fill='#1E293B'/><path d='M46 177l16 22 16-22-8-4-8 8-8-8z' fill='#334155'/>"
  "<path d='M62 200v36' stroke='#64748B' stroke-width='1.5'/><rect x='74' y='205' width='15' height='8' rx='2' class='ci-sec'/>"
  "<rect x='54' y='148' width='16' height='28' rx='6' fill='#C68D69'/><circle cx='62' cy='128' r='25' fill='#DEA67F'/>"
  "<path d='M37 125c0-17 11-25 25-25s25 8 25 25c-5-9-14-13-25-13s-20 4-25 13z' fill='#3B2A20'/>"
  "<circle cx='53' cy='130' r='2.3' fill='#1E293B'/><circle cx='71' cy='130' r='2.3' fill='#1E293B'/><path d='M54 140q8 7 16 0' fill='none' stroke='#1E293B' stroke-width='2' stroke-linecap='round'/>"
  "<rect x='29' y='95' width='66' height='68' rx='16' fill='none' stroke='#16A34A' stroke-width='2.4' stroke-dasharray='7 5'/>"
  "<circle cx='62' cy='211' r='12' fill='none' stroke='#fff' stroke-width='2'/><circle cx='62' cy='211' r='8.5' fill='#fff'/>")
CI_STEPS=[("Photo of the whole pack","Unopened, all of it in the shot.",_PH1,"A camera framing a whole, unopened pack"),
  ("Clear photo of the code","Sharp and easy to read.",_PH2,"A camera focused on the code, sharp and readable"),
  ("Select the matching code","The same code as in your photo.",_PH3,"A list of pack codes with the matching one selected"),
  ("Selfie in your jacket","Your campaign jacket, face visible, at your location.",_PH4,"A selfie in the campaign jacket, face visible, at the location")]
def CI4(p='ciph'):
    pre=(f"<ul class='cipre' aria-label='Before you tap Check in'>"
         f"<li>{ic('pickups')}<span><b>Pack scanned</b>In the Pickup tab</span></li>"
         f"<li>{ic('location')}<span><b>Within 100 meters</b>of your pin</span></li>"
         f"<li>{ic('clock')}<span><b>On time</b>20 min before to 30 min after your start</span></li></ul>")
    li=''.join(f"<li class='ci4-s' style='--i:{k}'><div class='ci4-ph'>{_phone(k,lab,svg,p)}</div><span class='ci4-n'>{k+1}</span><b class='ci4-t'>{t}</b><span class='ci4-d'>{d}</span></li>"
               for k,(t,d,svg,lab) in enumerate(CI_STEPS))
    return (f"<figure class='ci4' aria-label='How to check in, in 4 steps'><p class='ci4-k'>Before you tap Check in</p>{pre}"
            f"<p class='ci4-go'><span class='ci4-btn'>{ic('check-in')}Check in</span><span>Tap it, then:</span></p><ol class='ci4-l'>{li}</ol></figure>")
def CI4MINI():   # the same 4 steps as one short strip (On a mission now)
    return "<ol class='cfix-l ci4m'>"+''.join(f"<li><span class='cfix-n'>{k+1}</span><span><b>{t}</b><br>{d}</span></li>" for k,(t,d,_,_) in enumerate(CI_STEPS))+"</ol>"
# the quick fix that solves most check-in problems (same steps as before, now one short strip)
def CFIX():
    return ("<div class='cfix'><p class='cfix-k'><b>The app says “There are no flyer codes available”?</b> Your pack isn't scanned in yet.</p>"
            "<ol class='cfix-l'><li><span class='cfix-n'>1</span><span>Scan it in the <b>Pickup</b> tab. Hold your phone right up close.</span></li>"
            "<li><span class='cfix-n'>2</span><span><b>Close the app</b> completely and open it again.</span></li>"
            "<li><span class='cfix-n'>3</span><span><b>Check in</b> again.</span></li></ol></div>")
# still can't check in: it depends on when (OPJ 26 Nov). The live "Right now" tag uses the app chat hours, in Danish time
def CANTCI(manual_href='#manual-checklist'):
    return (f"<div class='cix' role='group' aria-label='Still stuck? It depends on when it is'>"
            f"<div class='cix-p cix-day' data-ci-when='day'><span class='cix-now' hidden>Right now</span><p class='cix-w'>{ic('sun')}<span>Monday to Friday<b>{OPJ_HOURS_TEXT.split(',')[0]}</b></span></p>"
            f"<p class='cix-do'>Post in your group chat or the Oppizi app chat.</p><p class='cix-d'>We'll help you check in.</p>"
            f"<a class='btn btn-sm' href='#' data-group-open>{ic('whatsapp')}<span>Open the group chat</span></a>{msgbox('checkin')}</div>"
            f"<div class='cix-p cix-off' data-ci-when='off'><span class='cix-now' hidden>Right now</span><p class='cix-w'>{ic('moon')}<span>Weekends and<b>out of hours</b></span></p>"
            f"<p class='cix-do'>Do your mission anyway, with a manual check-in.</p><p class='cix-d'>Send it in the Oppizi app chat, using the checklist.</p>"
            f"<a class='btn btn-sm' href='{manual_href}'>{ic('check')}<span>Manual check-in checklist</span></a></div></div>")

# ---- 1 Booking ----
B1=("When can I book, and how many missions?","<p class='lead'>Missions are posted every week on Tuesday, for the coming week. Book as far ahead as you can, ideally by Friday.</p>"
 "<div class='kv'><div><b>Every Tuesday</b><span>Missions are posted for the coming week, under Browse Missions</span></div><div><b>By Friday</b><span>Ideally, next week's missions are booked by then</span></div>"
 "<div><b>2 weeks</b><span>As far ahead as missions are available</span></div><div><b>3 a day</b><span>Up to 21 a week, 7 days a week</span></div></div>"
 "<ul><li><strong>Your schedule is yours.</strong> Book whichever missions suit you. The more you book, the more you earn.</li>"
 "<li><strong>Today or tomorrow?</strong> Yes, if you have enough packs to cover them, or can collect more in time.</li>"
 "<li><strong>Then collect the packs for all of them at one pickup</strong> (see {ref:pickup-times}).</li></ul>"
  "<p class='callout'><strong>Know a great spot that isn't in the app?</strong> Feel free to suggest it, and we can add it to the platform.</p>{msg:suggest}",'book')
B2=("I can't see any missions, or not the one I want. What should I do?","<p class='lead'>Ask your team leader or the Oppizi app chat for the date, time and location you want, and we'll get it booked for you.</p>"
 "<p>All the missions may already be booked. Missions are posted every week on Tuesday, for the coming week.</p>{msg:mission}",'no-mission')
B5=("Can I do missions with a friend?","<p class='lead'>Yes. Message us in the Oppizi app chat with the date, time and location of the missions you want, and who you want to do them with. We can help book them in for you.</p>"
 "<p>You're each still doing your own mission, so your results count for you, and theirs for them.</p>{msg:friend:open}",'friend')
B3=("I can't make a mission I've booked, or I'm unwell. What should I do?","<p class='lead'>Send a change request as early as you can, with the new day and time you'd like instead.</p>{changepolicy}"
 "<p class='msg-intro'>Copy this, fill in the [brackets] and send it to your team leader. If they can't help, the Oppizi app chat:</p>{msg:cantmake:open}"
 "<p class='msg-intro'><strong>Unwell?</strong> Send this one instead. Get well soon!</p>{msg:sick}{urgent}",'cantmake')
B4=("I can't log in to the Oppizi app. What should I do?",OLDQ["I can't log in to the Oppizi app. What should I do?"],'login')

# ---- 2 Pickups ----
P1=("When and where are the pickups in my city?","<p class='lead'>Book your missions first, then come to any pickup below. No slot to book.</p>{citycard}"
 "<ul class='checks'><li><strong>Check the group chat.</strong> The week's times are pinned there, and they can change slightly.</li>"
 "<li><strong>Coming?</strong> Thumbs up the pickup notice.</li><li><strong>When you arrive,</strong> call or text your team leader. Come any time in the hour.</li></ul>",'pickup-times')
P2=("How do I scan my packs into the app?",OLDQ["How do I scan my packs into the app?"],'scanpacks')
P3=("None of the pickup times work for me. What should I do?",OLDQ["None of the pickup times work for me. What should I do?"]
 +"<p class='lh'>Too many packs to carry in one go?</p><p>Collect them over two pickups. Ideally, collect them all at one, with a small trolley or wheelie bag.</p>",'no-slot')
P4=("How do I look after my packs and jacket?","<p class='lead'>One brand-new, unopened pack per mission. Keep them somewhere safe until your missions.</p>"
 "<ul class='checks'><li><strong>1 pack = 1 mission.</strong> Never reuse leftover flyers on another mission. Give them to your team leader at your next pickup.</li>"
 "<li><strong>Your campaign jacket</strong> comes at your first pickup, in your size, along with the packs for your first missions.</li></ul>"
 "<p class='lh'>If a pack goes missing</p><p>A lost pack is deducted from your pay: 500 DKK per pack.</p>"
 "<p class='lh'>Stopping missions with Oppizi?</p><p>Arrange to return any remaining packs and your jacket to your team leader. Anything you don't return is deducted from your pay, and that's something we really don't want to have to do!</p>{msg:leaving}",'uniform')

# ---- 3 Check in and out ----
# OPJ 26 Nov: start with the normal check-in (her 4-step training slide), never tell people to open the pack here.
# Manual check-in is only for weekends and out of hours. In app chat hours, check-in problems go to the group chat or the Oppizi app chat.
C1=("I can't check in. What should I do?","<p class='lead'>Try the quick fix first. Still stuck? What to do depends on when it is.</p>{cfix}{cantci}{manual:id}",'noanswer')
C2=("When can I check in, and what if I'm running late?","<p class='lead'>From 20 minutes before your start time up to 30 minutes after.</p>{checkviz}"
 "<ul><li><strong>More than 30 minutes late and the mission is cancelled.</strong></li><li>Your 3 hours start when you check in.</li>"
 "<li><strong>Running late?</strong> Tell your team leader straight away and ask to move your start time. If they can't help, the Oppizi app chat. The sooner you ask, the easier it is to help.</li></ul>{urgent}",'checkinwin')
C3=("How do I check in?","<p class='lead'>At your pin, tap Check in and follow the 4 steps.</p>{checkin4}"
 "<ul class='checks'><li><strong>Charge your phone before you go,</strong> or bring a battery pack.</li>"
 "<li><strong>Can't check in?</strong> See {ref:noanswer}.</li></ul>",'checkinsteps')
C4=("When and how do I check out?","<p class='lead'>When your pack is empty or after 3 hours, whichever comes first.</p>"
 "<ol class='steps'><li>Tap <strong>Check out</strong> in the app.</li><li>Enter <strong>how many flyers you have left</strong>, if you have any. Hopefully you don't!</li></ol>"
 "<ul><li><strong>Flyers ran out early?</strong> That's fine. Check out as normal once you've handed them all out, and you're still paid in full.</li>"
 "<li><strong>Flyers left over?</strong> Hold on to them and give them to your team leader at your next pickup. Don't use them on another mission.</li></ul>"
 "<p class='lh'>Forgot to check out, or your phone died?</p><p>Don't worry. Message your team leader as soon as possible with the time you actually finished. If they can't help, the Oppizi app chat. We'll check you out manually and make sure your time is recorded correctly.</p>{msg:checkout}"
 "<p><strong>Next time:</strong> double-check that you've checked in at the start and checked out at the end, and charge your phone before every mission.</p>",'checkout')

# ---- 4 How to do a mission ----
_pitch=re.search(r"<div class='pitch'>.*?</div>",OLDQ["How do I announce the offer?"],re.S).group(0)
_explain=_b("How do I explain the offer and get people to scan?"); _explain=_explain[:_explain.index("<p>More questions from people?")]
_proper=_b("What does proper distribution look like?"); _pi=_proper.index("<p class='lh'>The mistakes to avoid</p>")
O1=("What's the offer, and what do I say?","<p class='lead'>200 DKK off Uber Eats across the first 2 orders, for new customers. Say it to everyone.</p>"+CAMPAIGN
 +"<p class='lh'>Say this to every single person</p>"+_pitch+"<p><strong>This is your hook: 200 DKK off Uber Eats.</strong> Say it over and over until it runs like clockwork, even if you don't speak Danish.</p>"
 +"<p class='lh'>Then explain it, and get them to scan</p><p class='quote'>“It's 200 DKK off in total, across your first two Uber Eats orders. They have restaurants and even groceries!”</p>"+_explain[_explain.index("<ol"):],'campaign')
O2=("How do I hand out flyers properly?","<p class='lead'>Every single person gets eye contact, the offer and a flyer in their hand.</p>"+_proper[:_pi]
 +"<p class='lh'>Where to stand</p>"+_b("Where should I stand, and should I keep moving?")
 +"<p class='lh'>Getting more people to take one</p>"+_b("How can I get more people to take a flyer?")+_proper[_pi:],'proper')
O3=("Nobody is taking flyers or using my code. What should I do?",_free(OLDQ["Nobody is taking flyers or using my code. What should I do?"]),'nobody')
O4=("How long is a mission?",OLDQ["How long is a mission supposed to last?"],'mlength')

# ---- 5 Moving spots and help on the spot ----
L1=(MOVEQ[0],_free(MOVEQ[1]),'no-one')
L2=("What does every mission need, to count?","<p class='lead'>These are the client's requirements for every mission. How you organise your mission within them is up to you.</p>"
 "<p class='lh'>Part of the service</p><ul class='checks'><li>Hand out for the whole mission, moving with the flow of people.</li>"
 "<li>Follow the distribution steps, and know the offer by heart (see {ref:pitch}).</li><li>Your campaign jacket on the whole time.</li>"
 "<li>Phone on, app open and location (GPS) on the whole time. Charge your phone before you go, or bring a battery pack, so it doesn't die mid-mission.</li>"
 "<li>Stay on public ground. At a station, stand outside, not inside.</li></ul>"
 "<p class='lh'>Not part of the service</p><ul class='donts'><li>Flyers in letterboxes, on windscreens or anywhere else. Every flyer goes into someone's hand.</li>"
 "<li>Reusing leftover flyers on another mission.</li><li>Smoking, phone calls or music during the mission.</li></ul>"
 "<p class='callout'><strong>We see the scans, sign-ups and orders for every code on your missions</strong>, so great work always shows. See {sec:tracking}.</p>"
 "<p class='lh'>On your own, but never alone</p><p>Every mission is your own. If you're booked at the same place and time as another BA, or a friend (see {ref:friend}), you're each doing your own mission: your results count for you, and theirs for them. Your city's group chat, your team leader, the Oppizi app chat and this guide are always there for you (see <a href='#who-to-message'>who to message</a>).</p>",'rules')
L3=("The weather has turned bad. What should I do?",OLDQ["The weather has turned bad. What should I do?"],'weather')
L4=("The police or a security guard came over. What should I do?",OLDQ["The police or a security guard came over. What should I do?"],'police')

# ---- 6 Pay ----
PAY1=("When will I get paid?","<p class='lead'>On a Friday, two weeks after the week of your missions.</p>"
 "<p>All the missions you do from Monday to Sunday are paid together, not one by one. Missions from Monday 16 to Sunday 22 November, for example, are paid on Friday 4 December. Your invoice shows in the app on the Wednesday before.</p>"
 "<p class='lh'>Work out your pay day</p>{paycalc}{paydiagram}"
 "<ol class='steps'><li><strong>Your week runs Monday to Sunday.</strong> All the missions you do that week are paid together.</li>"
 "<li><strong>When your week ends, count two Fridays.</strong> The second one is your pay day.</li>"
 "<li><strong>Two days before, on the Wednesday,</strong> your invoice shows in the app.</li></ol>"
 "<p class='lh'>Your invoice</p><p>Each invoice lists the missions it covers. <strong>The app shows the Wednesday date, even when it says “Paid”.</strong> That's the day your invoice is made. The money itself is sent on the Friday.</p>"
 "<p>Bonuses come on paydays too, on their own timing: see {ref:howmuch}.</p>",'paid')
PAY2=("How much do I get paid, and what comes on each payday?","<p class='lead'>450 DKK for every completed mission, plus 7.5 DKK for every first-time eater who uses your code.</p>"
 "<div class='money'><div><b>450 DKK</b><span>for every completed mission</span></div><div><b>+ 7.5 DKK</b><span>for every first-time eater who uses your code</span></div></div>"
 "<p><strong>Finished your pack in under 3 hours?</strong> You're still paid in full. Once your pack is handed out, check out and you're paid the full mission amount.</p>"
 "<p class='lh'>What comes on each payday</p><ul class='payin'>"
 "<li><b>450 DKK</b><span><strong>Each mission</strong> you completed in that Monday-to-Sunday week, on the Friday two weeks later.</span></li>"
 "<li><b>7.5 DKK</b><span><strong>Each first-time eater</strong> who used your code. Orders keep counting for 2 weeks after a mission, so one mission's bonus can come over more than one payday (see {ref:bonus}).</span></li>"
 "<li><b>400 DKK</b><span><strong>8 missions in one week</strong>, while that promotion is running. It's paid with the following week's pay (see {ref:six}).</span></li>"
 "<li><b>1,400 kr</b><span><strong>Each friend you refer</strong>, on your next invoice once they've completed 8 missions (see {ref:refer}).</span></li></ul>",'howmuch')
PAY3=("How do bonuses work?","<p class='lead'>7.5 DKK for every person who orders on Uber Eats for the first time using your code, within 2 weeks of your mission.</p>{funnel}"
 "<ul><li><strong>Your bonus window is 2 weeks from your mission.</strong> This is your redemption window. Orders after that don't count towards your bonus. The code itself works until the expiry date printed on the flyer.</li>"
 "<li><strong>They don't have to use it on the day</strong>, but ideally, get them scanning right there with you.</li>"
 "<li><strong>Where to see your numbers:</strong> scans and sign-ups in the app during your mission, first-time eaters after it, as people order with your code.</li></ul>"
 "<p>Because orders keep coming in for 2 weeks, <strong>the bonus for one mission can come over more than one payday</strong>.</p>"
 "<p class='callout'><strong>More scans, sign-ups and orders = bigger bonuses!</strong> Push the QR code and explain the offer clearly.</p>"
 "<p class='lh'>Your invoice shows fewer bonuses than the app?</p><p>You're not missing money. Each payment only covers what's inside its pay window, and the rest comes with a later payment.</p>"
 "<p><strong>Still doesn't add up?</strong> Message us in the Oppizi app chat and we'll check it for you.</p>{msg:invoice}",'bonus')
PAY4=("What do I need to set up to get paid? Does it have to be a Danish bank?","<p class='lead'>Your bank details, in the Profile section of the app, before your first payday. Any EU bank account works.</p>"
 "<ul><li><strong>Any EU bank account works.</strong> It doesn't have to be a Danish bank.</li><li>You're paid by bank transfer, <strong>gross</strong> (before tax), against your <strong>CPR number</strong>.</li></ul>",'setup')
PAY5=("How does tax work, and what about SU?","<p class='lead'>You report your income to SKAT yourself. Oppizi doesn't do it for you.</p>"+_b("How does tax work? Does Oppizi report my income to SKAT?")
 +"<p class='lh'>SU</p><p><strong>Right now, we can't guarantee that SU will accept freelance work.</strong> If you'd like to try to apply, complete 4 missions with us first, then message the Oppizi team in the app chat for next steps.</p>"
 "<p class='fine'>Whether you qualify for SU is decided by SU, not by Oppizi. Check su.dk for your own situation.</p>{msg:su}",'skat')

# ---- 7 Promotions ----
PR1=("How does the 8-mission bonus work?","<p class='lead'>Do 8 missions in one week and get an extra 400 DKK, while the promotion is running.</p>"
 "<ul><li>The week runs <strong>Monday to Sunday</strong>. All 8 missions must fall inside it.</li>"
 "<li><strong>The 400 DKK is paid with the following week's pay</strong>, so a week after those 8 missions themselves are paid. When that is for your week: see {ref:paid}.</li></ul>",'six')
_ref=OLDQ["How do referral bonuses work?"]
PR2=("How do referrals work?","<p class='lead'>Invite a friend through the app. Once they've completed 8 missions, you both get 1,400 kr.</p>"
 +_ref[_ref.index("<figure"):_ref.index("<details class='more'>")]
 +"<ul><li><strong>Yours</strong> is added to your next invoice once your friend has completed 8 missions.</li><li><strong>No limit.</strong> Refer as many friends as you like, and get 1,400 kr for each one who completes 8 missions.*</li>"
 "<li>Once they're in, your friends can invite their own friends too.</li></ul>"
 "<p class='fine'>*The bonus is only paid once each friend has completed 8 missions, and only if they signed up with the number from your invite. Missions count when they're done well, so help your friends get off to a great start and share what works for you.</p>"
 +_ref[_ref.index("<details class='more'>"):],'refer')

# ---- 8 Your results ----
T1=("What results count, and where do I see mine?",OLDQ["What do you track on every mission?"].replace("<p class='lead'>Three results","<p class='lead'>Three results count on every mission",1).replace("</p>","</p>{funnel}",1),'track3')
_flags=_b("What gets a mission flagged?").replace("Flagged automatically","Reviewed automatically").replace("A flag means we take a closer look at that mission","A review means we take a closer look at that mission")
T2=("What does a good mission look like?",OLDQ["What does a good mission look like?"].replace("The first two get a mission flagged automatically. See {ref:flags}.","The first two mean we review that mission automatically. See {ref:flags}."),'good-mission')
T3=("How are missions checked?","<p class='lead'>Every mission is recorded in the app and compared with other missions automatically.</p>"
 +_b("How do you know how my mission went?").replace("<strong>Spot checks.</strong> We also do unannounced spot checks in the field.","<strong>Quality checks.</strong> We also do unannounced quality checks in the field.")
 +"<p class='lh'>What gets a mission reviewed</p><p>A zero, or a whole pack handed out with low numbers, means we review that mission automatically.</p>"+_flags
 +"<p class='lh'>Why we check</p><p>To keep every mission's results strong, and so great work gets noticed. Missions done properly get great results, and because your code is yours alone, those results show.</p><p>Want better numbers? Start with {ref:proper}.</p>",'flags')

def _ho_person(i,scan):
    d=-2*i; p=(2*i)/12; sx=round(600*p,1)   # where this person stands in the still picture (reduced motion)
    has=1 if p>=0.49 else 0; ph=1 if (scan and 0.7<=p<0.95) else 0
    body=["#C7D2FE","#FBCFE8","#BBF7D0","#FDE68A","#BAE6FD","#DDD6FE"][i%6]
    return (f"<g class='ho-p' style='--d:{d}s;--sx:{sx}px;--has:{has};--ph:{ph}'><g transform='translate(70 186)'>"
      f"<line class='ho-leg ho-l1' x1='-4' y1='-20' x2='-6' y2='0'/><line class='ho-leg ho-l2' x1='4' y1='-20' x2='6' y2='0'/>"
      f"<rect class='ho-body' x='-11' y='-50' width='22' height='33' rx='10' style='fill:{body}'/><circle class='ho-head' cx='0' cy='-61' r='10'/>"
      f"<rect class='ho-fl' x='9' y='-36' width='12' height='8' rx='1.5'/>"
      +(f"<g class='ho-ph'><rect x='8' y='-74' width='8' height='13' rx='2'/><text x='12' y='-82'>+1 scan</text></g>" if scan else '')
      +"</g></g>")
HOFIG=("<figure class='ho'><div class='ho-stage'><svg class='ho-svg' viewBox='0 0 640 200' role='img' aria-label='People walk out of the station past a brand ambassador, who stands beside the flow. Every person gets the offer and a flyer in their hand, and some scan the QR code straight away.'>"
  "<line class='ho-gr' x1='0' y1='186' x2='640' y2='186'/>"
  "<g class='ho-st'><rect x='8' y='64' width='86' height='122' rx='6'/><rect class='ho-door' x='44' y='118' width='34' height='68' rx='3'/><rect class='ho-sign' x='18' y='76' width='66' height='22' rx='5'/><text x='51' y='91'>STATION</text></g>"
  "<g class='ho-ba'><g transform='translate(338 172)'>"
  "<line class='ho-leg' x1='-5' y1='-20' x2='-6' y2='0'/><line class='ho-leg' x1='5' y1='-20' x2='6' y2='0'/>"
  "<rect class='ho-babody' x='-13' y='-54' width='26' height='37' rx='11'/><circle class='ho-head' cx='0' cy='-66' r='11'/><path class='ho-hair' d='M-11 -68 a11 11 0 0 1 22 0 q-11 -6 -22 0z'/>"
  "<line class='ho-arm' x1='10' y1='-44' x2='27' y2='-33'/><rect class='ho-bafl' x='25' y='-38' width='12' height='8' rx='1.5'/>"
  "<g class='ho-you'><rect x='-17' y='-98' width='34' height='17' rx='8.5'/><text x='0' y='-86'>YOU</text></g></g></g>"
  "<g class='ho-say'><rect x='366' y='14' width='228' height='44' rx='14'/><path d='M382 58 l-14 18 l26 -18z'/><text x='480' y='33'>Hej! 200 kr. rabat på din</text><text x='480' y='50'>Uber Eats-bestilling.</text></g>"
  +''.join(_ho_person(i,i%2==1) for i in range(6))+
  "</svg></div><figcaption><b>Stand beside the flow. Every person gets the offer and a flyer.</b><span>Some scan right there with you: that's your bonus starting.</span></figcaption></figure>")
_bysec['offer']['intro']=re.sub(r"<figure class=\"fig\">.*?</figure>",lambda m:HOFIG,_bysec['offer']['intro'],count=1,flags=re.S)
assert "class='ho'" in _bysec['offer']['intro']
# ---- zeros are always reviewed (OPJ 19 Nov: make it impossible to miss, on Your results and on Home). Only what the guide already says:
# a zero in any result is reviewed automatically, we follow up, consistently low results are looked at closely
def _zc_rows(bad):
    return ''.join(f"<li><span>{t}</span><b>{'0' if bad else ic('check')}</b></li>" for t in ['Scans','Sign-ups','First-time eaters'])
def ZEROCHECK():
    return ("<section class='zc' aria-label='Every mission is checked'><div class='zc-cards' aria-hidden='true'>"
      f"<div class='zc-card zc-ok'><p class='zc-k'>Mission check</p><ul>{_zc_rows(False)}</ul><p class='zc-st'>{ic('check')}Counts</p></div>"
      f"<div class='zc-card zc-bad'><p class='zc-k'>Mission check</p><ul>{_zc_rows(True)}</ul><p class='zc-st'>{ic('flag')}Reviewed</p><span class='zc-scan'></span></div></div>"
      "<div class='zc-txt'><p class='zc-h'>A zero is always reviewed.</p>"
      "<p>Every mission is checked automatically. <b>0 scans, 0 sign-ups or 0 first-time eaters</b> means we review that mission and follow up with you. "
      "So does a whole pack handed out with low numbers. Repeated zeros, or consistently low results, are looked at closely.</p>"
      "<p class='zc-fix'>Hand out your whole pack properly, saying the offer to every person, and a zero is virtually impossible (see {ref:proper}).</p></div></section>")
FUNNEL2=("<div class='fnl' role='img' aria-label='From flyer to first order: flyer in their hand, they scan the QR code, sign up on Uber Eats, then place their first order, which earns you 7.5 DKK.'>"
  "<span class='fnl-s' style='--i:0'><b>Flyer</b>in their hand</span><i aria-hidden='true'></i><span class='fnl-s' style='--i:1'><b>Scan</b>the QR code</span><i aria-hidden='true'></i>"
  "<span class='fnl-s' style='--i:2'><b>Sign-up</b>on Uber Eats</span><i aria-hidden='true'></i><span class='fnl-s fnl-win' style='--i:3'><b>First order</b>+7.5 DKK for you</span></div>")
def ZEROCHECK_HOME():
    return ("<a class='zch' href='#tracking'><span class='zch-0s' aria-hidden='true'><span><b>0</b>scans</span><span><b>0</b>sign-ups</span><span><b>0</b>first-time eaters</span></span>"
      "<span class='zch-t'><b>A zero is always reviewed.</b><span>Every mission is checked automatically, and we follow up on every zero.</span></span>"
      f"<span class='zch-go'>What counts{ic('right')}</span></a>")
NEWQ={'booking':[B1,B5,B3,B4],'pickups':[P1,P2,P3,P4],'check-in':[C3,C1,C2,C4],'offer':[O1,O2,O3,O4],'location':[L1,L2,L3,L4],
      'pay':[PAY1,PAY2,PAY3,PAY4,PAY5],'promotions':[PR1,PR2],'tracking':[T1,T2,T3]}
NEWID={B5[0]:'with-a-friend',B1[0]:'when-to-book',B2[0]:'no-missions',B3[0]:'change-a-mission',B4[0]:'cant-log-in',P1[0]:'pickup-times',P2[0]:'scan-packs',P3[0]:'cant-make-pickup',P4[0]:'packs-and-jacket',
  C1[0]:'cant-check-in',C2[0]:'check-in-times',C3[0]:'how-to-check-in',C4[0]:'check-out',O1[0]:'the-offer',O2[0]:'hand-out',O3[0]:'nobody-taking',O4[0]:'mission-length',
  L1[0]:'move-spot',L2[0]:'what-counts',L3[0]:'bad-weather',L4[0]:'police-security',PAY1[0]:'when-paid',PAY2[0]:'how-much',PAY3[0]:'bonuses',PAY4[0]:'bank-details',PAY5[0]:'tax-and-su',
  PR1[0]:'weekly-bonus',PR2[0]:'referrals',T1[0]:'your-results',T2[0]:'good-mission',T3[0]:'how-checked'}
FEATURE={'move-spot'}   # shown first, highlighted, above the topic's steps (manual check-in no longer: OPJ 26 Nov, the normal check-in comes first)
REF_ALIAS=[('fullpay','howmuch'),('invoices','paid'),('window','bonus'),('split','bonus'),('pitch','campaign'),('tell','campaign'),('stand','proper'),
  ('nocodes','noanswer'),('no-mission','book'),('how-track','flags'),('book-pickup','pickup-times'),('su','skat')]
# every question from v88 points at the answer that now holds its words (old links and old wording in the code keep working)
for _t,_n in [("Can I choose my own hours and where I work?",B1),("Can I choose the exact area I work in?",B1),("When are new missions released?",B1),("How many missions can I book?",B1),
  ("Can I book a mission for today or tomorrow?",B1),("How far in advance can I book?",B1),("Why can't I see any missions in the app?",B1),("There's no mission at the time or place I want. Can you add one?",B1),(B2[0],B1),
  ("I can't make a mission I've booked. What should I do?",B3),("I'm unwell and can't work. What should I do?",B3),
  ("Do I need to book a pickup slot?",P1),("Where is the pickup, and how do I find it?",P1),("How long is the pickup window?",P1),("Can I go to any pickup?",P1),
  ("What will I collect, and what should I bring?",P4),("When and where do I get my uniform?",P4),("Can I collect my packs over two pickups?",P3),
  ("How many packs do I need per mission?",P4),("What happens if I lose a pack?",P4),("I'm leaving Oppizi. What do I need to return?",P4),
  ("What are the rules during a mission?",L2),("Will I be working on my own?",L2),("Can I take a break during a mission?",L2),
  ("How early or late can I check in?",C2),("Why does the app say “There are no flyer codes available”?",C1),("Manual check-in: I can't check in and no one is answering. What now?",C1),("How do I check in, step by step?",C3),("Weekend manual check-in: I can't check in and no one is answering. What now?",C1),
  ("When should I check out?",C4),("My flyers ran out early. Is that OK?",C4),("How do I check out?",C4),("What should I do with any leftover flyers?",C4),("I forgot to check out, or my phone died. What should I do?",C4),
  ("How long is a mission supposed to last?",O4),("What exactly is the offer?",O1),("How do I announce the offer?",O1),("How do I explain the offer and get people to scan?",O1),
  ("What does proper distribution look like?",O2),("Where should I stand, and should I keep moving?",O2),("How can I get more people to take a flyer?",O2),
  ("How much do I get paid?",PAY2),("My invoice shows fewer bonuses than the app. Am I missing money?",PAY3),("What do I need to set up to get paid?",PAY4),
  ("How does tax work? Does Oppizi report my income to SKAT?",PAY5),("I need proof of my work for SU. Can Oppizi help?",PAY5),
  ("How do referral bonuses work?",PR2),("Can I refer more than one person?",PR2),("Does my friend get 1,400 kr too?",PR2),
  ("What do you track on every mission?",T1),("How do you know how my mission went?",T3),("What gets a mission flagged?",T3),("Why do you track all this?",T3)]:
    if _t!=_n[0]: TITLE_ALIAS[_t]=_n[0]
TITLE_ALIAS["Is there a bonus for doing more missions?"]=PR1[0]
for _sid,_qs in NEWQ.items():
    _bysec[_sid]['qs']=_qs
    for _q in _qs: AID_FIX[_q[0]]=NEWID[_q[0]]
_bysec['check-in']['intro']=''
_bysec['location'].update(ix='Moving spots and help on the spot',title='Moving spots and help on the spot',key="Quiet spot? Move to where the people are.",
  sub="What to do when your spot goes quiet, the weather turns or security comes over, and what every mission needs to count.")
_bysec['offer'].update(key="Every person, every time.")
_bysec['pay'].update(key="Each week of missions is paid together, on a Friday two weeks later.",sub="450 DKK per mission, plus 7.5 DKK for every first-time eater who uses your code.")
_bysec['pickups'].update(sub="Book first, then come to any pickup in your city. No scan, no check-in.")
_bysec['tracking'].update(title='Your results',key="Every mission is checked. A zero is always reviewed.",
  sub="Three results count on every mission, and every mission is compared automatically. Here's exactly what we look at, so there are no surprises.",
  intro='{zerocheck}')
# the steps at the top of each topic: (title, what to do, [tips]). Tips are the \"Collecting several packs? Bring a trolley\" kind of thing
GUIDES={
 'booking':("How booking works",[("Missions are posted every Tuesday","Every week on Tuesday, for the coming week, under Browse Missions. The Oppizi team posts a reminder in your city's group chat.",["Keep the app's notifications on, so you never miss new missions."]),
   ("Book as far ahead as you can","Ideally next week's by Friday. Up to 3 a day, 21 a week, and up to 2 weeks ahead.",["Today or tomorrow is fine too, if you can get your packs first."]),
   ("Then collect all your packs","Your packs are matched to the missions you've booked. Collect them all at one pickup (see {ref:pickup-times}).",["Plans change? Send a change request as early as you can (see {ref:cantmake})."])]),
 'pickups':("How to collect your packs",[("Book first, then pick a pickup","Your packs are matched to the missions you've booked. Then come to any pickup on your city's schedule. There's no slot to book.",["Coming? Give the pickup notice a thumbs up, so your team leader expects you."]),
   ("Come any time in the hour","Each pickup is a one-hour window. When you arrive, call or text your team leader and they'll come and meet you.",["Need to come a bit earlier or later? Ask your team leader."]),
   ("Collect a pack for every mission","One brand-new, unopened pack per mission.",["Collecting several packs? Bring a rolling suitcase or trolley.","First pickup? You also collect your campaign jacket, in your size."]),
   ("Scan every pack before you leave","In the app's Pickup tab. No scan, no check-in.",["Won't scan? Try it with your team leader, then see {ref:scanpacks}."])]),
 'offer':("Every person, every time",[("Stand beside the flow","Find where people are coming from, and stand right beside the flow, not in their way.",["A narrow spot with a steady flow is ideal."]),
   ("Eye contact, smile, say the offer","Say it before they reach you, as you hand it over, and after.",["<span lang='da'>“Hej! 200 kr. rabat på din Uber Eats-bestilling.”</span> Danish gets far more attention."]),
   ("Arm out, flyer face up","Straight out towards them, and hold it a moment longer. Go to them, every time.",["Go for the first person in a group. The rest usually follow."]),
   ("Get them to scan, then next","The QR code opens Uber Eats with the code added. Then straight on to the next person.",["Someone says no? Move straight on. It's never personal."])]),
}
NEW_ORDER=['booking','pickups','check-in','offer','location','pay','promotions','tracking']
PHASES=[('Before your mission','Book and pick up your packs',['booking','pickups']),
        ('On your mission','Check in, hand out, and help on the spot',['check-in','offer','location']),
        ('After your mission','Get paid, earn more, see your results',['pay','promotions','tracking'])]
SECTIONS=[_bysec[i] for i in NEW_ORDER]
for _s in SECTIONS:
    for _q in _s['qs']: assert _q[1].lstrip().startswith("<p class='lead"), _q[0]
