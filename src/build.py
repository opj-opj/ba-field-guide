import json,html,re,urllib.parse
import os
PREVIEW=os.environ.get('PREVIEW','1')!='0'   # set again below; needed early for preview-only content
S=json.load(open('svgs.json'))
def fig(key,cap):
    return f'<figure class="fig"><div class="fig-scroll">{S[key]}</div><figcaption>{cap}</figcaption></figure>'
def img(src,alt,cap,w,h):
    return f'<figure class="fig"><img src="{src}" alt="{alt}" width="{w}" height="{h}"><figcaption>{cap}</figcaption></figure>'

READ=[("Moving around to find the flow of people is what makes a mission count.","The check-in pin is only for checking in. After that, go wherever the people are, even outside the circle."),
("Quiet spot? Post in the group chat and move.","Don't wait for a reply."),
("Don't wait for people to come to you.","Make eye contact and hand them the flyer while you say the offer."),
("Scan every pack in the Pickup tab when you collect it.","An unscanned pack can't be used to check in."),
("Check out when your pack is empty or after 3 hours,","whichever comes first."),
("Paid on a Friday, two weeks after the week of your missions.","Your invoice shows in the app on the Wednesday before."),
("Your bonus comes from first-time eaters","who use your code up to 2 weeks after your mission.")]

NOTIF=("<figure class='notif-fig'><div class='notif' role='img' aria-label='Phone notification from the Oppizi app: Everything Ok? We have noticed you are leaving the designated distribution area.'>"
"<div class='n-head'><span class='n-icon' aria-hidden='true'></span><span>Oppizi · now</span></div><p class='n-title'>Everything Ok?</p>"
"<p class='n-body'>Hi [your name]<br>We have noticed you are leaving the designated distribution area &amp; wanted to ensure everything is ok. If you have any issues, please feel free to contact your city manager.</p>"
"<span class='n-stamp'>OK to ignore once you've messaged the group</span></div>"
"<figcaption>The message the app sends when you walk outside the red circle. It can keep coming back while you're outside it.</figcaption></figure>")

THEY_ASK=[("What is Uber Eats?","A food delivery app. You can order from restaurants, and even groceries."),
("What restaurants are on it?","Loads of places! Download the app and take a look."),
("How does the 200 DKK work?","It's 200 DKK off in total, across your first two orders."),
("Who can use it?","New customers only: people ordering on Uber Eats for the first time."),
("Is there a minimum order?","Yes, 150 DKK on every order."),
("When does it expire?","31 March 2027."),
("How do I use it?","Scan the QR code. It opens Uber Eats so you can sign up, and the promo code is added to your profile, ready to order! You can also sign up on Uber Eats first, then type the long code from the flyer (letters and numbers) into the Promotions section.")]
def dl(rows,h1,h2):
    return f"<dl class='ask'><div class='ask-h' aria-hidden='true'><span>{h1}</span><span>{h2}</span></div>"+''.join(f"<div><dt>{q}</dt><dd>{a}</dd></div>" for q,a in rows)+"</dl>"
CAMPAIGN=("<div class='win'><div class='win-bar'><span class='win-q' aria-hidden='true'>?</span><span class='win-t'>This campaign</span><span class='win-c'>Uber Eats · Denmark</span></div>"
"<div class='win-in'><div class='win-offer'><p class='win-hook'><b>200 DKK</b> off Uber Eats</p>"
"<ul class='win-tags'><li>Across the first 2 orders</li><li>New customers only</li><li>150 DKK minimum, every order</li><li>Expires 31 March 2027</li></ul></div>"
"<p class='win-h'>When people ask you</p>"+dl(THEY_ASK,"They ask","You say")+
"</div></div>")

QR=open('qr.svg.txt').read()
PICKUP_ART=("<figure class='pk'><ol class='pk-flow'>"
"<li class='pk-step'><div class='pk-art' aria-hidden='true'><div class='ph'><div class='ph-top'><span class='ph-av'></span><span class='ph-hi'>Hello!</span></div><ul class='ph-menu'><li>Availability</li><li>Browse Missions</li><li>My Missions</li><li class='on'>Pickup<span class='tap'></span></li><li>Chat</li><li>Settings</li></ul></div></div>"
"<div class='pk-txt'><span class='pk-n'>1</span><b>Open the Oppizi app</b><span>In the tabs on the left, tap <strong>Pickup</strong>.</span></div></li>"
"<li class='pk-step'><div class='pk-art' aria-hidden='true'><div class='pack'><div class='pack-face'><i></i><i></i></div><div class='pack-band'><span class='scan'>"+QR+"</span></div></div></div>"
"<div class='pk-txt'><span class='pk-n'>2</span><b>Scan the QR code on the pack</b><span>Hold your phone right up close.</span></div></li>"
"<li class='pk-step'><div class='pk-art' aria-hidden='true'><div class='stack'><span class='mini'><span class='ok'></span></span><span class='mini'><span class='ok'></span></span><span class='mini'><span class='ok'></span></span></div></div>"
"<div class='pk-txt'><span class='pk-n'>3</span><b>Do it for every pack</b><span>Once per pack, before your mission. At check-in, pick that pack's code.</span></div></li>"
"</ol></figure>")

# street video for Handing Out Flyers: cropped, graded, other brand's shirt logo blurred, steps from this guide
VIDEO=("<figure class='vid'><div class='vid-f'><video src='flyering-how.mp4' poster='flyering-how.jpg' controls playsinline muted loop preload='none' width='720' height='1080'"
 " aria-label='Video: how handing out flyers looks on the street, in five steps'></video></div>"
 "<figcaption><b>Watch: how it looks on the street</b><span>22 seconds, no sound needed.</span></figcaption></figure>")
SECTIONS=[
dict(id="location",ix="Mission location",cls="k4",short="Location",title="Mission location: find the people",key="Find the people. That's the job.",sub="The pin is only for checking in. If it's quiet, move. You don't need permission.",intro="",qs=[
("There is no one at my location. What should I do?","<p class='lead big'>Move! Noticing a quiet spot is exactly the right call. It happens to everyone, and the fix is simple:</p><ul><li><strong>Never wait more than 20 minutes.</strong> If you've been there 20 minutes and there's still no one, post a quick message in the group chat (“It's quiet here, moving to ___”) and go straight away. <strong>No need to wait for a reply.</strong></li><li>Head somewhere you know is busy. You know the area, so use it!</li><li>Stuck for ideas? Message us and we'll point you somewhere good.</li></ul>{msg:moving}"+fig('location','The red circle is the area around the check-in point where we think it might be busy. The pin itself is just for checking in, and it isn’t always the perfect spot.')+"<p class='callout'><strong>Your job is to assess the scene and move to where the people are.</strong> Keep moving for the whole mission. When a spot goes quiet, move on. You know your city, so trust your instincts.</p>","no-one"),
("My spot is dead. Can you move my mission somewhere else?","<p class='lead'>We can't move the pin once a mission is live, but you can move, and we really want you to.</p><p><strong>Never stay in a dead spot. 20 minutes is the absolute maximum.</strong> Text the group chat and head somewhere busier nearby.</p>"),
("Do I need to stay at the check-in pin the whole time?","<p class='lead'>No! The pin is only for checking in.</p><p>After that, the whole area is yours. Walk to wherever the people are.</p>"),
("Am I allowed to leave the red circle?","<p class='lead'>Yes, absolutely.</p><p>When you walk outside the circle, the app sends you an “Everything Ok?” message like this one:</p>"+NOTIF+"<p class='callout'><strong>Once you've sent a message in the group chat letting us know, move around to find the flow of people and ignore this message.</strong> You're doing the right thing.</p>{msg:moving}"),
("How far from the pin can I go?","<p class='lead'>Anywhere in the same area.</p><p>Just don't cross town unless you really have to. Use your judgement. We trust you.</p>"),
]),
dict(id="booking",cls="k1",short="Booking",title="Booking missions",key="Book, book ahead, and keep us in the loop.",sub="Missions are posted every week on Tuesday, for the coming week. Book as far ahead as you can, ideally by Friday. Up to 3 a day, 21 a week. The more you book, the more you earn.",intro="",qs=[
("Can I choose my own hours and where I work?","<p class='lead'>Yes! It's up to you to create your own schedule based on your availability.</p><ol class='steps'><li><strong>Book as far ahead as you can, ideally by Friday.</strong> New missions for the coming week are posted every Tuesday in the Oppizi app, across your city. Book them as soon as they're out. You can still add missions later, even the day before, if you can get your packs first.</li><li><strong>Ideally, collect the packs for all of them at one pickup.</strong> Bring a small trolley or wheelie bag if it's a lot. See your city's pickup times in {ref:pickup-times}.</li><li><strong>Keep your app notifications on</strong> so you don't miss any new missions.</li></ol>"),
("Can I choose the exact area I work in?","<p class='lead'>You choose which missions you book. The areas themselves are set by Oppizi together with our client.</p><p>Browse the list of available missions and pick the ones that work best for you. Check the date, time and location, so each one fits your schedule and is easy for you to get to.</p><p>Once you're there, you're free to move around the area to find the flow of people (see {ref:no-one}).</p><p class='callout'><strong>Know a great spot that isn't in the app?</strong> Feel free to suggest new locations for us to add to the platform!</p>{msg:suggest}"),
("When are new missions released?","<p class='lead'>Every Tuesday, for the coming week.</p><p>They're in the app under Browse Missions, and the Oppizi team posts a reminder in your city's group chat when they're out.</p><p class='callout'><strong>Ideally, book next week's missions by Friday.</strong> That gives you time to collect all your packs before the week starts.</p><p>You can still add missions later, even the day before, if you can get your packs first.</p>"),
("How many missions can I book?","<p class='lead'>Up to 3 a day, 7 days a week. That's 21 a week.</p>"),
("Can I book a mission for today or tomorrow?","<p class='lead'>Yes!</p><p>If you have enough packs to cover them, or can collect more in time, then please do!</p>"),
("How far in advance can I book?","<p class='lead'>As far ahead as missions are available, up to 2 weeks.</p><p><strong>Go ahead and book any missions you'd like to do</strong>, as many as you can, as early as you can. Then come to one pickup and collect the packs for all of them (see {ref:pickup-times}).</p>"),
("I can't log in to the Oppizi app. What should I do?","<p class='lead'>Work through these steps, trying to log in again after each one:</p><ol class='steps'><li><strong>Check your email and password.</strong> Forgotten your password? Tap <strong>Forgot Password</strong> to reset it.</li><li><strong>Check your internet connection.</strong> Switch to a different network or restart your Wi-Fi.</li><li><strong>Update the app</strong> to the latest version.</li><li><strong>Restart your phone.</strong></li><li><strong><a href='#contact'>Still stuck?</a></strong> Message or call your team leader and we'll fix it.</li></ol>{msg:login}"),
("Why can't I see any missions in the app?","<p class='lead'>Check your Availability in the app.</p><p>You only see missions in the times you've marked as free.</p><p><strong>Still nothing?</strong> All the missions may already be booked. See {ref:no-mission}.</p>"),
("There's no mission at the time or place I want. Can you add one?","<p class='lead'>Message us in the Oppizi app chat, or your team leader, with the date, time and location you want.</p><p>We'll get it booked for you.</p>{msg:mission}","no-mission"),
("I can't make a mission I've booked. What should I do?","<p class='lead'>Send your team leader a change request as early as possible, with the new day and time you'd like instead.</p>{changepolicy}<p class='msg-intro'>Copy this, fill in the [brackets] and send it to your team leader:</p>{msg:cantmake:open}{urgent}"),
("I'm unwell and can't work. What should I do?","<p class='lead'>Let us know as soon as you can, and we'll reschedule your mission.</p>{changepolicy}<p class='msg-intro'>Copy this, fill in the [brackets] and send it to your team leader. Rest up and get well soon!</p>{msg:sick:open}"),
]),
dict(id="pickups",cls="k2",short="Pickups",title="Pickups and packs",key="Scan every pack the moment you get it.",sub="No scan, no check-in. Your team leader is there to help at every pickup.",intro="",qs=[
("When and where are the pickups in my city?","<p class='lead'>These are your city's set pickup times. You can come to any of them.</p><p><strong>Always check your city's WhatsApp group chat too.</strong> The times can change slightly depending on the week and the team's needs, and your team leader pins the week's pickups there, then posts a pickup notice on the day or the day before. Plan ahead and attend one of them.</p>{citycard}","pickup-times"),
("Do I need to book a pickup slot?","<p class='lead'>No. Just book your missions.</p><p>Then come to any pickup on your city's schedule (see {ref:pickup-times}) and collect the packs for all of them. Can't make any of the times? See {ref:no-slot}.</p>","book-pickup"),
("Where is the pickup, and how do I find it?","<p class='lead'>The address is on your city's pickup schedule ({ref:pickup-times}) and in the info section of your city's group chat.</p><p>When you get there, call or text your team leader and they'll come and meet you.</p>"),
("How long is the pickup window?","<p class='lead'>It's the one-hour window you have to collect your packs.</p><p>Need to come slightly earlier or later? Tell your team leader. They may be able to open earlier or stay longer.</p>"),
("What will I collect, and what should I bring?","<p class='lead'>You collect your packs: one pack for each mission.</p><ul><li><strong>First pickup?</strong> You also collect your team jacket (see {ref:uniform}).</li><li><strong>Collecting several packs?</strong> Bring a rolling suitcase or trolley.</li></ul>"),
("When and where do I get my uniform?","<p class='lead'>At the warehouse, when you collect the packs for your first missions.</p><p>Your team leader will give you a jacket in your size, along with the packs you need for your first round of upcoming missions.</p>","uniform"),
("None of the pickup times work for me. What should I do?","<p class='lead'>Check every pickup on your city's schedule first, and plan your week around one of them.</p><p>Genuinely can't make any of them? Tell your team leader as early as you can, before your missions. Book your missions, then fill this in and send it to your team leader directly, and they'll see what they can do.</p>{pickupform}","no-slot"),
("Can I go to any pickup?","<p class='lead'>Yes, absolutely.</p><p>Go to whichever one on your city's schedule suits you best. Just give the pickup notice a thumbs up so your team leader knows you're coming.</p>"),
("Can I collect my packs over two pickups?","<p class='lead'>Yes, if you need to. Ideally, collect them all at one pickup.</p><p>If it's a lot to carry, bring a small trolley or wheelie bag. If you still can't take them all in one go, come back to a second pickup for the rest.</p>"),
("How do I scan my packs into the app?","<p class='lead'>Scan each one into the app as soon as you get it. Go into the Oppizi app, tap the Pickup tab in the menu on the left, and scan the QR code on the pack.</p>"+PICKUP_ART+"<p>If a pack isn't scanned, it isn't assigned to you and you can't check in with it.</p><p class='callout'><strong>Still won't scan, even after trying with your team leader?</strong> Send a photo of each pack you collected in the Oppizi app chat, and we'll assign them to you manually.</p>{msg:scan}{urgent}"),
("How many packs do I need per mission?","<p class='lead'>One brand-new, unopened pack per mission.</p><p>1 pack = 1 mission. Never reuse leftover flyers.</p>"),
("What happens if I lose a pack?","<p class='lead'>A lost pack is deducted from your pay: 500 DKK per pack.</p><p>Keep your packs somewhere safe until your missions.</p>"),
("I'm leaving Oppizi. What do I need to return?","<p class='lead'>Arrange to return any remaining packs and your jacket to your team leader.</p><p>Anything you don't return is deducted from your pay, and that's something we really don't want to have to do!</p>{msg:leaving}"),
]),
dict(id="check-in",cls="k3",short="Check in & out",title="Checking in and out",key="Check in on time, check out when you're done.",sub="Check in from 20 minutes before your start time up to 30 minutes after. Check out when your pack is empty or after 3 hours.",intro="",qs=[
("How early or late can I check in?","<p class='lead'>From 20 minutes before your start time up to 30 minutes after.</p><ul><li>More than 30 minutes late and the mission is cancelled.</li><li>Your 3 hours start when you check in.</li><li>Need your time adjusted? Message us.</li></ul>{urgent}"),
("How do I check in, step by step?","<ol class='steps'><li>Go to your location. You must be <strong>within 100 meters of the pin</strong>.</li><li>Tap <strong>Check in</strong>.</li><li>Take a photo of the <strong>whole, unopened pack</strong>.</li><li>Open it and take a photo of the <strong>opened pack with the code clearly visible</strong>.</li><li><strong>Select the matching pack code</strong>.</li><li>Take a <strong>selfie wearing the jacket</strong>, face visible, at your location.</li></ol>"),
("Why does the app say “There are no flyer codes available”?","<p class='lead'>Your pack isn't scanned in yet. Fix it like this:</p><ol class='steps'><li>Go to the <strong>Pickup</strong> tab and scan the QR code on your pack. If it won't pick up, hold your phone right up close.</li><li><strong>Close the app completely</strong> and open it again.</li><li>Start your check-in again.</li></ol><p><strong>Still not working, or the Pickup tab won't scan?</strong> Message us in the Oppizi app chat, or call your team leader, and we'll help you.</p>{msg:checkin}{urgent}"),
("Weekend manual check-in: I can't check in and no one is answering. What now?","<p>This is rare, usually only at weekends or on holidays, when no one answers in the Oppizi app chat and you can't reach your team leader.</p>{manual}","noanswer"),
("When should I check out?","<p class='lead'>When your pack is empty or after 3 hours, whichever comes first.</p>"),
("My flyers ran out early. Is that OK?","<p class='lead'>Yes, of course! Check out as normal once you've handed them all out.</p>"),
("How do I check out?","<ol class='steps'><li>Tap <strong>Check out</strong> in the app.</li><li>Enter <strong>how many flyers you have left</strong>, if you have any. Hopefully you don't!</li></ol>"),
("What should I do with any leftover flyers?","<p class='lead'>Hold on to them and give them to your team leader at your next pickup.</p><p>Don't use them on another mission.</p>"),
("I forgot to check out, or my phone died. What should I do?","<p class='lead'>Don't worry. Message us in the Oppizi app chat, or your team leader, as soon as possible with the time you actually finished.</p><p>We'll check you out manually and make sure your time is recorded correctly.</p>{msg:checkout}<p><strong>Next time:</strong> double-check that you've checked in at the start and checked out at the end, and charge your phone before every mission.</p>"),
]),
dict(id="campaign",ix="The offer and what to say",cls="k7",short="The offer",title="The offer and what to say",key="200 DKK off Uber Eats. That's your hook.",sub="Everything about this campaign's offer in one place, plus exactly what to say.",intro="",qs=[
("What exactly is the offer?",CAMPAIGN,"campaign"),
("How do I announce the offer?","<p class='lead'>Learn this line by heart and say it to every single person, even if you don't speak Danish:</p><div class='pitch'><p class='da' lang='da'>Hej! 200 kr. rabat på din Uber Eats-bestilling.</p><p class='en'>Hi! 200 DKK off your Uber Eats order.</p><p class='say'><span>Say it like this</span> Hai! To hun-dra kroh-na ra-bat pon deen oo-ber Eats be-<b>STIL</b>-ing.</p></div><p><strong>This is your hook: 200 DKK off Uber Eats.</strong> Once you've got their attention, explain how it's applied (see {ref:tell}). Say it over and over until it runs like clockwork.</p>","pitch"),
("How do I explain the offer and get people to scan?","<p class='lead'>Keep it short, then get them to scan the QR code.</p><p class='quote'>“It's 200 DKK off in total, across your first two Uber Eats orders. They have restaurants and even groceries!”</p><ol class='steps'><li><strong>Get them to scan the QR code.</strong> That's always the best way. It opens Uber Eats so they can sign up, and the promo code is added to their profile, ready to order.</li><li><strong>Hesitant to scan?</strong> Pull out your phone and show them: it just opens Uber Eats to sign up.</li><li><strong>Still won't scan?</strong> Only then, tell them they can sign up on Uber Eats and type the long code from the flyer (letters and numbers) into the Promotions section.</li></ol><p>More questions from people? The answers are in the campaign card ({ref:campaign}).</p>","tell"),
]),
dict(id="handing-out",cls="k5",short="Handing out",title="Handing out flyers",key="Make every mission count.",sub="Smile, say the offer, hand it over. Every person, every time.",
intro="<p class='intro'><strong>Don't be shy. Go to every person, say the offer and put a flyer in their hand.</strong> It's a free discount on a food delivery app everyone knows. Honestly, you're doing them a favour.</p>"+fig('drawing','People filtering out of the station: one flyer each, person to person.')+VIDEO,qs=[
("What does proper distribution look like?","<p class='lead'>Every single person gets eye contact, the offer and a flyer in their hand.</p><ol class='steps'><li><strong>Make eye contact and smile first</strong>, then offer.</li><li><strong>Announce the offer before they reach you, as you hand it over, and after.</strong> Don't wait, just keep saying it.</li><li><strong>When they're close, extend your arm fully</strong>, straight out towards them, not at an angle, so the flyer is easy to take.</li><li><strong>Hold the flyer face up</strong> so they can read the offer.</li><li><strong>Keep it held out a moment longer.</strong> Pulling your arm back too quickly loses people. Be persistent, never pushy.</li><li><strong>Move straight on to the next person.</strong> Don't let anyone pass without offering them one.</li></ol><p><strong>Who gets one? Everyone.</strong> Our main target is people aged about 18 to 40, and people in their 50s too, but never skip anyone because of their age. Get everyone interested by announcing the offer and explaining what it is (see {ref:tell}).</p>","proper"),
("Where's the best place to stand?","<p class='lead'>Find the flow of people first, then stand right beside it, not in their way.</p><p>Picture yourself right by the station exit where people file out: they filter out past you, and you hand a flyer to each one as they walk by, then to everyone behind them in the line.</p><ul><li><strong>Look all around you</strong> to see where people are coming from, and be ready before they reach you.</li><li>A narrow spot with a steady flow is ideal, because people pass close to you.</li><li>Face the direction people are coming from, and stand where you're clearly visible.</li><li>In wider spaces, use the same technique but keep moving: float around, walk up to people and groups as they pass, smile and go person to person.</li></ul>","stand"),
("Should I stay in one spot or keep moving?","<p class='lead'>No. Keep adjusting to wherever the footfall is strongest.</p><p>Small changes to where you stand and when you offer make a big difference to how fast your pack goes. In some spots, moving around is the key to success.</p>"),
("How can I get more people to take a flyer?","<ul><li><strong>Go for the first person in a group or queue.</strong> People copy each other. Once the first person takes a flyer, the people behind them usually will too.</li><li><strong>Announce the offer, ideally in Danish.</strong> It gets much more attention.</li><li><strong>Smile, be confident and friendly.</strong></li></ul>"),
("Someone said no. What should I do?","<p class='lead'>Move straight on to the next person.</p><p>Don't take it personally. Stay persistent and keep announcing the offer.</p>"),
("Nobody is taking flyers or scanning. What should I do?","<p class='lead'>Honestly, that almost never happens.</p><p>Even in spots with hardly any foot traffic, it's virtually impossible to hand out nothing and get no scans or sign-ups. Your numbers might dip a little while you look for a better spot, and that's normal.</p><p><strong>Stay positive and keep going. Perseverance is part of the job.</strong> Once you've moved somewhere busier (see {ref:no-one}), carry on as normal. You'll still hand out plenty and get people scanning, signing up and using your code.</p><p class='fine'>If a mission ends with no scans or sign-ups at all, we'll follow up with you to check everything went as expected.</p>"),
("What if nobody uses my code?","<p class='lead'>If you hand out your whole pack properly, that's virtually impossible.</p><p>Properly means doing these three things for every single person:</p><ul class='checks'><li>Announce the offer.</li><li>Make eye contact.</li><li>Hand them a flyer.</li></ul><p>See {ref:proper} for the full technique. And remember, your bonus counts their orders for 2 weeks after your mission, so they don't have to order on the day (see {ref:window}).</p>"),
("What are the most common mistakes to avoid?","<ul class='donts'><li><strong>Standing still and waiting for people to ask for a flyer.</strong> They won't. You go to them, every time.</li><li><strong>Handing out flyers without saying the offer.</strong> Announce it to every single person.</li><li><strong>Letting people walk past.</strong> Offer one to everyone.</li><li><strong>Pulling your arm back too quickly.</strong> Hold the flyer out a moment longer.</li></ul>"),
]),
dict(id="rules",cls="k6",short="Rules",title="Mission rules",key="Look the part and stay connected.",sub="Uniform on, phone on, location tracking on. Work the whole mission.",intro="",qs=[
("What are the rules during a mission?","<p class='lh'>Always</p><ul class='checks'><li>Work continuously for the whole mission, moving with the flow of people.</li><li>Follow the distribution instructions and know the pitch by heart (see {ref:pitch}).</li><li>Uniform on the whole time.</li><li>Phone on, app open and location tracking (GPS) on the whole time.</li><li>Charge your phone before you go, or bring a battery pack so it doesn't die mid-mission. You'll need battery and internet the whole time.</li><li>Stay on public ground. At a station, stand outside, not inside.</li></ul><p class='lh'>Never</p><ul class='donts'><li>Put flyers in letterboxes, on windscreens or anywhere else. Every flyer goes into someone's hand.</li><li>Reuse leftover flyers on another mission.</li><li>Smoke, take phone calls or play music.</li></ul><p class='callout'><strong>We see the scans, sign-ups and orders for every code on your missions</strong>, so great work always shows. See <a href='#tracking'>Performance &amp; Tracking</a> for exactly what we track.</p>"),
("Will I be working on my own?","<p class='lead'>Yes, every mission is your own. But you're never alone.</p><p>Once in a blue moon, you might be booked at the same place and time as another BA. Even then, you're each doing your own mission: your results count for you, and theirs for them.</p><p class='lh'>Always there for you</p><ul class='checks'><li>The Oppizi app chat</li><li>Your team leader</li><li>Your city's group chat</li><li>This guide, any time</li></ul><p>Not sure who to message? See <a href='#who-to-message'>who to message for what</a>.</p>"),
("Can I take a break during a mission?","<p class='lead'>Yes, one 10-minute break.</p><p>Just tell your team leader when you start and when you finish.</p>{msg:break}"),
("The weather has turned bad. What should I do?","<p class='lead'>Tell us in the group chat straight away. Your safety comes first.</p><p>Depending on the weather and how far into the mission you are, we'll do one of these:</p><ul><li><strong>Move</strong> your mission to another time.</li><li><strong>Cancel</strong> it.</li><li><strong>End it early</strong> and pay you for the part you've done.</li></ul><p><strong>Just a short shower?</strong> You can wait it out. Use your best judgement.</p>{msg:weather}"),
("The police or a security guard came over. What should I do?","<p class='lead'>Stay calm, be respectful, and move. Don't stress!</p><p>Usually it just means you've wandered onto private land by mistake. Walk to an area that's clear and carry on.</p><ul><li>Follow any instructions they give you.</li><li>Stay friendly and never argue, so the situation doesn't escalate.</li><li>Not sure what to do? Message or call your team leader right away and they'll help you.</li></ul>"),
]),
dict(id="pay",cls="k8",short="Pay",title="Pay and bonuses",key="Paid on the second Friday after the week you work.",sub="450 DKK per mission, plus 7.5 DKK for every first-time eater who uses your code.",note="<b>Upload your bank details in the app</b>, in the Profile section, before your first payday. Any EU bank account works.",intro="",qs=[
("When will I get paid?","<p class='lead'>On the second Friday after the week you work.</p><ol class='steps'><li><strong>Your week runs Monday to Sunday.</strong> All the missions you do that week are paid together, not one by one.</li><li><strong>When your week ends, count two Fridays.</strong> The first Friday isn\u2019t payday yet. The second Friday is: that\u2019s when the money is sent to your bank.</li><li><strong>Two days before payday, on the Wednesday,</strong> your invoice shows in the app.</li></ol>{paydiagram}<p class='lh'>Your invoice</p><p>Your invoice for a week of missions shows in the app on the Wednesday, two days before the money is sent on the Friday. Each invoice lists the missions it covers.</p><p><strong>The app shows the Wednesday date, even when it says \u201cPaid\u201d.</strong> That\u2019s the day your invoice is made. The money itself is sent on the Friday.</p><p>Each payment covers that week\u2019s missions and their bonuses. Your bonus counts orders for 2 weeks after your mission, so some of it may come with a later payment (see {ref:split}).</p><p class='lh'>Work out your pay day</p>{paycalc}","paid"),
("How much do I get paid?","<p class='lead'>450 DKK for every completed mission, plus 7.5 DKK for every first-time eater who uses your code.</p><div class='money'><div><b>450 DKK</b><span>for every completed mission</span></div><div><b>+ 7.5 DKK</b><span>for every first-time eater who uses your code</span></div></div><p><strong>Finished your pack in under 3 hours?</strong> You're still paid in full. Once your pack is handed out, check out and you're paid the full mission amount.</p><p><strong>More scans, sign-ups and orders = bigger bonuses!</strong> How your bonus works: see {ref:bonus}.</p><p>Promotions and referrals pay extra on top. See {sec:promotions}.</p>","howmuch"),
("How do bonuses work?","<p class='lead'>7.5 DKK for every person who orders on Uber Eats for the first time using your code, within 2 weeks of your mission.</p><ul><li><strong>Your bonus window is 2 weeks from your mission.</strong> This is your redemption window. Orders after that don't count towards your bonus. The code itself works until the expiry date printed on the flyer.</li><li><strong>They don't have to use it on the day</strong>, but ideally, get them scanning right there with you.</li><li><strong>Where to see your numbers:</strong> scans and sign-ups in the app during your mission, first-time eaters after it, as people order with your code.</li></ul><p>Because orders keep coming in for 2 weeks, <strong>the bonus for one mission may be split over two paychecks</strong>.</p><p class='callout'><strong>More scans, sign-ups and orders = bigger bonuses!</strong> Push the QR code and explain the offer clearly.</p>","bonus"),
("My invoice shows fewer bonuses than the app. Am I missing money?","<p class='lead'>No.</p><p>Your bonus counts orders made with your code for 2 weeks after your mission, so the bonus for one mission can be split over two paychecks. Each payment only covers what's inside its pay window. The rest comes with your next payment.</p><p><strong>Still doesn't add up?</strong> Message us in the Oppizi app chat and we'll check it for you.</p>{msg:invoice}","split"),
("What do I need to set up to get paid?","<p class='lead'>Your bank details, in the Profile section of the app, before your first payday.</p><ul><li><strong>Any EU bank account works.</strong> It doesn't have to be a Danish bank.</li><li>You're paid by bank transfer, <strong>gross</strong> (before tax), against your <strong>CPR number</strong>.</li></ul>","setup"),
("How does tax work? Does Oppizi report my income to SKAT?", "<p class='lead'>You report your income to SKAT yourself. Oppizi doesn't do it for you.</p><ul><li><strong>Oppizi isn't a Danish company</strong>, so we don't report your income to Skattestyrelsen (SKAT) for you.</li><li><strong>You're freelance, not employed.</strong> There's no employer to register you. You're paid B-income (B-indkomst): the gross amount, with no tax or labour market contributions taken off before you get it.</li><li><strong>It won't show up by itself</strong> on your preliminary income assessment (forskudsopgørelse) or your annual tax return (årsopgørelse). You need to add these amounts yourself.</li></ul><p>Use your invoices as your record of what you earned (see {ref:invoices}).</p><p class='fine'>How much tax you pay depends on your own situation. Check <a href='https://skat.dk' target='_blank' rel='noopener'>skat.dk</a> if you're unsure. This isn't tax advice.</p>", 'skat'),
("I need proof of my work for SU. Can Oppizi help?","<p class='lead'>Yes. Ask for the SU paperwork in the Oppizi app chat.</p><p>We'll send you what Oppizi can provide for your work with us, and talk you through it.</p><p class='fine'>Whether you qualify for SU is decided by SU, not by Oppizi. Check su.dk for your own situation.</p>{msg:su}","su"),
]),
dict(id="promotions",cls="k9",short="Promotions",title="Promotions and referrals",key="Earn extra with promotions and referrals.",sub="8-mission weeks, and 1,400 kr for every friend you bring in.",intro="",qs=[
("Is there a bonus for doing more missions?","<p class='lead'>Yes, while it's running: do 8 missions in one week and get an extra 400 DKK.</p><ul><li>The week runs <strong>Monday to Sunday</strong>. All 8 missions must fall inside it.</li><li>The 400 DKK is added to the payment for that week.</li></ul>"),
("How do referral bonuses work?","<p class='lead'>Invite a friend through the app. Once they've completed 8 missions, you get 1,400 kr on your next invoice, and your friend gets 1,400 kr too.</p>"+fig('referral','Steps 1 to 5 on your phone, 6 to 8 on your friend’s.')+"<ul><li>Your friend <strong>must sign up with the phone number in your invite message</strong>. That's what links them to you. If they use a different number, the invite won't count.</li><li>You'll get a notification when they join. Track your bonus in the app under <strong>Check your referral bonuses</strong>.</li></ul><details class='more'><summary>See every screen, step by step</summary><div class='more-body'><img src='referral-part-1.jpg' alt='Referral guide part 1: set up your app and send the invite' width='1200' height='4373' loading='lazy'><img src='referral-part-2.jpg' alt='Referral guide part 2: what your friend does, and your 1,400 kr' width='1200' height='2188' loading='lazy'></div></details>"),
("Can I refer more than one person?","<p class='lead'>Yes! There's no limit.</p><p>You get 1,400 kr for every friend you refer who completes 8 missions.*</p><p class='fine'>*The bonus is only paid once each friend has completed 8 missions, and only if they signed up with the number from your invite. Missions count when they're done well, so help your friends get off to a great start and share what works for you.</p>"),
("Does my friend get 1,400 kr too?","<p class='lead'>Yes! You both get 1,400 kr.</p><p>Yours is added to your next invoice once your friend has completed 8 missions. Your friend must sign up with the phone number in your invite message, so the referral links to you. And once they're in, they can invite their own friends too.</p>"),
]),
dict(id="tracking",cls="k10",short="Tracking",title="Performance and tracking",key="Your results are yours. Great work always shows.",sub="We track three results on every mission and compare every mission automatically. Here's exactly what we look at, so there are no surprises.",
intro="<div class='trk'><p class='trk-k'>The 3 results we track on every mission</p><ol class='trk-m'><li><span class='trk-n'>1</span><b>Scans</b><span>People who scan the QR code on your flyer</span></li><li><span class='trk-n'>2</span><b>Sign-ups</b><span>New Uber Eats accounts created with your code</span></li><li class='trk-top'><span class='trk-n'>3</span><b>First-time eaters</b><span>People who place their first order with your code. The real target.</span></li></ol><p class='trk-w'><svg class='i' viewBox='0 0 24 24' aria-hidden='true'><path d='M5 5a5 5 0 0 1 7 0 5 5 0 0 0 7 0v9a5 5 0 0 1-7 0 5 5 0 0 0-7 0zM5 21v-7'/></svg><span><b>A zero in any of these gets your mission flagged.</b> So does a whole pack handed out with low numbers.</span></p></div>",qs=[
("What do you track on every mission?","<p class='lead'>Three results: scans, sign-ups and first-time eaters.</p><ul class='checks'><li><strong>Scans:</strong> people who scan the QR code on your flyer.</li><li><strong>Sign-ups:</strong> new Uber Eats accounts created with your code.</li><li><strong>First-time eaters:</strong> people who place their first order with your code. This is the real target.</li></ul><p>You can see your scans and sign-ups in the app during your mission, and your first-time eaters after it.</p>","track3"),
("How do you know how my mission went?","<p class='lead'>The app records every mission, and we compare it with other missions automatically.</p><ul class='checks'><li><strong>GPS during the mission.</strong> The app records your location during your mission. That's why location tracking stays on the whole time.</li><li><strong>Speed and flyers per location.</strong> We have data on how many flyers go out, and how fast, at each location on each day.</li><li><strong>Automatic comparison.</strong> Your missions are compared with other missions automatically.</li><li><strong>Your own promo code.</strong> Your code is unique to you, so your results are yours alone, and they're compared against your peers.</li><li><strong>Scans tracking.</strong> Every scan of your flyers is counted.</li><li><strong>Spot checks.</strong> We also do unannounced spot checks in the field.</li></ul>","how-track"),
("What gets a mission flagged?","<p class='lead'>A zero, or a whole pack handed out with low numbers, gets your mission flagged automatically.</p><div class='zero'><p class='zero-k'><svg class='i' viewBox='0 0 24 24' aria-hidden='true'><path d='M5 5a5 5 0 0 1 7 0 5 5 0 0 0 7 0v9a5 5 0 0 1-7 0 5 5 0 0 0-7 0zM5 21v-7'/></svg>Flagged automatically</p><p class='zero-h'><span>1</span>A zero in any result</p><div class='zero-g'><div><b>0</b><span>Scans</span></div><div><b>0</b><span>Sign-ups</span></div><div><b>0</b><span>First-time eaters</span></div></div><p class='zero-h'><span>2</span>A whole pack handed out, but low numbers</p><div class='mm'><div class='mm-r'><span class='mm-l'>Flyers handed out</span><span class='mm-b'><i style='width:100%'></i></span><span class='mm-v'>Whole pack</span></div><div class='mm-r mm-low'><span class='mm-l'>Scans, sign-ups or first-time eaters</span><span class='mm-b'><i style='width:7%'></i></span><span class='mm-v'>Low</span></div></div></div><p class='lh'>We also check these four on every mission</p><ol class='steps'><li><strong>Duration:</strong> how long your mission lasted.</li><li><strong>Check-out location:</strong> where you checked out.</li><li><strong>Flyers distributed:</strong> how much of your pack went out.</li><li><strong>Distance:</strong> how far you moved during the mission.</li></ol><p>A flag means we take a closer look at that mission, and we may follow up with you.</p><p class='callout'><strong>Hand out your whole pack properly and your numbers follow.</strong> Say the offer, make eye contact and put a flyer into every person's hand. Done that way, a zero is virtually impossible. See {ref:proper}.</p>","flags"),
("What does a good mission look like?","<p class='lead'>Your whole pack handed out, person to person, with the offer every time.</p><p class='lh'>A good mission</p><ul class='checks'><li>You hand out your whole pack, one flyer into each person's hand.</li><li>You're vocal and friendly: you say the offer out loud to every single person (see {ref:pitch}).</li><li>You keep moving with the flow of people, not standing at the pin (see {ref:stand}).</li><li>You stay positive when people say no, and go straight on to the next person.</li><li>You check out when your pack is empty or after 3 hours.</li><li>Your location stays on the whole time.</li></ul><p class='lh'>What we look out for</p><ul class='donts'><li><strong>A zero in any result:</strong> 0 scans, 0 sign-ups or 0 first-time eaters.</li><li><strong>A whole pack handed out, but low numbers:</strong> few scans, sign-ups or first-time eaters for that many flyers.</li><li>Consistently low results across missions.</li><li>Checking out early, before your pack is empty and before 3 hours are up.</li><li>Nowhere near enough of the pack handed out.</li><li>Location turned off during the mission.</li></ul><p>The first two get a mission flagged automatically. See {ref:flags}.</p>","good-mission"),
("Why do you track all this?","<p class='lead'>To keep every mission's numbers strong, and so great work gets noticed.</p><p>It isn't about catching anyone out. Missions done properly get great results, and because your code is yours alone, those results show. That's how we see who's doing a brilliant job.</p><p>Want better numbers? Start with {ref:proper} and {ref:stand}.</p>"),
]),
]

# ---------- v2: topics follow the week (before, on, after your mission). Answer ids are stable (topic-n), old #qN-N links redirect ----------
OLD_ORDER=[x['id'] for x in SECTIONS]
# every live answer by its old number and old id, so old links and hand-picked related questions survive the merge
OLD_TITLES={f"{n}.{i}":q[0] for n,x in enumerate(SECTIONS,1) for i,q in enumerate(x['qs'],1)}
OLD_IDS={f"{x['id']}-{i}":q[0] for x in SECTIONS for i,q in enumerate(x['qs'],1)}
NEW_ORDER=['booking','pickups','location','rules','check-in','offer','pay','promotions','tracking']
PHASES=[('Before your mission','Book, pick up, know where you\'re going',['booking','pickups','location','rules']),
        ('On your mission','Check in, say the offer, hand out',['check-in','offer']),
        ('After your mission','Get paid, earn more, see your results',['pay','promotions','tracking'])]
_bysec={x['id']:x for x in SECTIONS}
AID_FIX={}
def aid(sec,i): return AID_FIX.get(sec['qs'][i-1][0]) or f"{sec['id']}-{i}"
# every answer leads with one bold line: what to do. These answers had none.
LEADS={"How do I check in, step by step?":"Be within 100 meters of the pin, then tap Check in and follow the steps: two pack photos, your pack code and a selfie.",
"Weekend manual check-in: I can't check in and no one is answering. What now?":"Do your mission anyway, and work through the manual check-in checklist.",
"How do I check out?":"Tap Check out, then enter how many flyers you have left.",
"What exactly is the offer?":"200 DKK off Uber Eats across the first 2 orders, for new customers.",
"How can I get more people to take a flyer?":"Go for the first person in a group, announce the offer and smile.",
"What are the most common mistakes to avoid?":"The big one is standing still. Go to people, say the offer, and offer a flyer to everyone.",
"What are the rules during a mission?":"Work the whole mission with your uniform on, the app open and GPS on, and put every flyer into someone's hand.",
"How much do I get paid per mission?":"450 DKK for every completed mission, plus 7.5 DKK for every first-time eater who uses your code.",
"How am I paid, and how does tax work?":"By bank transfer, gross, and you report your income to SKAT yourself.",
"Where can I see my scans, sign-ups and first-time eaters?":"In the app: scans and sign-ups during your mission, first-time eaters after it."}
for _s in SECTIONS:
    _s['qs']=[((q[0],f"<p class='lead'>{LEADS[q[0]]}</p>"+q[1])+tuple(q[2:]) if q[0] in LEADS else q) for q in _s['qs']]
_nolead=[q[0] for _s in SECTIONS for q in _s['qs'] if not q[1].lstrip().startswith("<p class='lead")]
assert not _nolead, _nolead

# ---------- v2: "The offer & what to say" and "Handing out flyers" become one topic. Mission Rules stays its own. ----------
# Nothing new is said: answers that covered the same ground are folded together, every line kept.
_ho,_cp=_bysec['handing-out'],_bysec['campaign']
def _g(sec,t): return next(q for q in sec['qs'] if q[0]==t)
def _body(a): return re.sub(r"^\s*<p class='lead[^']*'>.*?</p>","",a,count=1,flags=re.S)
_proper=_g(_ho,"What does proper distribution look like?"); _mist=_g(_ho,"What are the most common mistakes to avoid?")
_stand=_g(_ho,"Where's the best place to stand?"); _move=_g(_ho,"Should I stay in one spot or keep moving?")
_more=_g(_ho,"How can I get more people to take a flyer?"); _no=_g(_ho,"Someone said no. What should I do?")
_none=_g(_ho,"Nobody is taking flyers or scanning. What should I do?"); _code=_g(_ho,"What if nobody uses my code?")
_fine=re.search(r"<p class='fine'>.*?</p>",_none[1],re.S).group(0)
_code_b=_body(_code[1]).replace("<p>Properly means","<p><strong>Worried nobody will use your code?</strong> If you hand out your whole pack properly, that's virtually impossible. Properly means",1)
OFFER_QS=[("How long is a mission supposed to last?","<p class='lead'>3 hours, or until you've handed out your whole pack, whichever comes first.</p><ul><li>Your 3 hours start when you check in.</li><li>Whole pack handed out before the 3 hours are up? Check out, and you're still paid the full 450 DKK (see {ref:fullpay}).</li><li>Still have flyers after 3 hours? Check out, and give the rest to your team leader at your next pickup.</li></ul>","mlength"),
 _g(_cp,"What exactly is the offer?"),_g(_cp,"How do I announce the offer?"),_g(_cp,"How do I explain the offer and get people to scan?"),
 (_proper[0],_proper[1]+"<p class='lh'>The mistakes to avoid</p>"+_body(_mist[1]),"proper"),
 ("Where should I stand, and should I keep moving?","<p class='lead'>Find the flow of people first, then stand right beside it, not in their way. Then keep adjusting to wherever the footfall is strongest.</p>"+_body(_stand[1])+_body(_move[1]),"stand"),
 (_more[0],_more[1]+"<p><strong>Someone said no?</strong> Move straight on to the next person. Don't take it personally. Stay persistent and keep announcing the offer.</p>"),
 ("Nobody is taking flyers or using my code. What should I do?",_none[1].replace(_fine,"")+_code_b+_fine)]
TITLE_ALIAS={"Where's the best place to stand?":"Where should I stand, and should I keep moving?","Should I stay in one spot or keep moving?":"Where should I stand, and should I keep moving?",
 "Someone said no. What should I do?":"How can I get more people to take a flyer?","What are the most common mistakes to avoid?":"What does proper distribution look like?",
 "Nobody is taking flyers or scanning. What should I do?":"Nobody is taking flyers or using my code. What should I do?","What if nobody uses my code?":"Nobody is taking flyers or using my code. What should I do?"}
_bysec['offer']=dict(id='offer',ix='How to do a mission',cls='k4',short='How to do a mission',title='How to do a mission',badge='The standard for every mission',
  key="This is the job. Every person, every time.",sub="Say the offer, make eye contact and put a flyer in their hand, until your whole pack is gone. If you're not doing this, the mission isn't done right.",intro=_ho['intro'],qs=OFFER_QS)
_loc,_rul=_bysec['location'],_bysec['rules']
_lq={q[0]:q for q in _loc['qs']}
MOVEQ=("My spot is empty. Can I move?","<p class='lead big'>Yes, move! Noticing a quiet spot is exactly the right call. It happens to everyone, and moving to where the people are is the job.</p>"
 "<p class='lh'>How to move</p><ol class='steps'>"
 "<li><strong>Never wait more than 20 minutes.</strong> If you've been there 20 minutes and there's still no one, go straight away.</li>"
 "<li><strong>Post a quick message in your city's group chat:</strong> “It's quiet here, moving to ___”. No need to wait for a reply.</li>"
 "<li><strong>Head somewhere you know is busy, nearby.</strong> You know the area, so use it. Stuck for ideas? Message us and we'll point you somewhere good.</li></ol>"
 "<p><strong>Keep moving for the whole mission.</strong> When a spot goes quiet, move on. You know your city, so trust your instincts.</p>{msg:moving}"
 "<p class='lh'>Where you can go</p><ul class='checks'>"
 "<li><strong>The pin is only for checking in.</strong> After that, the whole area is yours. Walk to wherever the people are.</li>"
 "<li><strong>You can leave the red circle.</strong> It's the area around the check-in point where we think it might be busy, and it isn't always the perfect spot.</li>"
 "<li><strong>Stay in the same area.</strong> Don't cross town unless you really have to. Use your judgement. We trust you.</li>"
 "<li><strong>We can't move the pin once a mission is live</strong>, but you can move, and we really want you to.</li></ul>"
 +fig('location','The red circle is the area around the check-in point where we think it might be busy. The pin itself is just for checking in, and it isn’t always the perfect spot.')+
 "<p class='lh'>The “Everything Ok?” message</p><p>When you walk outside the red circle, the app sends you an “Everything Ok?” message to check you're alright.</p>"+NOTIF+
 "<p class='callout'><strong>Once you've told the group chat you're moving, ignore it and keep finding the flow of people.</strong> You're doing the right thing.</p>","no-one")
for _t in _lq: TITLE_ALIAS[_t]=MOVEQ[0]
# Pay & Bonuses folded from 13 questions into 7 (OPJ 4 Nov): the old questions point at the answer that now holds their words
TITLE_ALIAS.update({"How much do I get paid per mission?":"How much do I get paid?","Do I still get paid in full if I finish in under 3 hours?":"How much do I get paid?",
  "Where can I find my invoices?":"When will I get paid?","I don't have a Danish bank account. Can I still get paid?":"What do I need to set up to get paid?",
  "How am I paid, and how does tax work?":"How does tax work? Does Oppizi report my income to SKAT?","Does Oppizi register me or report my income to SKAT?":"How does tax work? Does Oppizi report my income to SKAT?",
  "How long do people have to use my code?":"How do bonuses work?","Where can I see my scans, sign-ups and first-time eaters?":"How do bonuses work?"})
for _k,_q in enumerate(_rul['qs']): AID_FIX[_q[0]]=f"location-{len(_loc['qs'])+_k+1}"   # the rules answers keep the ids they had (location-6 to 10)
AID_FIX[MOVEQ[0]]='location-1'
for _k,_t in enumerate([q[0] for q in _bysec['offer']['qs'] if q[0]!="How long is a mission supposed to last?"]): AID_FIX.setdefault(_t,f"offer-{_k+1}")   # links already sent keep working
AID_FIX["How long is a mission supposed to last?"]="offer-length"
for _t,_id in [("When will I get paid?","pay-3"),("How much do I get paid?","pay-1"),("What do I need to set up to get paid?","pay-5"),("I need proof of my work for SU. Can Oppizi help?","pay-7"),("How does tax work? Does Oppizi report my income to SKAT?","pay-13")]: AID_FIX[_t]=_id   # pay day is asked most, so it comes first; links keep their ids
for _t,_id in [("How do bonuses work?","pay-9"),("How long do people have to use my code?","pay-10"),("Where can I see my scans, sign-ups and first-time eaters?","pay-11"),("My invoice shows fewer bonuses than the app. Am I missing money?","pay-12"),("Does Oppizi register me or report my income to SKAT?","pay-13")]: AID_FIX[_t]=_id
_bysec['location']=dict(_loc,ix='Mission rules and on-the-spot help',cls='k7',short='Rules & help',title='Mission rules and on-the-spot help',
  key="Know the rules, and what to do when something comes up.",
  sub="A quiet spot, the red circle, breaks, bad weather or security: what to do, right there on your mission.",qs=[MOVEQ]+_rul['qs'])
NEW_ORDER=[i for i in NEW_ORDER if i!='rules']
PHASES=[('Before your mission','Book and pick up your packs',['booking','pickups']),
        ('On your mission','The rules, help on the spot, and how it\'s done',['location','check-in','offer']),
        ('After your mission','Get paid, earn more, see your results',['pay','promotions','tracking'])]
SECTIONS=[_bysec[i] for i in NEW_ORDER]
_merged={q[0] for q in OFFER_QS}
assert all(TITLE_ALIAS.get(t,t) in _merged for t in [q[0] for q in _ho['qs']+_cp['qs']]), 'an offer or hand-out answer went missing'


exec(open('v89_content.py').read())   # v89: the rewritten topics (OPJ 19 Nov)
KEYMAP={"Why does the app say “There are no flyer codes available”?":"nocodes","When should I check out?":"checkout","When will I get paid?":"paid",
"How do I scan my packs into the app?":"scanpacks","How early or late can I check in?":"checkinwin","I can't make a mission I've booked. What should I do?":"cantmake"}
for _s in SECTIONS:
    _s['qs']=[ (q+(KEYMAP[q[0]],) if len(q)==2 and q[0] in KEYMAP else q) for q in _s['qs'] ]
REF={}; SEC={}
for n,s in enumerate(SECTIONS,1):
    s['n']=n; SEC[s['id']]=s
    for i,q in enumerate(s['qs'],1):
        if len(q)>2: REF[q[2]]=(n,i)
for _a,_b in REF_ALIAS: REF[_a]=REF[_b]   # answers folded together (4 and 19 Nov): old keys point at the answer that holds their words
def qtitle(title):
    for _ in range(6): title=TITLE_ALIAS.get(title,title)
    return title
def qhref(title):
    title=qtitle(title)
    for s_ in SECTIONS:
        for k,q in enumerate(s_['qs']):
            if q[0]==title: return f"#{aid(s_,k+1)}", f"{s_['n']}.{k+1}", s_
    raise KeyError(title)
def resolve(a):
    if '{zerocheck}' in a: a=a.replace('{zerocheck}',ZEROCHECK())
    a=a.replace('{funnel}',FUNNEL2)
    a=re.sub(r"\{ref:([\w-]+)\}",lambda m:"<a href='#%s'>%d.%d</a>"%((aid(SECTIONS[REF[m[1]][0]-1],REF[m[1]][1]),)+REF[m[1]]),a)
    a=re.sub(r"\{sec:([\w-]+)\}",lambda m:"<a href='#%s'>section %d, %s</a>"%(m[1],SEC[m[1]]['n'],SEC[m[1]]['title']),a)
    a=re.sub(r"\{msg:([\w-]+)(:open)?\}",lambda m:msgbox(m[1],open_=bool(m[2])),a)
    a=a.replace('{urgent}',URG_LINK()).replace('{paydiagram}',PAYDIAG())
    a=a.replace('{citycard}',CITYCARD()).replace('{pickupform}',PICKUPFORM())
    if '{manual}' in a: a=a.replace('{manual}',MANUAL())
    if '{manual:id}' in a: a=a.replace('{manual:id}',MANUAL(mid='manual-checklist'))   # the one checklist links can jump to (in 3.2)
    if '{checkin4}' in a: a=a.replace('{checkin4}',CI4())
    if '{cfix}' in a: a=a.replace('{cfix}',CFIX())
    if '{cantci}' in a: a=a.replace('{cantci}',CANTCI())
    a=a.replace('{changepolicy}',CHANGE_POLICY)
    a=a.replace('{paycalc}',PAYCALC()).replace('{checkviz}',CHECKVIZ)
    assert '{ref:' not in a and '{sec:' not in a and '{msg:' not in a
    return a

# ---------- self-service: the few things that need a person, each with one complete ready-to-send message ----------
# who / when come only from the answers above. 'first' = what to try before messaging (a guided fix or an answer title).
MSGS={
'cantmake':dict(t="I need to move a mission",who="Your team leader, then the Oppizi app chat",when="As early as possible",
  msg="Hi! Change request: I can't make my mission on [day] at [time] at [location]. Could we move it to [new day] at [new time]? Thanks!"),
'sick':dict(t="I'm unwell and can't do a mission",who="Your team leader, then the Oppizi app chat",when="As soon as you can",
  msg="Hi! I'm unwell and can't do my mission on [day] at [time] at [location]. Could we move it to [new day] at [new time]? Thanks!"),
'friend':dict(t="I want to do missions with a friend",who="Oppizi app chat",when="",
  msg="Hi! I'd like to do missions with a friend. Date: [date]. Time: [time]. Location: [location]. My friend: [name]."),
'mission':dict(t="I want a mission that isn't in the app",who="Your team leader, then the Oppizi app chat",when="",
  msg="Hi! Could you add a mission on [date] at [time] at [location]?"),
'pickup':dict(t="None of the pickup times work for me",who="Your team leader",when="As early as you can",
  msg="Hi! I can't make any of this week's pickup times. My booked missions (as shown in the app): [day, time, location]. I could collect on [day] at [time].",first="When and where are the pickups in my city?"),
'su':dict(t="I've done 4 missions and want to try applying for SU",who="Oppizi app chat",when="After 4 missions",msg="Hi! I've completed [number] missions with Oppizi in [city] and I'd like to try applying for SU. What are the next steps?"),
'login':dict(t="I still can't log in to the app",who="Your team leader",when="Message or call",
  msg="Hi! I can't log in to the Oppizi app. I've checked my email and password, tried another network, updated the app and restarted my phone. My login email is [email].",first="#fix-login"),
'scan':dict(t="My packs still won't scan",who="Oppizi app chat",when="After trying with your team leader",
  msg="Hi! My packs won't scan, even with my team leader's help. Here's a photo of each pack I collected.",first="#fix-scan"),
'checkin':dict(t="I still can't check in",who="Group chat or the Oppizi app chat",when="Monday to Friday, in app chat hours",
  msg="Hi! I can't check in to my mission at [location]. I've scanned my pack in the Pickup tab and restarted the app. My pack code is [code].",first="#fix-checkin"),
'weather':dict(t="The weather has turned bad",who="Group chat",when="Straight away",
  msg="Hi! The weather has turned bad at [location]. I'm [number] minutes into my mission."),
'police':dict(t="Police or security came over and I'm not sure what to do",who="Your team leader",when="Right away",
  msg="",call="Call or message your team leader right away. Stay friendly, follow any instructions they give you, and move somewhere clear.",first="The police or a security guard came over. What should I do?"),
'checkout':dict(t="I forgot to check out, or my phone died",who="Your team leader, then the Oppizi app chat",when="As soon as possible",
  msg="Hi! I couldn't check out of my mission on [day] at [location]. I finished at [time]."),
'invoice':dict(t="My invoice still doesn't add up",who="Oppizi app chat",when="",
  msg="Hi! Could you check my invoice for the week of [date]? [What looks wrong].",first="My invoice shows fewer bonuses than the app. Am I missing money?"),
'leaving':dict(t="I'm leaving Oppizi",who="Team leader",when="",
  msg="Hi! I'm leaving Oppizi. When can I return my [number] packs and my jacket?"),
'suggest':dict(t="I know a great spot that isn't in the app",who="Your team leader, then the Oppizi app chat",when="",
  msg="Hi! I'd like to suggest a new location: [place and address]. It's busiest around [time]."),
# heads-ups: no question, just letting the team know
'moving':dict(t="I'm moving from a quiet spot",who="Group chat",when="No need to wait for a reply",
  msg="It's quiet here, moving to [place].",note="You can ignore the app's “Everything Ok?” message once you've told the group."),
}
# ---------- cities: fill these in. Anything left blank falls back to "ask in your city's group chat" ----------
# pickups: one row per weekly session, e.g. ('Monday','4:00 PM','5:00 PM'). group: the WhatsApp group invite link.
# tl: team leader's first name (shown with "message them in your city's group chat"; no phone numbers on the page).
CITIES=[
 # One entry per city. Fill these in from your own country. Real Denmark values are kept out of this repo on purpose
 # (team leader phone numbers, WhatsApp group invite links and storage addresses); they live in the local copy of build.py.
 # pickups: one row per weekly session, e.g. ('Monday','4:00 PM','5:00 PM'). group: the WhatsApp group invite link.
 # tls: the team leaders who run pickups. tel is used for WhatsApp links, show is how the number is written on the page.
 dict(id='copenhagen',name='Copenhagen',group='https://chat.whatsapp.com/REPLACE_WITH_INVITE',
      tl='Team leader A',tl_tel='+4500000000',tl_show='+45 00 00 00 00',
      tls=[dict(name='Team leader A',tel='+4500000000',show='+45 00 00 00 00'),dict(name='Team leader B',tel='+4500000001',show='+45 00 00 00 01')],
      place='[Storage place]',unit='[Unit]',addr='[Street and number, postcode city]',note='These slots can change a little each week, so check the pinned times and attend one of them.',
      pickups=[('Tuesday','10:00 AM','11:00 AM'),('Tuesday','3:00 PM','4:00 PM'),('Thursday','3:00 PM','4:00 PM')]),
 dict(id='aarhus',name='Aarhus',group='https://chat.whatsapp.com/REPLACE_WITH_INVITE',
      tl='Team leader',tl_tel='+4500000002',tl_show='+45 00 00 00 02',
      place='[Storage place]',unit='[Unit]',addr='[Street and number, postcode city]',note='Times may change and extra slots can be added, so check the pinned times in the group chat and attend one of them.',
      pickups=[('Tuesday','10:30 AM','11:30 AM'),('Thursday','12:30 PM','1:30 PM'),('Saturday','9:00 AM','10:00 AM')]),
 dict(id='odense',name='Odense',group='https://chat.whatsapp.com/REPLACE_WITH_INVITE',
      tl='Team leader',tl_tel='+4500000003',tl_show='+45 00 00 00 03',
      place='[Storage place]',unit='[Unit]',addr='[Street and number, postcode city]',note='Come any time within the hour.',
      pickups=[('Monday','11:00 AM','12:00 PM'),('Wednesday','11:00 AM','12:00 PM'),('Thursday','11:00 AM','12:00 PM'),('Friday','11:00 AM','12:00 PM')]),
 dict(id='aalborg',name='Aalborg',group='https://chat.whatsapp.com/REPLACE_WITH_INVITE',
      tl='Team leader',tl_tel='+4500000004',tl_show='+45 00 00 00 04',
      place='[Storage place]',unit='[Unit]',addr='[Street and number, postcode city]',note='',
      pickups=[('Tuesday','3:00 PM','4:00 PM'),('Wednesday','3:00 PM','4:00 PM'),('Thursday','3:00 PM','4:00 PM')]),
]
for _c in CITIES:   # every city gets a list of team leaders, even when it has one
    if not _c.get('tls'): _c['tls']=[dict(name=_c['tl'],tel=_c.get('tl_tel',''),show=_c.get('tl_show',''))] if _c.get('tl') else []
NEED_GROUPS=[('Before your mission','clock',['cantmake','sick','mission','pickup','login','scan']),
  ('During your mission','flag',['checkin','weather','police']),
  ('After your mission','check',['checkout','invoice']),
  ('Any time','star',['suggest','leaving'])]
ANSWERED=[("How do I check in?","How do I check in?"),("I can't check in","#fix-checkin"),("My packs won't scan","#fix-scan"),("I can't log in to the app","#fix-login"),
  ("My spot is empty. Can I move?","My spot is empty. Can I move?"),
  ("I'm running late","When can I check in, and what if I'm running late?"),
  ("When and where are the pickups?","When and where are the pickups in my city?"),
  ("When will I get paid?","When will I get paid?"),
  ("My invoice shows fewer bonuses","How do bonuses work?")]

def esc(s): return html.escape(s,quote=False)

# ---------- icons (Tabler-style outline, 24 grid) ----------
IC={
'home':'<path d="M5 12H3l9-9 9 9h-2"/><path d="M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/><path d="M9 21v-6a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v6"/>',
'star':'<path d="M12 17.75l-6.172 3.245 1.179-6.873-5-4.867 6.9-1L12 2l3.086 6.253 6.9 1-5 4.867 1.179 6.873z"/>',
'location':'<path d="M9 11a3 3 0 1 0 6 0 3 3 0 0 0-6 0"/><path d="M17.657 16.657l-4.243 4.243a2 2 0 0 1-2.827 0l-4.244-4.243a8 8 0 1 1 11.314 0z"/>',
'booking':'<path d="M4 7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"/><path d="M16 3v4M8 3v4M4 11h16"/><path d="M8 15h2v2H8z"/>',
'pickups':'<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5M16 5.25l-8 4.5"/>',
'check-in':'<path d="M15 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h7a2 2 0 0 0 2-2v-2"/><path d="M21 12H8l3-3M11 15l-3-3"/>',
'campaign':'<path d="M18 8a3 3 0 0 1 0 6"/><path d="M10 8v11a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1v-5"/><path d="M12 8l4.524-3.77A.9.9 0 0 1 18 4.922v12.156a.9.9 0 0 1-1.476.692L12 14H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z"/>',
'handing-out':'<path d="M5 7a4 4 0 1 0 8 0 4 4 0 1 0-8 0"/><path d="M3 21v-2a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v2"/><path d="M16 3.13a4 4 0 0 1 0 7.75M21 21v-2a4 4 0 0 0-3-3.85"/>',
'rules':'<path d="M3.5 5.5L5 7l2.5-2.5M3.5 11.5L5 13l2.5-2.5M3.5 17.5L5 19l2.5-2.5M11 6h9M11 12h9M11 18h9"/>',
'pay':'<path d="M7 11a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2z"/><path d="M12 14a2 2 0 1 0 4 0 2 2 0 1 0-4 0"/><path d="M17 9V7a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2"/>',
'promotions':'<path d="M3 9a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/><path d="M12 8v13M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"/>',
'contact':'<path d="M3 20l1.3-3.9C1.976 12.663 2.874 8.228 6.4 5.726c3.526-2.501 8.59-2.296 11.845.48 3.255 2.777 3.695 7.266 1.029 10.501C16.608 19.942 11.659 20.922 7.7 19l-4.7 1"/>',
'search':'<path d="M3 10a7 7 0 1 0 14 0 7 7 0 1 0-14 0M21 21l-6-6"/>',
'menu':'<path d="M4 6h16M4 12h16M4 18h16"/>',
'x':'<path d="M18 6L6 18M6 6l12 12"/>',
'link':'<path d="M9 15l6-6"/><path d="M11 6l.463-.536a5 5 0 0 1 7.071 7.072l-.534.464"/><path d="M13 18l-.397.534a5.068 5.068 0 0 1-7.127 0 4.972 4.972 0 0 1 0-7.071l.524-.463"/>',
'down':'<path d="M6 9l6 6 6-6"/>','right':'<path d="M9 6l6 6-6 6"/>','left':'<path d="M15 6l-6 6 6 6"/>',
'expand':'<path d="M7 7l5 5 5-5M7 13l5 5 5-5"/>',
'sun':'<path d="M12 3v2M12 19v2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M3 12h2M19 12h2M5.6 18.4L7 17M17 7l1.4-1.4"/><path d="M8 12a4 4 0 1 0 8 0 4 4 0 1 0-8 0"/>',
'moon-done':'<path d="M5 12l5 5L20 7"/>',
'tool':'<path d="M7 10h3V7L6.5 3.5a6 6 0 0 1 8 8l6 6a2 2 0 0 1-3 3l-6-6a6 6 0 0 1-8-8z"/>',
'clock':'<path d="M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0"/><path d="M12 7v5l3 3"/>',
'flag':'<path d="M5 5a5 5 0 0 1 7 0 5 5 0 0 0 7 0v9a5 5 0 0 1-7 0 5 5 0 0 0-7 0zM5 21v-7"/>',
'check':'<path d="M5 12l5 5L20 7"/>',
'alert':'<path d="M12 9v4M12 16h.01"/><path d="M10.363 3.591L2.257 17.125a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636-2.87L13.637 3.59a1.914 1.914 0 0 0-3.274 0z"/>',
'phone-off':'<path d="M3 21L21 3"/><path d="M5.831 14.161A15.946 15.946 0 0 1 4 6a2 2 0 0 1 2-2h4l2 5-2.5 1.5c.108.22.223.435.345.645m1.751 2.277c.843.84 1.822 1.544 2.904 2.078l1.5-2.5 5 2v4a2 2 0 0 1-2 2A16.009 16.009 0 0 1 9.957 17.11"/>',
'copy':'<path d="M7 9.667A2.667 2.667 0 0 1 9.667 7h8.666A2.667 2.667 0 0 1 21 9.667v8.666A2.667 2.667 0 0 1 18.333 21H9.667A2.667 2.667 0 0 1 7 18.333z"/><path d="M4.012 16.737A2 2 0 0 1 3 15V5c0-1.1.9-2 2-2h10c.75 0 1.158.385 1.5 1"/>',
'send':'<path d="M10 14L21 3"/><path d="M21 3l-6.5 18a.55.55 0 0 1-1 0L10 14l-7-3.5a.55.55 0 0 1 0-1L21 3"/>',
'help':'<path d="M9 12a3 3 0 1 0 6 0 3 3 0 1 0-6 0"/><path d="M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0"/><path d="M15 15l3.35 3.35M9 15l-3.35 3.35M5.65 5.65L9 9M18.35 5.65L15 9"/>',
'swap':'<path d="M7 10h14l-4-4"/><path d="M17 14H3l4 4"/>',
'phone':'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
'whatsapp':'<path d="M3 21l1.65-3.8a9 9 0 1 1 3.4 2.9L3 21"/><path d="M9 10a.5.5 0 0 0 1 0V9a.5.5 0 0 0-1 0v1a5 5 0 0 0 5 5h1a.5.5 0 0 0 0-1h-1a.5.5 0 0 0 0 1"/>',
'compass':'<path d="M8 16l2-6 6-2-2 6-6 2"/><path d="M3 12a9 9 0 1 0 18 0 9 9 0 1 0-18 0"/>',
'grid':'<path d="M4 5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v4a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1zM14 5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v4a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1zM4 15a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v4a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1zM14 15a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v4a1 1 0 0 1-1 1h-4a1 1 0 0 1-1-1z"/>',
}
IC['sun']='<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>'
IC['moon']='<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>'
def ic(name,cls='i'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{IC[name]}</svg>'

# ---------- ready-to-send message box ----------
# Olivia's regular hours (Danish time, same as Spain). The guide shows "Online now" / "Offline now" from these.
OPJ_HOURS_TEXT="9:00 AM to 5:30 PM, Monday to Friday"
OPJ_START,OPJ_END=9*60,17*60+30
# Days Olivia is off. Add a line, rebuild, re-upload. Past dates hide themselves, so nothing goes out of date.
OPJ_AWAY=[("2026-10-12","Monday 12 October")]
def opj_hours(cls=''):
    return (f"<div class='opj-hours {cls}'><p class='oh-st' data-opj-status hidden><span class='oh-dot' aria-hidden='true'></span><span class='oh-t'></span></p>"
            f"<p class='oh-h'><b>App chat hours:</b> {OPJ_HOURS_TEXT}.</p>"
            f"<p class='oh-away' data-opj-away hidden></p>"
            f"<p class='oh-n'>Outside these hours? Ask your team leader, or leave it in the app chat.</p></div>")
def ph(s): return re.sub(r"\[([^\]]+)\]",r"<span class='fill'>[\1]</span>",esc(s))
def _rec(who):
    w=(who or '').lower()
    if w.startswith('group chat'): return 'group'
    if w.startswith('team leader'): return 'tl'
    if w.startswith('oppizi app chat') or w.startswith('app chat'): return 'app'
    if w.startswith('your team leader'): return 'tl'
    return 'group'
def msgbox(k,to=True,urgent=False,text=None,who=None,wa=None,open_=False):
    m=MSGS.get(k,{}); text=text or m.get('msg',''); who=who or m.get('who','')
    note=f"<p class='msg-note'>{esc(m['note'])}</p>" if m.get('note') else ''
    # collapsible: read the answer first, open the message only if you still need a person
    return (f"<details class='msg{' msg-urg' if urgent else ''}' data-msg='{html.escape(text,quote=True)}' data-rec='{_rec(who)}' data-urgent='{1 if urgent else 0}'{" data-nogroup='1'" if (who or '').lower().startswith('team leader first') else ''}{' open' if open_ else ''}>"
            f"<summary class='msg-h'><span class='msg-l'>{ic('send')}<span>{'' if open_ else "<span class='msg-q'>Still need a person?</span> "}Ready-to-send message</span></span>"
            +(f"<span class='msg-to'>Best sent to: {esc(who)}</span>" if to and who else '')+f"{ic('down','i msg-chev')}</summary>"
            f"<div class='msg-b'><p class='msg-t'>{ph(text)}</p>{note}"
            f"<div class='msg-f'><span class='msg-hint'>Fill in the <span class='fill'>[brackets]</span> before you send it.</span>"
            f"<button type='button' class='btn btn-sm btn-ghost msg-copy' data-copy='{html.escape(text,quote=True)}'>{ic('copy')}<span>Copy message</span></button></div>"
            f"<div class='send' data-send><p class='send-l'>Send it to your team leader. If they can't help, the Oppizi app chat.</p></div></div></details>")
# Mission change policy: only rules OPJ has stated (reschedule when unwell, tell us early, TL then Olivia, paid per completed mission, 30-min late cancel)
CHANGE_POLICY=("<div class='pol pol2'><p class='pol-k'>How changing a mission works</p><div class='pol-g'>"   # OPJ 19 Nov: split by when, one place to send it
 "<div class='pol-c'><p class='pol-h'>Before the day</p><ul>"
 "<li><b>Ask to move it, not cancel it.</b> You're paid per completed mission, so moving it means you still do it, and get paid for it.</li>"
 "<li><b>Ask as early as you can,</b> with the new day and time you'd like.</li>"
 "<li><b>Unwell?</b> The same: tell us as soon as you can, and we'll reschedule it.</li></ul></div>"
 "<div class='pol-c pol-day'><p class='pol-h'>On the day</p><ul>"
 "<li><b>Message us before your start time.</b> Never just not turn up.</li>"
 "<li><b>More than 30 minutes late</b> and the mission is cancelled.</li></ul></div></div>"
 "<p class='pol-to'>Send it to your team leader. If they can't help, the Oppizi app chat.</p></div>")
MANUAL_STEPS=["<b>Send a clear photo of your pack code and QR code</b>, plus a short note on what went wrong.",
 "<b>Send your check-in selfie</b>, wearing the jacket at your location.",
 "<b>Send the time you start</b>: this is your \u201ccheck in\u201d.",
 "<b>Do your mission as normal</b>, moving to the busiest spots.",
 "<b>Send the time you finish</b>: this is your \u201ccheck out\u201d.",
 "<b>Send how many flyers you have left.</b>"]
def MANUAL(mid=None):
    items=''.join(f"<li><label><input type='checkbox'><span class='mchk-box' aria-hidden='true'></span><span class='mchk-t'>{t}</span></label></li>" for t in MANUAL_STEPS)
    # OPJ 26 Nov: manual check-in is only for weekends and out of hours. In app chat hours: the group chat or the Oppizi app chat
    return (f"<div class='mchk'{f' id={chr(39)}{mid}{chr(39)}' if mid else ''}><div class='mchk-h'><span class='mchk-ico'>{ic('moon')}</span><div><p class='mchk-k'>Manual check-in checklist <span class='mchk-tag'>Weekends and out of hours only</span></p>"
            f"<p class='mchk-w'><b>When to use it:</b> you can't check in, and it's the weekend or outside app chat hours ({OPJ_HOURS_TEXT}). In app chat hours, post in your group chat or the Oppizi app chat instead, and we'll help.</p></div></div>"
            f"<ol class='mchk-l'>{items}</ol>"
            f"<p class='mchk-f'>Send it all in the Oppizi app chat. Missed the check-in window because of this? Don't worry: we'll adjust it when we enter your mission manually the next working day.</p>"
            +msgbox(None,text="Manual check-in: I couldn't check in to my mission at [location] on [date], outside app chat hours. What went wrong: [short note]. I started at [time]. Photos of my pack code, QR code and my check-in selfie are below. I'll send my finish time and flyers left when I'm done.",who="Oppizi app chat")
            +"</div>")
def city_picker(label='Your city'):
    return (f"<div class='city-pick' role='group' aria-label='{label}'>"+''.join(f"<button type='button' class='cp-b' data-city='{c['id']}' aria-pressed='false'>{c['name']}</button>" for c in CITIES)+"</div>")
def CITYCARD():
    return (f"<div class='city-card' data-city-card><div class='cc-top'><p class='cc-q'>Your city</p>{city_picker()}</div>"
            f"<div class='cc-body' data-cc-body><p class='cc-empty'>Pick your city to see its pickup times, address and group chat.</p></div></div>")
def PICKUPFORM():
    opts=''.join(f"<option value='{c['id']}'>{c['name']}</option>" for c in CITIES)
    return (f"<form class='pform' data-pickup-form onsubmit='return false'>"
            f"<div class='pf-row'><label><span>Your name</span><input name='name' autocomplete='name'></label>"
            f"<label><span>City</span><select name='city' data-city-select><option value=''>Choose your city</option>{opts}</select></label></div>"
            f"<label><span>Your booked missions, as shown in the app</span><textarea name='missions' rows='3' placeholder='e.g. Tue 14 Oct, 4:00 PM, Nørreport Station'></textarea></label>"
            f"<label><span>When could you collect your packs?</span><input name='when' placeholder='e.g. Wednesday after 6:00 PM'></label>"
            f"<label><span>Anything else? <em>Optional</em></span><input name='other'></label>"
            f"<div class='pf-acts'><span class='pf-tls' data-pf-tls></span>"
            f"<button type='button' class='btn' data-pf-send>{ic('whatsapp')}<span>Copy and open <span class='city-name'>your city's</span> group chat</span></button>"
            f"<button type='button' class='btn btn-ghost' data-pf-copy>{ic('copy')}<span>Copy message</span></button></div>"
            f"<p class='pf-hint'>WhatsApp group links can't fill in a message for you, so this copies it. Paste it into the chat and send.</p></form>")
# ---------- pay day calculator: pick the mission date, see the pay week, invoice day and payment day ----------
PAY_CAP="Example: missions done Monday 28 September to Sunday 4 October. Invoice issued Wednesday 7 October, payment sent Friday 9 October."
def PAYDIAG():   # a worked example as a calendar. The page fills in this week's real dates; these are the fallback (12 to 18 Oct)
    D=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
    def row(cls,lab,sub,days,marks):
        cells=''.join(f"<span class='pd2-d{(' '+marks[k]) if k in marks else ''}'>{d}</span>" for k,d in enumerate(days))
        return f"<div class='pd2-r {cls}'><span class='pd2-l'><b>{lab}</b><small>{sub}</small></span>{cells}</div>"
    return ("<figure class='pd2' data-pd-live role='img' aria-label='Example: you do missions from Monday 12 to Sunday 18 October. Your invoice shows in the app on Wednesday 28 October, and your missions are paid on Friday 30 October.'>"
      "<p class='pd2-t'>How it works, with real dates</p>"
      "<div class='pd2-g' aria-hidden='true'><div class='pd2-r pd2-h'><span class='pd2-l' data-pd-m>October</span>"+''.join(f"<span class='pd2-dw'>{d}</span>" for d in D)+"</div>"
      +row('r-w','Your week','Your missions',['12','13','14','15','16','17','18'],{k:'w' for k in range(7)})
      +row('r-n','Next week','Not yet',['19','20','21','22','23','24','25'],{4:'nf'})
      +row('r-p','Two weeks later','Your pay day',['26','27','28','29','30','31',"<small>Nov</small>1"],{2:'inv',4:'pay'})
      +"</div><div class='pd2-k' aria-hidden='true'><span><i class='kd-w'></i>Your mission week, paid together</span><span><i class='kd-nf'></i>First Friday: not yet</span><span><i class='kd-inv'></i>Wednesday: invoice in the app</span><span><i class='kd-pay'></i>Second Friday: your missions are paid</span></div>"
      "<figcaption data-pd-cap><strong>Example:</strong> you do missions from Monday 12 to Sunday 18 October. Your invoice shows in the app on Wednesday 28 October, and <strong>your missions are paid on Friday 30 October</strong>.</figcaption></figure>")
def PAYNOW():   # the next three pay days from today, worked out on the page (each Friday pays the week that ended 12 days before)
    return ("<section class='pnow' data-pay-now aria-label='Your next pay days'><p class='hw-k'><span class='hw-ki'>"+ic('cal')+"</span>Your next pay days</p>"
      "<div class='pnow-g' data-pn-g><p class='pnow-fb'>Each Monday-to-Sunday week of missions is paid together, on the Friday two weeks later.</p></div>"
      "<p class='pnow-rule'><b>The rule:</b> each Monday-to-Sunday week of missions is paid together, on the Friday two weeks later. Your invoice shows in the app on the Wednesday before.</p>"
      "</section>")
def PAYCALC():   # a plain calculator: pick the day, read the pay day. Nothing else is marked on the calendar
    return ("<div class='pk4' data-payday>"
      "<div class='pk4-head'><span class='pk4-ic'>"+ic('pay')+"</span><span><b>Pay day calculator</b><small>Pick the day of your mission. Your pay day shows straight away.</small></span></div>"
      "<div class='pk4-body'><div class='pk4-in'><p class='pk4-step'><span>1</span>Pick your mission day</p>"
      "<div class='pk4-quick' role='group' aria-label='Quick picks'><button type='button' class='pk4-c' data-pk-ago='0'>Today</button><button type='button' class='pk4-c' data-pk-ago='1'>Yesterday</button><button type='button' class='pk4-c' data-pk-ago='7'>A week ago</button></div>"
      "<div class='pk4-cal'><div class='pk4-nav'><button type='button' class='pk4-arr pk4-prev' data-pk-prev aria-label='Previous month'>"+ic('right')+"</button><p class='pk4-m' data-pk-m aria-live='polite'></p><button type='button' class='pk4-arr' data-pk-next aria-label='Next month'>"+ic('right')+"</button></div>"
      "<div class='pk4-dow' aria-hidden='true'><span>Mon</span><span>Tue</span><span>Wed</span><span>Thu</span><span>Fri</span><span>Sat</span><span>Sun</span></div>"
      "<div class='pk4-g' data-pk-g role='grid' aria-label='Pick the day of your mission'></div></div></div>"
      "<div class='pk4-out'><p class='pk4-step'><span>2</span>Your pay day</p><div class='pk4-res' data-pk-res aria-live='polite'></div></div></div></div>")
URG_LINK=lambda: f"<a class='urg-link' href='#urgent'><span class='pulse' aria-hidden='true'></span>Mission today? <b>Mission help and change requests</b>{ic('right')}</a>"

NAV={'location':'Moving & On-the-Spot Help','booking':'Booking Missions','pickups':'Pickups & Packs','check-in':'Checking In & Out','campaign':'The Offer & What to Say','offer':'How to Do a Mission',
     'handing-out':'Handing Out Flyers','rules':'Mission Rules','pay':'Pay & Bonuses','promotions':'Promotions & Referrals','tracking':'Your Results'}
DESC={'location':'Quiet spots, the red circle, what counts, weather and security','booking':'Choosing, booking and changing missions','pickups':'Collecting, scanning and looking after packs',
      'check-in':'How to check in, if you can\'t, times and checking out','campaign':'The 200 DKK offer and exactly what to say','handing-out':'Where to stand and how to hand out well','offer':'The offer, what to say, and how every mission is done',
      'rules':'Rules, breaks, weather and security','pay':'Pay days, what comes on each one, bank, tax and bonuses','promotions':'The 8-mission bonus and referrals','tracking':'The 3 results that count, and how missions are checked'}

# ---------- top 7 ----------
TOP=[("Why won't the app let me check in?","<p>Your pack probably isn't scanned in yet. Scan it in the <strong>Pickup</strong> tab, close and reopen the app, then try again.</p>",["nocodes"]),
("It's the weekend, I can't check in and no one is answering","<p><strong>Do your mission anyway, and do a manual check-in.</strong> In the Oppizi app chat, send a photo of your pack code and QR code, your check-in selfie and your start time. When you finish, send your finish time and how many flyers you have left. We'll enter your mission manually the next working day.</p>",["noanswer"]),
("When should I check out?","<p>When your pack is empty or after 3 hours, <strong>whichever comes first</strong>.</p>",["checkout"]),
("When will I get paid?","<p><strong>On a Friday, two weeks after the week of your missions.</strong> Your invoice shows in the app on the Wednesday before. <span data-pay-this>Missions from 12 to 18 October, for example, are paid on Friday 30 October.</span></p>",["paid"]),
("How do bonuses work?","<p><strong>7.5 DKK for every first-time eater</strong> who orders with your code, up to 2 weeks after your mission. More scans, sign-ups and orders = bigger bonuses!</p>",["bonus"]),
("How do I scan my packs into the app?","<p>Open the Oppizi app, tap <strong>Pickup</strong> in the menu on the left and scan the QR code on each pack, <strong>once per pack</strong>.</p>",["scanpacks"]),
("I'm running late or can't make my mission. What should I do?","<p>You can check in up to <strong>30 minutes after your start time</strong>. Any later and the mission is cancelled. If you can't make it, send your team leader a change request with the new day and time, as early as possible.</p>",["checkinwin","cantmake"])]
_CHECKIN_CTA_OLD=(f"<a class='sec-cta k3' href='{qhref("Weekend manual check-in: I can't check in and no one is answering. What now?")[0]}'><span class='sec-cta-i'>{ic('check-in')}</span>"
  "<span class='sec-cta-t'><small>Weekend manual check-in</small><b>Can't check in and no one is answering?</b><span>Do your mission anyway. Here's exactly what to send, step by step.</span></span>"+ic('right','i sec-cta-go')+"</a>")
_T={t:(t,a,r) for t,a,r in TOP}
TOP=[_T["When will I get paid?"],
 ("My spot is empty. Can I move?","<p><strong>Yes, move.</strong> Never wait more than 20 minutes. Post “It's quiet here, moving to ___” in the group chat and go. No need to wait for a reply, and leaving the red circle is fine.</p>",["no-one"]),
 ("How do I check in?","<p>Within 100 meters of your pin, tap <strong>Check in</strong>, then: a photo of the <strong>whole, unopened pack</strong>, a <strong>clear photo of the code</strong>, <strong>select the matching code</strong>, and a <strong>selfie in your campaign jacket</strong>.</p>",["checkinsteps"]),
 ("I can't check in. What should I do?","<p><strong>The app says “There are no flyer codes available”?</strong> Scan your pack in the <strong>Pickup</strong> tab, close the app completely, then try again.</p><p><strong>Still stuck, Monday to Friday, 9:00 AM to 5:30 PM?</strong> Post in your group chat or the Oppizi app chat, and we'll help. <strong>Weekends and out of hours?</strong> Do your mission anyway, with a manual check-in in the Oppizi app chat.</p>",["noanswer"]),
 _T["How do I scan my packs into the app?"],
 ("I'm running late or can't make my mission. What should I do?","<p>You can check in up to <strong>30 minutes after your start time</strong>. Any later and the mission is cancelled. Can't make it? Send a change request to your team leader as early as you can. If they can't help, the Oppizi app chat.</p>",["checkinwin","cantmake"]),
 _T["When should I check out?"],_T["How do bonuses work?"]]
def reflink(k):
    n,i=REF[k]; sec=SECTIONS[n-1]; q=sec['qs'][i-1][0]
    return f"<a class='more-link' href='#{aid(sec,i)}'>{esc(q)} <span class='mono'>{n}.{i}</span>{ic('right')}</a>"
def topsec(refs): return SECTIONS[REF[refs[0]][0]-1]
top_items=''.join(f"<li><details class='tq {topsec(refs)['cls']}'"+(" id='no-one-here'" if refs[0]=='no-one' else '')+f"><summary><span class='rank'>{k+1}</span><span class='tq-t'>{esc(t)}</span><span class='tq-sec'>{esc(NAV[topsec(refs)['id']])}</span>{ic('down','i chev')}</summary><div class='tq-a'>{a}<div class='tq-links'>{''.join(reflink(r) for r in refs)}</div>{URG_LINK() if refs[0] in ('nocodes','noanswer','checkinwin') else ''}</div></details></li>" for k,(t,a,refs) in enumerate(TOP))
TOPQ=f"""<article class="topq k4" id="no-one-here"><div class="topq-head"><span class="rank rank-hot">1</span><p class="eyebrow">The question we get most</p></div><h2>My spot is empty. Can I move?</h2><p class="topq-a">Yes, move! Noticing a quiet spot is exactly the right call. It happens to everyone, and the fix is simple:</p><ul><li><strong>Never wait more than 20 minutes.</strong> If you've been there 20 minutes and there's still no one, post a quick message in the group chat (“It's quiet here, moving to ___”) and go straight away. <strong>No need to wait for a reply.</strong></li><li>Head somewhere you know is busy. Leaving the red circle is fine, and you can ignore the app's “Everything Ok?” message once you've told the group.</li><li>Stuck for ideas? Message us and we'll point you somewhere good.</li></ul><a class="more-link" href="{qhref('There is no one at my location. What should I do?')[0]}">See the map and full answer <span class="mono">{qhref('There is no one at my location. What should I do?')[1]}</span>{ic('right')}</a></article>"""

# ---------- home ----------
def row(label,target,icon=None):
    if target.startswith('#'):
        href,num,sec=target,'',None
        cls='kink' if target.startswith('#fix') else 'k4'
    else:
        href,num,sec=qhref(target); cls=sec['cls']
    if not num:
        cls={'#fix-checkin':'k3','#fix-login':'k1','#fix-scan':'k2'}.get(target,cls)
    code=num or 'Fix'
    return f"<a class='row {cls}' href='{href}'><span class='row-n'>{code}</span><span class='row-t'>{esc(label)}</span>{ic('right','i row-go')}</a>"
# ---------- your mission as a route: six stops, in order ----------
STOPS=[('book','Book','booking',[
  ("When can I book, and how many?","When can I book, and how many missions?"),
  ("I can't log in to the app","#fix-login"),
  ("I need to change a mission, or I'm unwell","I can't make a mission I've booked, or I'm unwell. What should I do?")]),
 ('pickup','Pick up','pickups',[
  ("When and where are the pickups?","When and where are the pickups in my city?"),
  ("None of the pickup times work for me","None of the pickup times work for me. What should I do?"),
  ("Packs, jackets and lost packs","How do I look after my packs and jacket?"),
  ("How do I scan my packs?","How do I scan my packs into the app?"),
  ("My packs won't scan","#fix-scan")]),
 ('checkin','Check in','check-in',[
  ("How do I check in?","How do I check in?"),
  ("The app won't let me check in","#fix-checkin"),
  ("I'm running late","When can I check in, and what if I'm running late?")]),
 ('handout','Hand out','handing-out',[
  ("There's no one at my location","My spot is empty. Can I move?"),
  ("What do I say to people?","What's the offer, and what do I say?"),
  ("How do I hand out properly?","How do I hand out flyers properly?"),
  ("Nobody is taking my flyers","Nobody is taking flyers or using my code. What should I do?")]),
 ('checkout','Check out','flag',[
  ("When and how do I check out?","When and how do I check out?"),
  ("How long is a mission?","How long is a mission?")]),
 ('paid','Get paid','pay',[
  ("When will I get paid?","When will I get paid?"),
  ("What comes on each payday?","How much do I get paid, and what comes on each payday?"),
  ("How do bonuses work?","How do bonuses work?"),
  ("Does it have to be a Danish bank?","What do I need to set up to get paid? Does it have to be a Danish bank?"),
  ("I want to refer a friend","How do referrals work?")])]
STOP_ON='handout'
_k0=[k for k,*_ in STOPS].index(STOP_ON)
stops=''.join(f"<button type='button' class='stop{' passed' if i<_k0 else ''}' role='tab' id='tab-{k}' aria-controls='tp-{k}' aria-selected='{'true' if k==STOP_ON else 'false'}' tabindex='{0 if k==STOP_ON else -1}'><span class='stop-dot'>{ic(icn)}</span><span class='stop-l'>{lab}</span></button>" for i,(k,lab,icn,rows) in enumerate(STOPS))
panels=''.join(f"<div class='tabpanel' role='tabpanel' id='tp-{k}' aria-labelledby='tab-{k}'{'' if k==STOP_ON else ' hidden'}>{''.join(row(l,t) for l,t in rows)}</div>" for k,lab,icn,rows in STOPS)

FIXERS=[('fix-checkin','I can’t check in','check-in','k3','Usually the app says “There are no flyer codes available”. Work through these steps and try checking in again after each one.',[
  ("Scan your pack in the Pickup tab","<p>Go to the <strong>Pickup</strong> tab and scan the QR code on your pack. If it won't pick up, hold your phone right up close.</p>"),
  ("Close the app completely and open it again","<p>Fully close the Oppizi app, then open it again.</p>"),
  ("Start your check-in again","<p>You can check in from <strong>20 minutes before</strong> your start time up to <strong>30 minutes after</strong>.</p>"),
  ("Still stuck? It depends on when it is","{cantci}")]),
 ('fix-login','I can’t log in to the app','booking','k1','Try logging in again after each step.',[
  ("Check your email and password","<p>Forgotten your password? Tap <strong>Forgot Password</strong> to reset it.</p>"),
  ("Check your internet connection","<p>Switch to a different network or restart your Wi-Fi.</p>"),
  ("Update the app","<p>Make sure you have the latest version of the Oppizi app installed.</p>"),
  ("Restart your phone","<p>Turn your phone off and on again, then open the app.</p>"),
  ("Message or call us","<p><a href='#contact'>Still stuck?</a> Message or call your team leader and we'll fix it.</p>{msg:login}")]),
 ('fix-scan','My packs won’t scan','pickups','k2','Every pack has to be scanned before you can check in with it.',[
  ("Scan each pack in the Pickup tab","<p>Open the Oppizi app, tap <strong>Pickup</strong> in the menu on the left and scan the QR code on each pack, once per pack. Hold your phone right up close.</p>"),
  ("Close the app completely and try again","<p>Fully close the Oppizi app, open it again and rescan.</p>"),
  ("Ask your team leader to help","<p>Your team leader is there to help at every pickup. Try scanning together.</p>"),
  ("Send a photo of each pack in the app chat","<p>Still won't scan, even after trying with your team leader? Send a photo of each pack you collected in the Oppizi app chat, and we'll assign them to you manually.</p>{msg:scan}")])]
def fixer_view(fid,title,icon,cls,intro,steps):
    n=len(steps)
    st=''
    for k,(h,b) in enumerate(steps):
        last=k==n-1
        btns=(f"<button type='button' class='btn btn-primary' data-fix='done'>{ic('check')}That fixed it</button><button type='button' class='btn' data-fix='next'>Still not working</button>" if not last
              else f"<a class='btn btn-urgent' href='#urgent'>{ic('swap')}Mission help and change requests</a><button type='button' class='btn' data-fix='restart'>Start again</button>")
        st+=(f"<li class='fx-step' data-step='{k}'{' hidden' if k else ''}><div class='fx-h'><span class='fx-n'>Step {k+1} of {n}</span><h2>{esc(h)}</h2></div><div class='fx-b a'>{resolve(b)}</div><div class='fx-btns'>{btns}</div></li>")
    dots=''.join(f"<span class='fx-dot{' on' if k==0 else ''}'></span>" for k in range(n))
    return f"""<section class='view sec {cls}' id='{fid}' data-view='{fid}' data-name='Fix: {esc(title)}' hidden>
<header class='page-h'><span class='page-bg' aria-hidden='true'>{ic(icon)}</span><span class='page-ico'>{ic(icon)}</span><div class='page-t'><p class='eyebrow'>Step-by-step fix</p><h1>{esc(title)}</h1><p class='sub'>{esc(intro)}</p></div></header>
<div class='fixer' data-n='{n}'><div class='fx-prog' aria-hidden='true'>{dots}</div><ol class='fx-steps'>{st}</ol>
<div class='fx-done' hidden><span class='fx-ok'>{ic('check')}</span><h2>Great, you're good to go.</h2><p>Glad that fixed it. Need anything else?</p><div class='fx-btns'><a class='btn btn-primary' href='#home'>Back to home</a><button type='button' class='btn' data-fix='restart'>Start again</button></div></div></div>
<nav class='pager' aria-label='More'><a class='prev' href='#home'><small>{ic('left')}Back to</small><span>Home</span></a><a class='next' href='#contact'><small>Need a person?{ic('right')}</small><span>Still stuck? Contact us</span></a></nav></section>"""
FIXVIEWS=''.join(fixer_view(*f) for f in FIXERS)
fixrows=''.join(f"<a class='fixrow {cls}' href='#{fid}'><span class='ico'>{ic(icon)}</span><span class='fr-t'><b>{esc(title)}</b><span class='fr-pips' aria-hidden='true'>{'<i></i>'*len(steps)}</span><span class='fr-n'>{len(steps)} steps</span></span><span class='fr-go'>Start{ic('right')}</span></a>" for fid,title,icon,cls,intro,steps in FIXERS)
index=''.join(f"<a class='ix {s['cls']}' href='#{s['id']}'><span class='ix-num' aria-hidden='true'>{s['n']}</span><span class='ix-b'><b>{esc(NAV[s['id']])}</b><span class='d'>{esc(DESC[s['id']])}</span></span><span class='ix-c'>{len(s['qs'])}<span> answers</span></span></a>" for s in SECTIONS)
chips=''.join(f"<a class='chip' href='{h}'>{esc(t)}</a>" for t,h in [("My spot is empty. Can I move?","#no-one-here"),("How do I check in?",qhref("How do I check in?")[0]),("I can't check in","#fix-checkin"),("When do I get paid?",qhref("When will I get paid?")[0]),("I'm running late",qhref("How early or late can I check in?")[0]),("How do bonuses work?",qhref("How do bonuses work?")[0])])
def hh(title,sub,extra=''): return f"<div class='hm-h'><h2>{title}</h2><p>{sub}</p>{extra}</div>"
NQ=sum(len(s['qs']) for s in SECTIONS)

# hero map (back roads, hand to hand): drawn in map_gen.py
from map_gen import MAP, LENS


# ---------- v2: icons used by the new pages ----------
IC['location']=IC['location']
IC['cal']='<path d="M4 7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"/><path d="M16 3v4M8 3v4M4 11h16"/><path d="M8 15h2v2H8z"/>'
IC['users']='<path d="M5 7a4 4 0 1 0 8 0 4 4 0 1 0-8 0"/><path d="M3 21v-2a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v2"/><path d="M16 3.13a4 4 0 0 1 0 7.75M21 21v-2a4 4 0 0 0-3-3.85"/>'
IC['sparkle']='<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>'
import os
PREVIEW=os.environ.get('PREVIEW','1')!='0'   # the preview build shows a "Preview" bar and a What's new page. Set to False for the live site.
LIVE_URL="https://old-hall-2170.opjtrash.workers.dev/"
SHEET_FOLDER="https://drive.google.com/drive/folders/REPLACE_WITH_FOLDER_ID"
SHEET_IDS={'copenhagen':'1voqYBObakPX0c25Tdsor9Iip5ZZmi0ziNB7Ax4k1bVE','aarhus':'1wsy_QlIJ4tflECTLhYYDCjdcu-htAt0kG1C0ii14nWI',
           'odense':'1fFSNP_sr1fI-WYFLI1fwYsnhpLVDfAScaXLhVsTyVsI','aalborg':'15QWUHNdvsVFJ524wS2F-Bj127xmQGk9LRhwyyAHssxk'}   # each city's team leader pickup sheet

def qa(label,target):
    href=target if target.startswith('#') else qhref(target)[0]
    return f"<a class='in-l' href='{href}'><span>{esc(label)}</span>{ic('right')}</a>"

# ---------- On a mission now: the route, from check-in to check-out ----------
_st={k:(k,lab,icn,rows) for k,lab,icn,rows in STOPS}
NOW_STOPS=[_st['checkin'],
 ('location','Location','location',[
  ("My spot is empty. Can I move?","My spot is empty. Can I move?"),
  ("What does every mission need?","What does every mission need, to count?"),
  ("The weather has turned bad","The weather has turned bad. What should I do?"),
  ("Police or security came over","The police or a security guard came over. What should I do?")]),
 ('handout','Hand out','handing-out',[
  ("How do I hand out properly?","How do I hand out flyers properly?"),
  ("What do I say to people?","What's the offer, and what do I say?"),
  ("Nobody is taking my flyers","Nobody is taking flyers or using my code. What should I do?"),
  ("How long is a mission?","How long is a mission?")]),
 _st['checkout']]
STOP_ON='checkin'; _k0=0
stops=''.join(f"<button type='button' class='stop' role='tab' id='tab-{k}' aria-controls='tp-{k}' aria-selected='{'true' if k==STOP_ON else 'false'}' tabindex='{0 if k==STOP_ON else -1}'><span class='stop-dot'>{ic(icn)}</span><span class='stop-l'>{lab}</span></button>" for k,lab,icn,rows in NOW_STOPS)
panels=''.join(f"<div class='tabpanel' role='tabpanel' id='tp-{k}' aria-labelledby='tab-{k}'{'' if k==STOP_ON else ' hidden'}>{''.join(row(l,t) for l,t in rows)}</div>" for k,lab,icn,rows in NOW_STOPS)
_stopsby={k:rows for k,lab,icn,rows in STOPS}

# ---------- topic library, grouped by when you need it ----------
def ixrow(s): return f"<a class='ix {s['cls']}' href='#{s['id']}'><span class='ix-num' aria-hidden='true'>{s['n']}</span><span class='ix-b'><b>{esc(NAV[s['id']])}</b><span class='d'>{esc(DESC[s['id']])}</span></span><span class='ix-c'>{len(s['qs'])}<span> answers</span></span></a>"
LIBRARY=''.join(f"<div class='lib-ph'><p class='lib-h'><b>{esc(t)}</b><span>{esc(d)}</span></p><nav class='index' aria-label='{esc(t)}'>{''.join(ixrow(SEC[i]) for i in ids)}</nav></div>" for t,d,ids in PHASES)

INTENTS=(f"<div class='intents'>"
 f"<article class='intent in-new'><a class='in-main' href='#welcome'><span class='in-ico'>{ic('flag')}</span><span class='in-k'>Start here</span><b class='in-t'>Your first week, step by step</b><span class='in-d'>Six steps, each one a tap away. New here? Start with your city.</span></a>"+"<ol class='in-steps in-steps-l' aria-label='Your first week'>"+''.join(f"<li><a href='{h}'{x}><b>{k+1}</b><span>{t}<small>{d}</small></span></a></li>" for k,(t,d,h,x) in enumerate([
   ('Pick your city','Pickups and team leader','#city',''),('Join the group chat','Pickup times are pinned','#',' data-group-open'),('Book your missions','New ones every Tuesday','#booking-steps',''),
   ('Collect your packs','One per mission','#pickups-steps',''),('Scan every pack','In the Pickup tab',qhref("How do I scan my packs into the app?")[0],''),('Go!','Check in, hand out, check out',qhref("How do I check in?")[0],'')]))+"</ol>"
 f"<a class='btn in-go' href='#welcome'>Walk me through all 6{ic('right')}</a></article>"
 f"<article class='intent in-week'><a class='in-main' href='#week'><span class='in-ico'>{ic('cal')}</span><span class='in-k'>Planning my week</span><b class='in-t'>Book first, then plan your pickup</b><span class='in-d'>No booking, no packs. Book as far ahead as you can, then collect them all at one pickup.</span></a>"
 f"<a class='in-next' href='#city' data-city-next><span>Pick your city to see your next pickup</span>{ic('right')}</a>"
 f"<div class='in-ls'>{qa('Can I book for today or tomorrow?','Can I book a mission for today or tomorrow?')}{qa('None of the pickup times work for me','None of the pickup times work for me. What should I do?')}{qa('I need to move a mission','I can\'t make a mission I\'ve booked. What should I do?')}</div>"
 f"<a class='btn in-go' href='#week'>Plan my week{ic('right')}</a></article>"
 f"<article class='intent in-now'><div class='how-sky' aria-hidden='true'></div><a class='in-main' href='#now'><span class='in-ico'>{ic('compass')}</span><span class='in-k'>On a mission now</span><b class='in-t'>Check in, find the people, hand out</b><span class='in-d'>Quick fixes and answers for the moments that come up while you're out.</span></a>"
 f"<div class='in-ls'>{qa('My spot is empty. Can I move?','There is no one at my location. What should I do?')}{qa('Your mission card: everything on one screen','#mission-card')}{qa('How do I check in?','How do I check in?')}{qa('I can\'t check in','#fix-checkin')}{qa('I\'m running late','#urgent-late')}</div>"
 f"<a class='btn in-go' href='#now'>I'm on a mission{ic('right')}</a></article>"
 f"<article class='intent in-ask'><a class='in-main' href='#top-questions'><span class='in-ico'>{ic('star')}</span><span class='in-k'>Asked most</span><b class='in-t'>The questions we get every week</b><span class='in-d'>Pay day, referrals and packs that won't scan, answered in one tap.</span></a>"
 f"<a class='in-next' href='{qhref("When will I get paid?")[0]}'><span><small>Pay day calculator</small><b>Pick your mission date, see your pay day</b></span>{ic('right')}</a>"
 f"<div class='in-ls'>{qa('When do I get paid?','When will I get paid?')}{qa('How do referrals work?','How do referral bonuses work?')}{qa('My packs won\'t scan','#fix-scan')}</div>"
 f"<a class='btn in-go' href='#top-questions'>All the most-asked questions{ic('right')}</a></article>"
 f"</div>")

HOME=f"""<section class="view home" id="home" data-view="home" data-name="Home">
<header class="hm-hero">
<div class="hm-map">{MAP}</div>
<figure class="hm-lens">{LENS}<figcaption><b>Up close at the exit</b><span>Every person gets a flyer, hand to hand</span></figcaption></figure>
<div class="hm-copy">
<h1>How can we help?</h1>
<p class="hm-sub">Search any question, or jump straight to what you need.</p>
<div class="searchbox-big" id="searchbox-big"><label class="search-big" for="q-big"><span class="sr">Search the guide</span>{ic('search')}<input id="q-big" type="search" placeholder="Search, e.g. “pickup”, “invoice”, “red circle”" autocomplete="off" enterkeyhint="search" role="combobox" aria-expanded="false" aria-controls="results-big" aria-autocomplete="list"><kbd>/</kbd></label></div>
<div class="results results-big" id="results-big" role="listbox" aria-label="Search results" hidden></div>
<a class="hm-flow" href="#week" aria-label="How it works: book in the app, then plan your pickup, then collect, scan and go"><span class="hf-l">How it works</span><span class="hf-s"><b>1</b>Book in the app</span>{ic('right','i hf-a')}<span class="hf-s"><b>2</b>Plan your pickup</span>{ic('right','i hf-a')}<span class="hf-s"><b>3</b>Collect, scan, go</span></a>
<div class="chips"><span class="chips-l">Popular</span>{chips}</div>
<a class="urgent-pill" href="#urgent"><span class="pulse" aria-hidden="true"></span><span class="up-t"><b>Mission help and change requests</b><small>At your mission, running late, or your packs won't scan</small></span>{ic('right')}</a>
</div>
</header>
<section class="block" id="start">{hh("Jump to what you need","New, planning your week, out on a mission, or just a quick question? Start with the one that fits.")}{INTENTS}</section>
<section class="block zch-b" aria-label="Every mission is checked">{ZEROCHECK_HOME()}</section>
<section class="block notices" id="notices" data-notices hidden></section>
<section class="block" id="top-questions">{hh('Asked most','Start here. These answer most questions.')}
<div class="top7"><ol class="tlist">{top_items}</ol></div></section>
<section class="block" id="earn">{hh('Earn more','Two ways to earn on top of your missions.')}
<div class="earn">
<a class="earn-c k9" href="{qhref('How do referral bonuses work?')[0]}"><span class="earn-n">1,400 kr</span><b>For every friend you refer</b><span>You both get 1,400 kr. Yours is paid once they've done 8 missions. We've got lots of spots to fill right now.</span><span class="earn-go">How referrals work{ic('right')}</span></a>
<a class="earn-c k8" href="{qhref('Is there a bonus for doing more missions?')[0]}"><span class="earn-n">+400 DKK</span><b>For 8 missions in one week</b><span>While it's running. The week runs Monday to Sunday, and the 400 DKK is paid with the following week's pay.</span><span class="earn-go">See the details{ic('right')}</span></a>
</div></section>
<section class="block" id="topics">{hh('All topics',f'{NQ} answers in {len(SECTIONS)} topics, in the order your week happens.',f"<a class='more-link' href='#index'>A to Z index{ic('right')}</a>")}<div class="lib">{LIBRARY}</div></section>
<section class="block help-band" aria-label="More help">
<a class="hb hb-stuck" href="#contact"><span class="hb-ico">{ic('help')}</span><span class="hb-t"><b>Still stuck?</b><span>See who to message for what, and get a ready-to-send message.</span></span>{ic('right')}</a>
<a class="hb hb-urg" href="#urgent"><span class="hb-ico">{ic('swap')}</span><span class="hb-t"><b>Mission help and change requests</b><span>At your mission, running late, or the pack fixes didn't work.</span></span>{ic('right')}</a>
</section>
</section>"""

# ---------- Planning my week ----------
WEEK=f"""<section class='view sec k1' id='week' data-view='week' data-name='Planning my week' hidden>
<header class='page-h'><span class='page-bg' aria-hidden='true'>{ic('cal')}</span><span class='page-ico'>{ic('cal')}</span><div class='page-t'><p class='eyebrow'>Your week</p><h1>Planning my week</h1><p class='key'>Book first, then pick up, then go. That's the whole system, every week.</p><p class='sub'>Your packs are matched to the missions you've booked. So booking always comes first, then you attend a pickup.</p></div></header>
<ol class='wk2'>
<li class='wk2-s'><div class='wk2-h'><span class='wk2-n'>1</span><div><h2>Book all your missions first</h2><p><strong>No booking, no packs.</strong> New missions for the coming week are posted every Tuesday, and we post a reminder in your group chat. <strong>Ideally, book next week's missions by Friday</strong>, so you have time to collect all your packs. Plans change? Keep us in the loop. You can still add missions later, even the day before, if you can get your packs first.</p></div></div>
<div class='card rows'>{''.join(row(l,t) for l,t in _stopsby['book'][:4])}</div></li>
<li class='wk2-s'><div class='wk2-h'><span class='wk2-n'>2</span><div><h2>Attend a pickup</h2><p>Your city's times are below, and pinned in your group chat. Your team leader posts a pickup notice on the day or the day before: give it a thumbs up if you're coming. <strong>Plan ahead and attend one of them</strong>, ideally collecting all your packs in one go. Genuinely can't make any? Tell your team leader as early as you can.</p></div></div>
<div class='cmini' data-city-mini></div>
<div class='card rows'>{''.join(row(l,t) for l,t in _stopsby['pickup'][:3])}</div></li>
<li class='wk2-s'><div class='wk2-h'><span class='wk2-n'>3</span><div><h2>Scan your packs, then go</h2><p>Scan each pack in the Pickup tab as soon as you get it. <strong>No scan, no check-in.</strong></p></div></div>
<div class='card rows'>{''.join(row(l,t) for l,t in _stopsby['pickup'][3:])}</div></li>
</ol>
<section class='st' id='change-mission'><div class='st-h'><span class='st-n'>{ic('swap')}</span><div><h2>Need to change a mission?</h2><p>Send a change request to your team leader, with the new day and time. If they can't help, the Oppizi app chat.</p></div></div>{CHANGE_POLICY}<div class='needs'>{'{NEED:cantmake}'}{'{NEED:sick}'}</div></section>
<nav class='pager' aria-label='More'><a class='prev' href='#home'><small>{ic('left')}Back to</small><span>Home</span></a><a class='next' href='#now'><small>Next{ic('right')}</small><span>On a mission now</span></a></nav></section>"""

# ---------- On a mission now ----------
NOW=f"""<section class='view sec kink' id='now' data-view='now' data-name='On a mission now' hidden>
<header class='now-h'><div class='how-sky' aria-hidden='true'></div><p class='how-k'>On a mission now</p><h1>Check in, find the people, hand out, check out</h1><p class='now-s'>Tap where you are. Each stop shows what usually comes up there.</p>
<a class='how-urg' href='#urgent'><span class='pulse' aria-hidden='true'></span><span>Running late or can't start?</span><b>Mission help</b>{ic('right')}</a>
<a class='mc-open' href='#mission-card'>{ic('star')}<span><b>Your mission card</b><small>Everything for a mission on one screen. Screenshot it.</small></span>{ic('right')}</a></header>
<section class='block now-ci' id='now-checkin'>{hh('Checking in','Within 100 meters of your pin, tap Check in, then these 4 steps.',f"<a class='more-link' href='{qhref('How do I check in?')[0]}'>See them as pictures{ic('right')}</a>")}{CI4MINI()}
<p class='now-ci-h'><b>Can't check in?</b> Try the quick fix first. Still stuck? It depends on when it is.</p>{CFIX()}<div id='now-manual'>{CANTCI()}</div></section>
<a class='nq k4' href='{qhref("There is no one at my location. What should I do?")[0]}'><span class='nq-k'><span class='rank rank-hot'>1</span>The question we get most</span><b>My spot is empty. Can I move?</b><span class='nq-a'><strong>Yes, move!</strong> Never wait more than 20 minutes. Post a quick message in the group chat (“It's quiet here, moving to ___”) and go straight away. No need to wait for a reply. Leaving the red circle is fine.</span><span class='nq-go'>Full answer and map{ic('right')}</span></a>
<section class='block' id='now-route'>{hh('Where are you in your mission?','Tap your stop to see what usually comes up there.')}<div class='route' style='--k:0'><div class='route-line' role='tablist' aria-label='Your mission, stop by stop'>{stops}</div><div class='route-panels'>{panels}</div></div></section>
<section class='block' id='fixers'>{hh('Fix it step by step','Guided fixes for the problems that stop a mission.')}<div class='fixlist'>{fixrows}</div></section>
<section class='block'>{hh('Just letting us know?','No question needed. A quick heads-up is enough.')}<div class='needs'>{'{NEED:moving}'}</div></section>
<nav class='pager' aria-label='More'><a class='prev' href='#week'><small>{ic('left')}Back to</small><span>Planning my week</span></a><a class='next' href='#contact'><small>Need a person?{ic('right')}</small><span>Still stuck? Contact us</span></a></nav></section>"""

# ---------- Mission card (19 Nov): one screen to screenshot before heading out. Every line is from the answers ----------
MCARD=f"""<section class='view sec kink' id='mission-card' data-view='mission-card' data-name='Mission card' hidden>
<header class='mc-h'><p class='eyebrow'>Before you head out</p><h1>Your mission card</h1><p>Everything for a mission on one screen. Screenshot it and keep it on your phone.</p></header>
<div class='mc'>
<div class='mc-t mc-say'><p class='mc-k'>Say this to every person</p><p class='mc-da' lang='da'>Hej! 200 kr. rabat på din Uber Eats-bestilling.</p><p class='mc-pr'>Hai! To hun-dra kroh-na ra-bat pon deen oo-ber Eats be-<b>STIL</b>-ing.</p><p class='mc-en'>200 DKK off Uber Eats across the first 2 orders, for new customers.</p></div>
<div class='mc-t k3'><p class='mc-k'>{ic('check-in')}Check in</p><p class='mc-big'>20 min before <span>to</span> 30 min after</p><p>Within 100 meters of the pin. A photo of the whole, unopened pack, a clear photo of the code, the matching code, then a selfie in your campaign jacket.</p></div>
<div class='mc-t k4'><p class='mc-k'>{ic('handing-out')}Hand out, every person</p><ol><li>Stand beside the flow</li><li>Eye contact and a smile</li><li>Say the offer</li><li>Arm out, flyer face up</li><li>Get them to scan</li></ol></div>
<div class='mc-t k7'><p class='mc-k'>{ic('location')}Quiet spot?</p><p class='mc-big'>20 minutes, max</p><p>Post “It's quiet here, moving to ___” in the group chat and go. Ignore the app's “Everything Ok?”.</p></div>
<div class='mc-t k3'><p class='mc-k'>{ic('flag')}Check out</p><p class='mc-big'>Pack empty <span>or</span> 3 hours</p><p>Whichever comes first. Enter how many flyers you have left.</p></div>
<div class='mc-t mc-man k3'><p class='mc-k'>{ic('check')}Can't check in?</p><p><b>Monday to Friday, 9:00 AM to 5:30 PM:</b> post in your group chat or the Oppizi app chat, and we'll help. <b>Weekends and out of hours:</b> do your mission anyway, with a manual check-in in the Oppizi app chat.</p><a href='#manual-checklist'>The manual check-in checklist{ic('right')}</a></div>
<div class='mc-t mc-zero'><p class='mc-k'>{ic('flag')}Every mission is checked</p><p class='mc-big'>A zero is always reviewed</p><p>0 scans, 0 sign-ups or 0 first-time eaters.</p></div>
<div class='mc-t k1'><p class='mc-k'>{ic('contact')}Need help?</p><p class='mc-big mc-sm'>Group chat, then your team leader, then the Oppizi app chat</p></div>
</div>
<nav class='pager' aria-label='More'><a class='prev' href='#now'><small>{ic('left')}Back to</small><span>On a mission now</span></a><a class='next' href='#offer'><small>The full how-to{ic('right')}</small><span>How to Do a Mission</span></a></nav></section>"""
# ---------- My city ----------
CITYPAGE=f"""<section class='view sec k2' id='city' data-view='city' data-name='My city' hidden>
<header class='page-h city-h'><span class='page-bg' aria-hidden='true'>{ic('location')}</span><span class='page-ico'>{ic('location')}</span><div class='page-t'><p class='eyebrow'>My city</p><h1 data-city-h1>Your city</h1><p class='key'>When and where to collect your packs, and who to message.</p>{city_picker()}</div></header>
<div class='cpage' data-city-page></div>
<nav class='pager' aria-label='More'><a class='prev' href='#week'><small>{ic('left')}Back to</small><span>Planning my week</span></a><a class='next' href='{qhref("None of the pickup times work for me. What should I do?")[0]}'><small>Can't make it?{ic('right')}</small><span>None of the pickup times work</span></a></nav></section>"""

# ---------- For team leaders: lock in the week, run the pickups, meet every new BA, and who messages who ----------
# Only what OPJ has stated: the Team Leader Role slides, her 19 Oct contact rules, and her 20 Oct brief (lock in pickups on Monday, pin them, meet every new BA)
def tpl(title,text,note='',opj=False):
    return (f"<div class='tpl'><p class='tpl-k'>{esc(title)}</p>{f'<p class=tpl-n>{esc(note)}</p>' if note else ''}<p class='msg-t'>{ph(text).replace(chr(10),'<br>')}</p>"
            f"<div class='tpl-f'><button type='button' class='btn btn-sm btn-primary' data-copy='{html.escape(text,quote=True)}'>{ic('copy')}<span>Copy message</span></button></div></div>")
def _sth(n,title,sub): return f"<div class='st-h'><span class='st-n'>{n}</span><div><h2>{title}</h2><p>{sub}</p></div></div>"
def _tlx(q,a,hd=None,cells=None,kind=''):
    if cells:
        row=(f"<div class='tlx-sheet' style='--n:{len(cells)}'>"+''.join(f"<span class='tlx-h'>{h}</span>" for h in hd)
             +''.join(f"<span class='tlx-c {kind}'>{c}</span>" for c in cells)+"</div>")
    else: row=f"<p class='tlx-ok'>{ic('check')}<span>Nothing to do</span></p>"
    return f"<li class='tlx-i'><b>{q}</b><p>{a}</p>{row}</li>"
_H4=['Type','Day or date','Start','End']
TL_CASES=''.join([
 _tlx("Same times as usual?","Your usual times are the grey <b>Every week</b> rows. They repeat every week by themselves."),
 _tlx("A different time on one date?","Add one row. It replaces your usual pickup on that date only. The week after, your usual times come back by themselves.",_H4,["This date only","<i data-ex='4'>Fri</i>","9:00 AM","10:00 AM"],'dt'),
 _tlx("An extra pickup?","The same kind of row. Want two pickups that day? Add one row for each, including the usual one.",_H4,["This date only","<i data-ex='5'>Sat</i>","10:00 AM","11:00 AM"],'dt'),
 _tlx("No pickup on a date?","Add a Cancelled row. Leave Start empty to cancel the whole day, or put the start time to cancel just that pickup.",_H4,["Cancelled","<i data-ex='3'>Thu</i>","",""],'cx'),
 _tlx("Your usual times change for good?","Change the <b>Every week</b> row itself.",_H4,["Every week","Tuesday","3:00 PM","4:00 PM"],'wk'),
 _tlx("A message for your team?","Add a Notice row with the last day to show it. It disappears by itself after that date.",['Type','Day or date','Note'],["Notice","<i data-ex='6'>Sun</i>","New missions are out, book now!"],'nt'),
])
TL_SHEETS=''.join(f"<a class='tl-sb' data-tl-sheet='{c['id']}' href='https://docs.google.com/spreadsheets/d/{SHEET_IDS[c['id']]}/edit' target='_blank' rel='noopener'><span class='tl-sb-i'>{ic('cal')}</span><span class='tl-sb-t'><small>Pickup sheet</small><b>{c['name']}</b></span>{ic('right')}</a>" for c in CITIES)
TL_NEW=[
 ("Show them the guide","Everything they need is in here. Get them to search it first, before they message anyone.","#home","Home"),
 ("Book their missions, together","Right there with you. Book, book ahead, and keep us in the loop: new missions go up every Tuesday, and ideally next week's are booked by Friday. They can still add missions the day before if they can get their packs. Up to 3 missions a day.","#booking","Booking"),
 ("Scan their packs","Every pack into their Pickup tab before they leave. No scan, no check-in.",qhref("How do I scan my packs into the app?")[0],"Scanning"),
 ("Walk through a mission","Check in from 20 minutes before to 30 minutes after the start. The pin is only for checking in, so they move to where the people are, and never wait more than 20 minutes in a quiet spot. Check out once the pack is handed out, or at 3 hours.","#now","On a mission"),
 ("Hand out together","Show them how, let them practise while you watch, and give tips. Strong BAs are confident, vocal, friendly, always moving, and positive when people say no.",qhref("What does proper distribution look like?")[0],"Handing out"),
 ("Explain what we track","Scans, sign-ups and first-time eaters on every mission, and location during it. A zero in any of them, or a whole pack handed out without solid numbers, means that mission is reviewed. Explain it plainly, so nothing surprises them.","#tracking","Tracking"),
 ("Who to message","The group chat for pickups and questions during a mission, then you. If you can't help, the Oppizi app chat. Manual check-ins (weekends and out of hours) and pay questions always go in the app chat.","#contact","Contact"),
 ("Notifications on","Turn on notifications for the Oppizi app together, so they don't miss replies or new missions.","#contact","Contact"),
 ("Pay, and earning more","450 DKK a mission, plus 7.5 DKK for every first-time eater, paid on a Friday, two weeks after the week of their missions. And 1,400 kr for every friend they refer who completes 8 missions.",qhref("When will I get paid?")[0],"Pay"),
]
TL_NEW_HTML=''.join(f"<li class='tln-i'><label class='tln-c'><input type='checkbox'><span class='tln-box' aria-hidden='true'>{ic('check')}</span><span class='tln-t'><b>{esc(t)}</b><span>{esc(d)}</span></span></label><a class='tln-go' href='{h}'><span>{esc(lab)}</span>{ic('right')}</a></li>" for t,d,h,lab in TL_NEW)
TL_WELCOME="Welcome to the [city] team, [name]! Everything you need is in the BA Field Guide: "+LIVE_URL+"\nFirst, book your missions in the Oppizi app, as far ahead as you can, and keep us in the loop. This week's pickup times are pinned at the top of this chat. Then come to one of this week's pickups. You'll collect your jacket, and we'll go through everything together before you head out."
IC['truck']='<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>'
TL_DUTIES=[
 ('pickups','Pickups','Every week',"3 pack pickup sessions a week, around an hour each. You choose the days and times, lock them in every Monday, post a pickup notice on the day or the day before, check bookings, and make sure every pack is scanned before it leaves."),
 ('handing-out','Onsite training','Every new BA',"Train each new BA before you hand over any packs, back-to-back with a pickup. Show them how to distribute, let them practise while you watch, and give tips. Then tell the Oppizi team who you think is strong."),
 ('users','Your team and the group chat','Every week',"Pin the week's pickup times every Monday, then post a pickup notice on the day or the day before each one. Add new team members as they join and welcome them in, so they start connected."),
 ('truck','Delivery','Once per campaign',"Meet the delivery drivers and move the packs into the storage location. Receive, store, organise. Packs arrive in the exact number the planned missions need."),
 ('check','Offboarding','When a BA finishes',"Collect their jacket and materials, and make sure everything is returned and organised. Every jacket and every unused pack comes back into storage."),
 ('location','Local knowledge','Any time',"Is a spot actually busy at that hour? Is there a better corner 200 m away, or a better time? Tell the Oppizi team as you see it. No need to wait for a formal review."),
 ('star','Extras','Occasionally',"Smaller tasks that support the campaign, like receiving a delivery of jackets or shipping materials out to a BA. Not part of the weekly routine."),
]
TL_DUTY_HTML=''.join(f"<li class='tlr-i'><span class='tlr-ic'>{ic(i)}</span><div><p class='tlr-h'><b>{esc(t)}</b><em>{esc(f)}</em></p><p>{esc(d)}</p></div></li>" for i,t,f,d in TL_DUTIES)
TL_YOU=["Receiving the delivery","Your pickup sessions every week","Onsite training for every new BA","Offboarding jackets and materials","Your team and the group chat","Local knowledge on locations and times"]
TL_US=["Setting up the storage location","Coordinating the delivery","The group chat and your team's contact sheet","The platform, missions and rescheduling","Locations, rosters and reporting"]
TL_ROLE=(f"<section class='st' id='tl-role'><div class='st-h'><span class='st-n'>{ic('users')}</span><div><h2>Your role</h2><p>What a team leader does, and what Oppizi looks after.</p></div></div>"
  f"<ul class='tlr'>{TL_DUTY_HTML}</ul>"
  f"<div class='tlw2'><div class='tlw2-c tlw2-you'><p class='tlw2-k'>You</p><ul>{''.join(f'<li>{esc(x)}</li>' for x in TL_YOU)}</ul></div>"
  f"<div class='tlw2-c'><p class='tlw2-k'>Oppizi</p><ul>{''.join(f'<li>{esc(x)}</li>' for x in TL_US)}</ul></div></div>"
  f"<p class='tlx-f'>You're paid per completed team leader activity. The rates are in your Team Leader Role slides.</p></section>")
TL_BA4=("Hi team! Four things to know, so we're all on the same page:\n\n1. The BA Field Guide is your first stop: "+LIVE_URL+"\nSearch one word, like \u201cpickup\u201d or \u201cpaid\u201d.\n\n"
 "2. Questions? Ask here in the group chat first, then your team leader. If they can't help, the Oppizi app chat. Manual check-ins (weekends and out of hours) and pay questions always go in the app chat.\n\n"
 "3. This group chat is for pickups and team updates. This week's pickup times are pinned at the top.\n\n"
 "4. Turn on notifications for the Oppizi app, so you don't miss replies or new missions.")

import datetime as _dt
GOAL_ASOF='Tue 20 Oct'
GOAL_WEEKS=[39,40,41,42]                                 # complete weeks; week 43 is this week
GOAL_NOW=_dt.date(2026,10,19)                            # week 43, this week
# goal a week, last planned week, campaign total and done (platform), done in each full week, this week so far
GOALS={'copenhagen':dict(goal=45,last=49,total=541,done=110,weeks=[13,29,20,29],now_done=7,now_live=1,now_booked=35,now_open=78,next_booked=10,next_open=107),
 'aarhus':dict(goal=25,last=49,total=301,done=56,weeks=[16,12,8,11],now_done=2,now_live=1,now_booked=8,now_open=49),
 'odense':dict(goal=20,last=50,total=241,done=37,weeks=[4,11,5,16],now_done=0,now_live=0,now_booked=16,now_open=51),
 'aalborg':dict(goal=20,last=50,total=241,done=53,weeks=[10,11,12,17],now_done=2,now_live=0,now_booked=10,now_open=44)}
GOAL_ALL=dict(goal=110,total=1340,done=264,weeks=[45,63,45,73])
def _whole(x): return int(x+0.5)
def _when(d,month_only=False):
    m=d.strftime('%B')
    if month_only: return m
    return ('in early ' if d.day<=10 else 'in mid\u2011' if d.day<=20 else 'at the end of ' if m=='February' else 'in late ')+m
def _pace(g):
    avg=sum(g['weeks'])/len(g['weeks']); left=g['total']-g['done']
    return avg, GOAL_NOW+_dt.timedelta(days=left/avg*7)
def goal_block(cid):
    g=GOALS[cid]; c=[x for x in CITIES if x['id']==cid][0]; avg,fin=_pace(g)
    plan=_when(_dt.date.fromisocalendar(2026,g['last'],7)).replace('in ','',1)
    now=g['now_done']+g['now_live']+g['now_booked']; top=max([g['goal'],now]+g['weeks'])*1.18
    bars=''.join(f"<div class='tlg-b'><span class='tlg-bar' style='height:{v/top*100:.1f}%'><i>{v}</i></span></div>" for v in g['weeks'])
    dn=g['now_done']+g['now_live']
    bars+=(f"<div class='tlg-b tlg-now'><span class='tlg-bk' style='height:{g['now_booked']/top*100:.1f}%'><i>{now}</i></span>"
           f"<span class='tlg-bar' style='height:{dn/top*100:.1f}%'></span></div>")
    def _rng(w):
        a=_dt.date.fromisocalendar(2026,w,1); b=a+_dt.timedelta(days=6)
        return f"{a.day}\u2013{b.day} {b.strftime('%b')}" if a.month==b.month else f"{a.day} {a.strftime('%b')} \u2013 {b.day} {b.strftime('%b')}"
    labels=''.join(f"<span><b>Week {w}</b><small>{_rng(w)}</small></span>" for w in GOAL_WEEKS)
    _nw=GOAL_NOW.isocalendar()[1]
    labels+=f"<span class='is-now'><b>Week {_nw}</b><small>{_rng(_nw)}</small><em>This week</em></span>"
    parts=([f"{g['now_done']} done"] if g['now_done'] else [])+([f"{g['now_live']} on a mission now"] if g['now_live'] else [])+[f"{g['now_booked']} booked"]
    so=(', '.join(parts[:-1])+' and '+parts[-1]) if len(parts)>1 else parts[0]
    nxt=f" Next week: {g['next_booked']} of {g['next_open']} booked so far." if g.get('next_open') else ''
    return (f"<section class='tlg' data-tl-goal='{cid}' hidden aria-label='Where {c['name']} is'>"
      f"<div class='tlg-top'><div><p class='tlg-k'>{ic('flag')}<span>Where {c['name']} is</span></p><h2>The goal is {g['goal']} missions a week. We're doing {_whole(avg)}.</h2></div><p class='tlg-as'>Updated {GOAL_ASOF}</p></div>"
      f"<div class='tlg-grid'><figure class='tlg-fig'><div class='tlg-ch' role='img' aria-label='Missions done each week in {c['name']}: {', '.join(map(str,g['weeks']))}. This week so far: {now}. Goal: {g['goal']} a week.'>"
      f"<span class='tlg-gl' style='bottom:{g['goal']/top*100:.1f}%'><span>Goal {g['goal']}</span></span>{bars}</div>"
      f"<div class='tlg-lb'>{labels}</div><figcaption class='tlg-lg'><span><i class='lg-d'></i>Done</span><span><i class='lg-b'></i>Booked</span></figcaption></figure>"
      f"<div class='tlg-side'><div class='tlg-st'><b>{g['done']}<small> / {g['total']}</small></b><span>missions done so far this campaign</span></div>"
      f"<div class='tlg-st'><b>{now}<small> / {g['goal']}</small></b><span>this week so far: {so}, with {g['now_open']} missions in the app.{nxt}</span></div></div></div>"
      f"<p class='tlg-warn'><b>At this pace, {c['name']} finishes {_when(fin)} instead of {plan}.</b> How we close the gap: new missions for the coming week go up every Tuesday. Encourage your BAs to book them, so ideally every mission is booked by the end of that week, before the new week starts.</p>"
      "</section>")
_aavg,_afin=_pace(GOAL_ALL)
GOAL_ALL_LINE=(f"<p class='tlg-all'><b>All of Denmark:</b> {GOAL_ALL['done']} of {GOAL_ALL['total']:,} missions done. The plan is {GOAL_ALL['goal']} a week and we're averaging {_whole(_aavg)}, "
               f"so at this pace we finish in {_when(_afin,True)} instead of December.</p>")
TL_GOALS=("<div class='tlg-wrap'>"+''.join(goal_block(k) for k in ['copenhagen','aarhus','odense','aalborg'])
          +f"<p class='tlg tlg-none' data-tl-goal-none>{ic('flag')}<span>Pick your city at the top of this page to see its goal and this week's bookings.</span></p>{GOAL_ALL_LINE}</div>")
TLPAGE=f"""<section class='view sec k6' id='team-leaders' data-view='team-leaders' data-name='For team leaders' data-live='{LIVE_URL}' hidden>
<header class='page-h'><span class='page-bg' aria-hidden='true'>{ic('users')}</span><span class='page-ico'>{ic('users')}</span><div class='page-t'><p class='eyebrow'>For team leaders</p><h1>Lead your team</h1><p class='key'>Your team looks to you first. Lock in the week, meet every new BA, and keep everyone booked and moving.</p><p class='sub'>How you manage and motivate your team is yours. This page makes the process clear, and writes your weekly post for you.</p>{city_picker('Your city')}</div></header>
{TL_GOALS}
<ol class='tl3'>
<li><a href='#tl-sheet'><span class='tl3-n'>1</span><span class='tl3-k'>Every Monday</span><b>Lock in the week's pickups</b><span>Poll if you need to, lock the times into your sheet, then post and pin them.</span></a></li>
<li><a href='#tl-pickup'><span class='tl3-n'>2</span><span class='tl3-k'>Every pickup</span><b>Check bookings, scan every pack</b><span>Nobody leaves without scanning.</span></a></li>
<li><a href='#tl-new'><span class='tl3-n'>3</span><span class='tl3-k'>Every BA, new and existing</span><b>Brief them</b><span>New BAs before any packs, everyone else at their next pickup.</span></a></li>
</ol>
<p class='tl3-more'><a href='#tl-role'>Your full role, and who does what{ic('right')}</a></p>
{TL_ROLE}
<section class='st' id='tl-sheet'>{_sth(1,"Every Monday: lock in the week's pickups","Your team plans their week around these times, so set them first thing.")}
<p class='tlm-pre'><b>Need to gauge which times suit your team?</b> Run a quick poll in the group chat on Monday first, then lock the times in below.</p>
<ol class='tlm'>
<li class='tlm-s'><p class='tlm-h'><span>A</span>Open your city's sheet</p><div class='tl-sheets'>{TL_SHEETS}</div></li>
<li class='tlm-s'><p class='tlm-h'><span>B</span>Make it match this week</p><ul class='tlx'>{TL_CASES}</ul><p class='tlx-f'>Times like 9:00 AM, dates like Fri 23 Oct. Rows with a past date hide themselves. Please don't rename the columns.</p></li>
<li class='tlm-s'><p class='tlm-h'><span>C</span>Check what your team sees</p><div data-tl-sync></div><div class='tl-wk' data-tl-week></div><p class='tlx-f'>The guide picks up your changes within a few minutes. Refresh this page to check.</p></li>
<li class='tlm-s'><p class='tlm-h'><span>D</span>Post it in the group chat, and pin it</p><div class='tl-post' data-tl-post><p class='tl-post-k'>Written for you from your sheet</p><p class='msg-t' data-tl-post-t></p><div class='tpl-f'><button type='button' class='btn btn-sm btn-primary' data-tl-copy>{ic('copy')}<span>Copy message</span></button><a class='btn btn-sm' href='#' data-group-open>{ic('whatsapp')}<span>Open the group chat</span></a></div></div></li>
</ol></section>
<section class='st' id='tl-pickup'>{_sth(2,'At every pickup','Every pack that leaves storage is assigned to someone.')}
<div class='tlp'>
<div class='tlp-i'><span class='tlp-ic'>{ic('booking')}</span><b>Check bookings</b><p>Bring a laptop or phone with your Oppizi login. It shows what each person booked, so everyone leaves with the right packs.</p></div>
<div class='tlp-i tlp-hot'><span class='tlp-ic'>{ic('pickups')}</span><b>Nobody leaves without scanning</b><p>Every pack goes into that person's Pickup tab before they go. There are no spare packs: one lost pack is one mission that can't be done, unless we rebuild it from leftovers (below).</p></div>
<div class='tlp-i tlp-wide'><span class='tlp-ic'>{ic('star')}</span><b>Leftover flyers? Keep them in storage</b><p>When a BA brings back the flyers they didn't hand out (say 100 from a pack of 600), keep them in the storage unit. It isn't offboarding, and please don't throw them away. We use them in two ways:</p>
<ul class='tlp-l'><li><strong>To replace a lost pack.</strong> Put one sealed pack next to a bundle of leftovers and stack the leftovers until they're the same height, about 600. Wrap or tape them, and that pack can go out on a mission.</li><li><strong>For onsite training</strong>, which we'll do more of once bookings are steady.</li></ul></div>
</div>
<a class='tlp-i tlp-wide tlp-say' href='#tl-one'><span class='tlp-ic'>{ic('booking')}</span><b>Say the five points, every time</b><p>Go through the five points in section 5 with everyone who comes, new and existing BAs, starting with booking.</p></a>
<div class='tpl tl-notice' data-tl-notice><p class='tpl-k'>Pickup reminder, the day before (or on the day)</p><p class='tpl-n'>Post it before each pickup. Your team reacts with a thumbs up, so you know who to expect.</p>
<div class='tln2'><label><span>Which pickup?</span><select data-tln-pick></select></label><label><span>Where will you wait for them?</span><input data-tln-where placeholder='e.g. the main entrance' autocomplete='off'></label></div>
<p class='msg-t' data-tln-t></p><div class='tpl-f'><button type='button' class='btn btn-sm btn-primary' data-tln-copy>{ic('copy')}<span>Copy message</span></button><a class='btn btn-sm' href='#' data-group-open>{ic('whatsapp')}<span>Open the group chat</span></a></div></div>
</section>
<section class='st' id='tl-new'>{_sth(3,'Brief every new BA, and all your existing BAs','The way we message and book is new to everyone, so everyone gets this briefing. New BAs: before they get any packs, back-to-back with a pickup. Existing BAs: at their next pickup. Go through it together on their phone, and tick as you go.')}
<div class='tln' data-tln><div class='tln-top'><p class='tln-p'><b data-tln-n>0</b> of {len(TL_NEW)} done</p><button type='button' class='btn btn-sm btn-ghost' data-tln-clear>Clear for the next BA</button></div>
<ol class='tln-l'>{TL_NEW_HTML}</ol>
<p class='tln-after'>{ic('star')}<span><b>Afterwards:</b> tell the Oppizi team who you think is strong.</span></p></div>
{tpl("Welcome someone new to the group",TL_WELCOME,note="Post this when you add someone to the group.")}
</section>
<section class='st' id='tl-comms'>{_sth(4,'Who messages who','So every message lands in the right place, and gets dealt with fastest.')}
<div class='tlc'>
<div class='tlc-l'><p class='tlc-k'>Your team</p>
<div class='tlc-ch tlc-main'><p class='tlc-t'>{ic('users')}<b>The group chat, then you</b><em>First</em></p><p>Pickups and questions during a mission go in the group chat. Anything just about them comes to you. If you can't help, they use the Oppizi app chat. Pay questions and manual check-ins (weekends and out of hours) always go in the app chat.</p></div>
<div class='tlc-ch'><p class='tlc-t'>{ic('whatsapp')}<b>The group chat</b></p><p>Pickups, reminders and team updates. The week's pickup times are pinned at the top.</p></div>
</div>
<div class='tlc-ar' aria-hidden='true'>{ic('right')}</div>
<div class='tlc-l'><p class='tlc-k'>You</p>
<div class='tlc-ch'><p class='tlc-t'><b>A question from a BA</b></p><p>Search the guide, find the answer, tap Copy link and send it to them. 99% of questions are covered there, and the more people use it, the better.</p></div>
<div class='tlc-ch'><p class='tlc-t'><b>A change request comes to you</b></p><p>Pass it on in the Oppizi app chat.</p></div>
<div class='tlc-ch'><p class='tlc-t'><b>Who's strong, a dead spot, a better time</b></p><p>Tell the Oppizi team as you see it. Your local knowledge changes results.</p></div>
<div class='tlc-ch'><p class='tlc-t'><b>Someone leaves</b></p><p>Collect their jacket and any unused packs, back into storage.</p></div></div>
<div class='tlc-ar' aria-hidden='true'>{ic('right')}</div>
<div class='tlc-l'><p class='tlc-k'>Oppizi</p>
<div class='tlc-ch tlc-op'><p class='tlc-t'><b>Makes the change in the platform</b></p><p>And looks after locations, rosters and results.</p></div>
<div class='tlc-ch tlc-op'><p class='tlc-t'><b>The Oppizi team is on hand to help</b></p><p>The Oppizi team is available to help if needed. This is about everyone sorting things out themselves first, and sending each request to the place where it gets dealt with fastest.</p></div></div>
</div>
{tpl("Pass a change request on","Hi! Change request from [name]: their mission on [day] at [time] at [location]. They'd like to move it to [new day] at [new time]. Reason: [unwell / can't make it].",note="Send it in the Oppizi app chat.")}
</section>
<section class='st' id='tl-one'>{_sth(5,'Say this at every pickup','The same five points in every city. Keep saying them until everyone knows them by heart.')}
<ol class='tl1m'>
<li class='tl1m-1'><b>Book, book ahead, and keep us in the loop.</b><span>New missions for the coming week go up every Tuesday. Ideally, book next week's by Friday, so you have time to collect your packs. You can still add missions the day before if you can get your packs first.</span></li>
<li><b>The BA Field Guide is your first stop.</b><span>Search one word, like “pickup” or “paid”.</span></li>
<li><b>Questions? The group chat, then me.</b><span>If I can't help, the Oppizi app chat. Manual check-ins (weekends and out of hours) and pay questions always go in the app chat.</span></li>
<li><b>The group chat is for pickups and team updates.</b><span>This week's pickup times are pinned at the top. Plan ahead and attend one.</span></li>
<li><b>Turn on notifications for the Oppizi app.</b><span>So you don't miss replies or new missions.</span></li>
</ol>
<p class='tl1m-how'><b>Say these out loud, at every pickup</b>, to new and existing BAs alike. They're not a message to post: they land far better face to face, and they stick when they're repeated. Rather only take calls after hours? Just say “call me”. And when someone asks you something, send them the answer link from the guide.</p>
</section>
<p class='tl-end'>How you manage and motivate your team is yours. This just makes the process clear, and who does what.</p>
<nav class='pager' aria-label='More'><a class='prev' href='#home'><small>{ic('left')}Back to</small><span>Home</span></a><a class='next' href='#city'><small>What your team sees{ic('right')}</small><span>My city</span></a></nav></section>"""

# ---------- sidebar ----------
def _nxt(i): return SECTIONS[i+1]['cls'][1:] if i+1<len(SECTIONS) else SECTIONS[i]['cls'][1:]
# ---------- sidebar: a help ladder, top to bottom ----------
# 1 answers in one tap (what people text about most)  2 your next pickup  3 every topic, in mission order  4 a person, last
HINT={'booking':'When to book, changing a mission','pickups':'When, where, scanning packs','location':'Quiet spot, what counts, weather',
      'check-in':'How to check in, times, checking out','offer':'The offer and handing out','pay':'Pay days, bank, tax, bonuses',
      'promotions':'Extra 400 DKK, 1,400 kr referrals','tracking':'What counts, and how it\'s checked'}
def _station(s):
    k=SECTIONS.index(s); std=bool(s.get('badge'))
    return (f"<a class='nav-i nav-topic{' st-std' if std else ''} {s['cls']}' style='--next:var(--s{_nxt(k)})' href='#{s['id']}' data-view='{s['id']}'>"
            f"<span class='nav-n'>{s['n']}</span><span class='nav-t'><b>{esc(NAV[s['id']])}</b><small class='st-hint'>{esc(HINT[s['id']])}</small>"
            +(f"<small class='st-tag'>{ic('star')}The standard</small>" if std else '')+f"<small class='st-here'>You're here</small></span></a>")
ZONE_LINK={'On your mission':('#now','now','On a mission now')}
def _zone(t,ids):
    zc=SEC[ids[0]]['cls'][1:]
    if t in ZONE_LINK:
        h,v,lab=ZONE_LINK[t]
        return f"<a class='nav-i zone' style='--zc:var(--s{zc})' href='{h}' data-view='{v}'><i aria-hidden='true'></i><span>{esc(lab)}</span>{ic('right')}</a>"
    return f"<p class='zone' style='--zc:var(--s{zc})'><i aria-hidden='true'></i><span>{esc(t)}</span></p>"
nav_secs=(''+''.join(_zone(t,ids)+''.join(_station(SEC[i]) for i in ids) for t,d,ids in PHASES))
def _ans(label,href,icn,cls,view='',extra=''):
    dv=f" data-view='{view}'" if view else ''
    return f"<a class='nav-i ans {cls}' href='{href}'{dv}><span class='ans-i'>{ic(icn)}</span><span class='nav-t'>{esc(label)}</span>{extra}{ic('right','i ans-c')}</a>"
ANSWERS=(_ans("I'm late or can't make it",'#urgent','clock','k1','urgent')
 +_ans("How do I check in?",qhref("How do I check in?")[0],'check','k3')
 +_ans("I can't check in",'#fix-checkin','check-in','k3','fix-checkin')
 +_ans("My packs won't scan",'#fix-scan','pickups','k2','fix-scan')
 +_ans("My spot is empty. Can I move?",qhref("There is no one at my location. What should I do?")[0],'location','k7')
 +_ans("I can't log in to the app",'#fix-login','booking','k1','fix-login')
 +_ans("When do I get paid?",qhref("When will I get paid?")[0],'pay','k8'))
SIDE=f"""<aside class="side" id="side" aria-label="Guide navigation">
<div class="side-head"><a class="brand" href="#home"><img class="logo" src="data:image/png;base64,{{LOGO}}" alt="Oppizi" width="86" height="24"><span class="brand-name">BA Field Guide</span></a><button type="button" class="icon-btn side-close" id="side-close" aria-label="Close menu">{ic('x')}</button></div>
<nav class="nav">
<div class="doors">
<a class="nav-i door kink" href="#home" data-view="home"><span class="door-i">{ic('home')}</span><b>Home</b><small>Search it all</small></a>
<a class="nav-i door ks4" href="#welcome" data-view="welcome"><span class="door-i">{ic('flag')}</span><b>Start here</b><small>New? 6 steps</small></a>
<a class="nav-i door ks1" href="#week" data-view="week"><span class="door-i">{ic('cal')}</span><b>Your week</b><small>Book, pick up, go</small></a>
<a class="nav-i door ks9" href="#top-questions" data-view="home-top"><span class="door-i">{ic('star')}</span><b>Asked most</b><small>Top answers</small></a>
</div>
<p class="nav-label"><span>Answers in one tap</span></p>
<div class="answers">{ANSWERS}</div>
<div class="pass-w"><div class="pass" data-side-pass><a class="pass-top" href="#city"><span class="pass-k">My city</span><span class="pass-day">Pickup times</span></a></div></div>
<p class="nav-label"><span>Your mission, step by step</span></p>
<div class="line-map">{nav_secs}</div>
</nav>
<div class="side-foot"><a class="help hp-link" href="#contact" data-view="contact"><span class="hp-top"><span class="hp-n">Still stuck? Message us</span>{ic('right','i hp-go')}</span><span class="hp-tiers hp-app"><em>Group chat</em><em>Team leader</em><em>App chat</em></span><span class="hp-st" data-opj-status data-short="1"><span class="oh-dot" aria-hidden="true"></span><span class="oh-t">App chat: 9:00 AM to 5:30 PM, Mon to Fri</span></span></a></div>
</aside>"""


# ---------- related questions (similar wording, excluding ones already linked in the answer) ----------
import math,os
STOP=set("""a an the and or to of in on at for is it its i my me you your we us our do does did can could be are was what how when where why if with this that there it's i'm don't can't won't not no yes from by as up so get just will they them their any all more than then also into out about have has one see should need make sure every each""".split())
def toks(t):
    t=re.sub(r"\{(msg|ref|sec):[\w-]+\}|\{urgent\}|<[^>]+>"," ",t).lower()
    return [w for w in re.findall(r"[a-zæøå0-9]+",t) if w not in STOP and len(w)>2]
QALL=[(s_,i_,q_) for s_ in SECTIONS for i_,q_ in enumerate(s_['qs'])]
_docs=[]
for s_,i_,q_ in QALL:
    c={}
    for w in toks(q_[0]): c[w]=c.get(w,0)+3
    for w in toks(q_[1]): c[w]=c.get(w,0)+1
    _docs.append(c)
_df={}
for c in _docs:
    for w in c: _df[w]=_df.get(w,0)+1
_vecs=[]
for c in _docs:
    v={w:tf*math.log(len(_docs)/_df[w]) for w,tf in c.items()}
    n_=math.sqrt(sum(x*x for x in v.values())) or 1
    _vecs.append({w:x/n_ for w,x in v.items()})
RELATED_FIX={  # hand-picked where word overlap isn't enough: "topic.question" -> related
"1.2":["1.1","6.3","1.4"],"1.5":["1.3","1.4","1.1"],"2.1":["2.2","2.6","3.2"],"2.2":["2.1","2.9","1.4"],"2.6":["2.4","2.5","2.3"],
"2.7":["2.8","4.3","3.9"],"2.8":["2.3","2.6","2.5"],"2.9":["2.2","2.8","2.5"],"2.10":["2.11","7.4","4.1"],"2.11":["2.10","7.4","2.5"],
"3.3":["3.1","3.4","3.8"],"3.4":["3.1","3.3","3.7"],"3.5":["3.10","3.4","3.2"],"3.6":["3.5","7.1","3.1"],"3.10":["3.11","4.8","4.2"],
"3.11":["3.10","3.12","3.9"],"3.12":["3.11","3.6","4.8"],"4.1":["4.2","4.3","2.10"],"4.2":["4.3","4.1","3.9"],"4.3":["3.9","4.4","4.2"],
"4.4":["4.3","4.9","3.9"],"4.7":["4.5","4.8","4.9"],"4.9":["4.7","4.4","4.5"],"6.2":["6.4","6.3","1.1"],"7.1":["7.3","6.1","1.3"],
"7.2":["7.1","7.3","2.1"],"7.3":["7.1","4.5","7.2"],"7.4":["2.10","7.5","7.1"],"7.5":["7.1","1.3","1.1"],"8.1":["8.8","8.3","9.1"],
"8.3":["8.4","8.9","8.11"],"8.4":["8.3","8.7","8.9"],"8.9":["8.11","8.8","6.7"],"9.1":["9.2","8.1","2.4"],"9.2":["9.3","8.8","9.1"],"9.3":["9.2","9.1","8.8"]}
def _cv(k):
    if k not in OLD_TITLES: return None   # related questions aren't shown any more; old numbers that no longer exist are skipped
    t=TITLE_ALIAS.get(OLD_TITLES[k],OLD_TITLES[k])
    for s_ in SECTIONS:
        for i_,q_ in enumerate(s_['qs'],1):
            if q_[0]==t: return f"{s_['n']}.{i_}"
    return None
_rf={}
for _k,_v in RELATED_FIX.items():
    _kk=_cv(_k)
    if not _kk or _kk in _rf: continue
    _vv=[]
    for _t in _v:
        _x=_cv(_t)
        if _x and _x!=_kk and _x not in _vv: _vv.append(_x)
    if len(_vv)>=2: _rf[_kk]=_vv[:3]
RELATED_FIX=_rf
def _byn(k): n_,i_=map(int,k.split('.')); return (SECTIONS[n_-1],i_-1,SECTIONS[n_-1]['qs'][i_-1])
RELATED={}
for ai,(s_,i_,q_) in enumerate(QALL):
    key=f"{s_['n']}.{i_+1}"
    if key in RELATED_FIX: RELATED[(s_['n'],i_+1)]=[_byn(t) for t in RELATED_FIX[key]]; continue
    linked={REF[r] for r in re.findall(r"\{ref:([\w-]+)\}",q_[1])}
    sc=sorted(((sum(x*_vecs[bi].get(w,0) for w,x in _vecs[ai].items()),bi) for bi,(s2,i2,q2) in enumerate(QALL) if bi!=ai and (s2['n'],i2+1) not in linked),reverse=True)
    RELATED[(s_['n'],i_+1)]=[QALL[bi] for _,bi in sc[:3]]
if os.environ.get('RELDEBUG'):
    for (n_,i_),lst in RELATED.items():
        print(f"{n_}.{i_} {SECTIONS[n_-1]['qs'][i_-1][0]}"); [print(f"     -> {x[0]['n']}.{x[1]+1} {x[2][0]}") for x in lst]
def relhtml(n_,i_):
    return "<div class='rel'><p class='rel-l'>Related questions</p>"+''.join(f"<a class='rel-a {s2['cls']}' href='#{aid(s2,i2+1)}'><span class='mono'>{s2['n']}.{i2+1}</span><span class='rel-t'>{esc(q2[0])}</span></a>" for s2,i2,q2 in RELATED[(n_,i_)])+"</div>"

# ---------- search: extra words per answer, the way people actually ask ----------
KW={"Will I be working on my own?":"alone solo by myself partner","Why can't I see any missions in the app?":"no missions none nothing available empty list cant find missions","When and where are the pickups in my city?":"times time schedule when pickup","The weather has turned bad. What should I do?":"rain raining snow wind cold storm","I'm leaving Oppizi. What do I need to return?":"quit stop working leave return jacket","Can I take a break during a mission?":"toilet bathroom pause rest","When and where do I get my uniform?":"jacket clothes vest","Is there a bonus for doing more missions?":"8 eight missions extra 400 promotion weekly bonus","None of the pickup times work for me. What should I do?":"cant make any pickup miss pickup cant attend times not work","Where is the pickup, and how do I find it?":"address storage unit directions find map","How do I announce the offer?":"say what to say pitch line danish words sentence","I don't have a Danish bank account. Can I still get paid?":"bank account danish account foreign account non-danish eu iban revolut lunar payout pay out","How long is a mission supposed to last?":"how long mission last lasts duration length hours 3 hours time long finish end","Does my friend get 1,400 kr too?":"friend also get 1400 kr both referral reward invited person invitee he she they","Weekend manual check-in: I can't check in and no one is answering. What now?":"weekend saturday sunday holiday manual check in checkin check-in nobody answering no answer cant reach anyone offline","My spot is empty. Can I move?":"empty quiet dead nobody no one no people busy move moving change location spot area leave red circle pin far distance notification everything ok alert walk away",
 "When will I get paid?":"payday pay day salary money paid payment payout pay out second friday two fridays when friday wednesday calculator date dates after each mission every mission straight away immediately how long until",
 "How do I check in, step by step?":"start begin selfie photo",
 "When are new missions released?":"tuesday friday new missions posted release released when week schedule deadline book by",
 "I can't make a mission I've booked. What should I do?":"cancel move change reschedule swap cant go",
 "I'm unwell and can't work. What should I do?":"sick ill",
 "How do I scan my packs into the app?":"qr code pickup tab pack",
 "How do referral bonuses work?":"invite friend refer 1400 kr referral",
 "I need proof of my work for SU. Can Oppizi help?":"su paperwork contract student documents",
 "Does Oppizi register me or report my income to SKAT?":"skat tax taxes register registered registration report reporting income b-income b-indkomst forskudsopgorelse arsopgorelse skattestyrelsen danish authorities forskudsopgørelse årsopgørelse eindkomst"}
KW.update({"When will I get paid?":KW.get("When will I get paid?","")+" invoice invoices wednesday paid status receive arrive transfer sent",
  "How much do I get paid?":"rate per mission earn earnings 450 money full pay paid in full finish early under 3 hours",
  "How do bonuses work?":"bonus bonuses first-time eater eaters 7.5 code window redemption two weeks expire expiry scans signups sign-ups where see numbers results",
  "What do I need to set up to get paid?":KW.get("I don't have a Danish bank account. Can I still get paid?","")+" bank details profile setup set up",
  "How does tax work? Does Oppizi report my income to SKAT?":KW.get("Does Oppizi register me or report my income to SKAT?","")+" cpr gross before tax how am i paid"})
# ---------- topic pages (v89): the topic's steps, the one thing people get wrong most (if any), then every answer, open ----------
# KW (search words) were written against the old questions: each one now adds to the answer that holds its words
_KW={}
for _t,_w in KW.items():
    _n=qtitle(_t); _KW[_n]=(_KW.get(_n,'')+' '+_w).strip()
KW=_KW
KW["When can I check in, and what if I'm running late?"]=KW.get("When can I check in, and what if I'm running late?","")+" late running late delay early window 20 minutes 30 minutes cancelled"
KW["I can't check in. What should I do?"]=KW.get("I can't check in. What should I do?","")+" manual checkin checklist weekend saturday sunday evening out of hours photo selfie start time finish time flyers left no flyer codes available not working help"
KW["How do I check in?"]=KW.get("How do I check in?","")+" steps how to check in photo pack code select code selfie jacket 100 meters pin"
KW["What do I need to set up to get paid? Does it have to be a Danish bank?"]=KW.get("What do I need to set up to get paid? Does it have to be a Danish bank?","")+" eu bank account danish bank iban profile"
KW["How does the 8-mission bonus work?"]=KW.get("How does the 8-mission bonus work?","")+" 400 dkk eight missions 8 missions weekly bonus friday after"
def guide_html(s):
    g=GUIDES.get(s['id'])
    if not g: return ''
    head,steps=g; li=''
    for k,(t,d,tips) in enumerate(steps):
        tp=''.join(f"<p class='hw-tip'>{ic('sparkle')}<span>{resolve(x)}</span></p>" for x in tips)
        li+=f"<li class='hw-s' style='--i:{k}'><span class='hw-n'>{k+1}</span><b class='hw-t'>{esc(t)}</b><p class='hw-d'>{resolve(d)}</p>{tp}</li>"
    return f"<section class='hw' id='{s['id']}-steps' aria-label='{esc(head)}'><p class='hw-k'><span class='hw-ki'>{ic('compass')}</span>{esc(head)}</p><ol class='hw-l' style='--n:{len(steps)}'>{li}</ol></section>"
def qcard(s,i,q):
    camp=len(q)>2 and q[2]=='campaign'; qid=aid(s,i+1); kw=KW.get(q[0],'')
    return (f"<details class='q{' wq' if camp else ''}{' qf' if qid in FEATURE else ''}' id='{qid}' open"+(f" data-kw='{esc(kw)}'" if kw else '')+f"><summary><span class='qn'>{s['n']}.{i+1}</span><h3 class='qt'>{esc(q[0])}</h3></summary>"
            f"<div class='a'>{resolve(q[1])}<div class='a-foot'><span class='aid'>Answer {s['n']}.{i+1}</span><span class='acts'><button type='button' class='btn btn-sm btn-ghost copy-ans' data-id='{qid}'>{ic('copy')}<span>Copy answer</span></button><button type='button' class='btn btn-sm btn-ghost copy-link' data-id='{qid}'>{ic('link')}<span>Copy link</span></button></span></div></div></details>")
pages=''
for idx,s in enumerate(SECTIONS):
    feat=''.join(qcard(s,i,q) for i,q in enumerate(s['qs']) if aid(s,i+1) in FEATURE)
    qs=''.join(qcard(s,i,q) for i,q in enumerate(s['qs']) if aid(s,i+1) not in FEATURE)
    otp='' if len(s['qs'])<3 else ("<nav class='otp' aria-label='On this page'><p class='otp-k'>On this page</p><div class='otp-l'>"
         +''.join(f"<a href='#{aid(s,i+1)}'{' class=otp-f' if aid(s,i+1) in FEATURE else ''}><span class='otp-n'>{s['n']}.{i+1}</span><span>{esc(q[0])}</span></a>" for i,q in enumerate(s['qs']))+"</div></nav>")
    prev=SECTIONS[idx-1] if idx>0 else None; nxt=SECTIONS[idx+1] if idx+1<len(SECTIONS) else None
    pager="<nav class='pager' aria-label='More topics'>"
    pager+=(f"<a class='prev {prev['cls']}' href='#{prev['id']}'><small>{ic('left')}Previous topic</small><span><b class='pn'>{prev['n']}</b>{esc(NAV[prev['id']])}</span></a>" if prev else f"<a class='prev' href='#home'><small>{ic('left')}Back to</small><span>Home</span></a>")
    pager+=(f"<a class='next {nxt['cls']}' href='#{nxt['id']}'><small>Next topic{ic('right')}</small><span><b class='pn'>{nxt['n']}</b>{esc(NAV[nxt['id']])}</span></a>" if nxt else f"<a class='next' href='#contact'><small>Next{ic('right')}</small><span>Still stuck? Contact us</span></a>")
    pager+="</nav>"
    bdg=(f"<p class='th-badge'>{ic('star')}{esc(s['badge'])}</p>" if s.get('badge') else '')
    nt=(f"<p class='th-note'>{ic('pay')}<span>{s['note']}</span></p>" if s.get('note') else '')
    top=PAYNOW() if s['id']=='pay' else ''
    pages+=f"""<section class='view sec topic {s['cls']}' id='{s['id']}' data-view='{s['id']}' data-name='{esc(NAV[s['id']])}' hidden>
<header class='page-h th'><span class='th-num' aria-hidden='true'>{s['n']}</span><div class='page-t'>{bdg}<h1>{esc(NAV[s['id']])}</h1><p class='key'>{s['key']}</p><p class='sub'>{s['sub']}</p>{nt}</div></header>
{top}{f"<div class='qlist qfeat'>{feat}</div>" if feat else ''}{guide_html(s)}{resolve(s['intro']) if '{' in s['intro'] else s['intro']}{otp}
<div class='qlist'>{qs}</div>{pager}</section>"""

IC['book']='<path d="M3 19a9 9 0 0 1 9 0 9 9 0 0 1 9 0M3 6a9 9 0 0 1 9 0 9 9 0 0 1 9 0M3 6v13M12 6v13M21 6v13"/>'
IC['bell']='<path d="M10 5a2 2 0 1 1 4 0 7 7 0 0 1 4 6v3a4 4 0 0 0 2 3H4a4 4 0 0 0 2-3v-3a7 7 0 0 1 4-6"/><path d="M9 17v1a3 3 0 0 0 6 0v-1"/>'
def need_card(k,idp='msg-'):
    m=MSGS[k]; first=''
    f=m.get('first')
    if f and f.startswith('#fix'):
        fx=[x for x in FIXERS if x[0]==f[1:]][0]
        first=f"<a class='need-first' href='{f}'>{ic('tool')}<span>Try this first: <b>{esc(fx[1])}</b> guided fix</span>{ic('right')}</a>"
    elif f:
        href,num,_=qhref(f)
        first=f"<a class='need-first' href='{href}'>{ic('book')}<span>Read this first: <b>{esc(qtitle(f))}</b> <span class='mono'>{num}</span></span>{ic('right')}</a>"
    body=msgbox(k,to=False,open_=True) if m.get('msg') else f"<p class='need-call'>{ic('phone')}<span>{esc(m['call'])}</span></p>"
    meta=f"<p class='need-meta'><span><small>Who</small>{esc(m['who'])}</span>"+(f"<span><small>When</small>{esc(m['when'])}</span>" if m['when'] else '')+"</p>"
    return f"<details class='need' id='{idp}{k}'><summary><span class='need-t'>{esc(m['t'])}</span><span class='who-chip'>{esc(m['who'])}</span>{ic('down','i chev')}</summary><div class='need-b'>{meta}{first}{body}</div></details>"
answered=''.join(row(l,t) for l,t in ANSWERED)
ngroups=''.join(f"<div class='ngroup'><p class='ngroup-l'>{ic(icn)}{lab}</p><div class='needs'>{''.join(need_card(k) for k in ks)}</div></div>" for lab,icn,ks in NEED_GROUPS)
heads=''.join(need_card(k) for k in ['moving'])
def sth(n,title,sub): return f"<div class='st-h'><span class='st-n'>{n}</span><div><h2>{title}</h2><p>{sub}</p></div></div>"
# ---------- v2: who to message for what (built from the "Best sent to" of every ready-to-send message) ----------
WHO_MAP={'_any':{'app':'1'},'pickup':{'tl':'1'},'cantmake':{'app':'1'},'sick':{'app':'1'},
 'login':{'tl':'1'},'scan':{'app':'1','tl':'any'},'_late':{'app':'1'},'checkin':{'app':'1','tl':'any'},'moving':{'g':'1'},
 'weather':{'g':'1'},'police':{'tl':'1'},'checkout':{'app':'1'},'invoice':{'app':'1'},'su':{'app':'1'},
 'leaving':{'tl':'1'},'suggest':{'app':'1'},'_jacket':{'tl':'1'},'_manual':{'app':'1'},'_feedback':{'app':'1'},'_city':{'g':'1'}}
def who_cells(k): return WHO_MAP[k]
WHO=[('Before your mission',[('Any question: search the guide first, then','_any','#contact-search'),('None of the pickup times work','pickup',None),('Jackets','_jacket',qhref("When and where do I get my uniform?")[0]),('Moving a mission','cantmake',None),("Unwell and can't do a mission",'sick',None),("Can't log in to the app",'login',None),("Packs won't scan",'scan',None)]),
 ('On your mission',[('Running late today','_late','#urgent-late'),("Can't check in",'checkin',None),('Weekend: can\'t check in, no one answering','_manual',qhref("Weekend manual check-in: I can't check in and no one is answering. What now?")[0]),('No one at your spot: moving','moving',None),('The weather has turned bad','weather',None),('Police or security came over','police',None)]),
 ('After, or any time',[('Forgot to check out, or phone died','checkout',None),("Payment or invoice question",'invoice',None),('Feedback about a mission','_feedback','#contact'),('SU paperwork','su',qhref("I need proof of my work for SU. Can Oppizi help?")[0]),('Leaving Oppizi','leaving',None),('A great spot to suggest','suggest',None),('Something for the whole city team','_city','#city')])]
def _wc(v): return {'1':"<span class='wc wc-1' title='Best place'>1</span>",'any':"<span class='wc wc-any' title='Also fine'><i></i><span class='sr'>Also fine</span></span>"}.get(v,'')
COMMS_RULE=(f"<div class='crule crule3'><p class='cr-first'>{ic('search')}<span><b>First, search the guide.</b> Most answers are already here.</span></p>"   # OPJ 20 Nov: one ladder
 f"<ol class='lad'><li class='lad-g'><span class='lad-n'>1</span><span class='lad-i'>{ic('whatsapp')}</span><div><b>Your city\u2019s group chat</b><small>Pickups, check-in problems, questions during a mission, and heads-ups like a quiet spot or bad weather.</small>{{G}}</div></li>"
 f"<li class='lad-t'><span class='lad-n'>2</span><span class='lad-i'>{ic('flag')}</span><div><b>Your team leader</b><small>Anything the group chat can\u2019t answer, or that\u2019s just about you: changing a mission, running late, jackets.</small>{{T}}</div></li>"
 f"<li class='lad-a'><span class='lad-n'>3</span><span class='lad-i'>{ic('contact')}</span><div><b>Failing that, the Oppizi app chat</b><small>If your team leader can\u2019t help or doesn\u2019t answer. Manual check-ins (weekends and out of hours) and pay questions always go here.</small>{{A}}</div></li></ol></div>")
COMMS_CONTACT=(COMMS_RULE.replace("{G}",f"<a class='btn btn-sm' href='#' data-group-open>{ic('whatsapp')}<span>Open <span class='city-name'>your city's</span> group chat</span></a>")
  .replace("{T}","<p class='cr-tl' data-tl-line>Their number is in your city's group chat.</p>").replace("{A}",opj_hours('oh-tier')))
COMMS_RULE=COMMS_RULE.replace("{G}","").replace("{T}","").replace("{A}","")
def who_table():
    body=''
    for g,rows in WHO:
        body+=f"<tr class='who-g'><th colspan='4' scope='colgroup'>{esc(g)}</th></tr>"
        for lab,k,href in rows:
            c=who_cells(k); href=href or f'#msg-{k}'
            body+=f"<tr><th scope='row'><a href='{href}'>{esc(lab)}</a></th><td>{_wc(c.get('app'))}</td><td>{_wc(c.get('tl'))}</td><td>{_wc(c.get('g'))}</td></tr>"
    return (f"<div class='who-wrap'><table class='wtm'><caption class='sr'>Who to message for what</caption><thead><tr><th scope='col'><span class='sr'>What's going on</span></th>"
            f"<th scope='col'><span class='who-ic'>{ic('contact')}</span>App chat</th><th scope='col'><span class='who-ic'>{ic('flag')}</span>Team leader</th><th scope='col'><span class='who-ic'>{ic('users')}</span>Group chat</th></tr></thead><tbody>{body}</tbody></table>"
            f"<p class='who-key'>{_wc('1')} Best place {_wc('any')} Also fine <span class='who-urg'>Urgent means one thing: you\u2019re late for a mission starting now and can\u2019t check in. App chat first.</span></p></div>")
CONTACT=f"""<section class='view sec kink' id='contact' data-view='contact' data-name='Still stuck?' hidden>
<header class='page-h'><span class='page-bg' aria-hidden='true'>{ic('help')}</span><span class='page-ico'>{ic('help')}</span><div class='page-t'><p class='eyebrow'>Help</p><h1>Still stuck?</h1><p class='key'>Check here first. It's quicker than waiting for a reply.</p><p class='sub'>Most questions are already answered in this guide. For everything else: your city's group chat, then your team leader, and failing that, the Oppizi app chat. One complete message gets you help in one reply.</p></div></header>
<a class='urg-banner' href='#urgent'><span class='pulse' aria-hidden='true'></span><span class='ub-t'><b>Mission today and something's wrong?</b><span>At your mission, running late, or the pack fixes didn't work. Skip the checks.</span></span><span class='btn btn-urgent btn-sm'>{ic('swap')}Mission help and change requests</span></a>
<section class='st' id='contact-search'>{sth(1,'Search the guide first','Type one word, like “pickup”, “invoice” or “check in”. These come up most:')}<button type='button' class='st-search' data-focus-search>{ic('search')}<span>Search questions…</span><kbd>/</kbd></button><div class='card rows'>{answered}</div></section>
<section class='st'>{sth(2,'Still need a person? Send one complete message',"Tap what’s going on. Copy the message, fill in the [brackets] and send it, so we can help in one reply.")}{ngroups}</section>
<section class='st' id='who-to-message'>{sth(3,'Who to message',"Search the guide first. Then: your city's group chat, your team leader, and failing that, the Oppizi app chat.")}{COMMS_CONTACT}</section>
<section class='st'>{sth(ic('bell'),'Just letting us know?','No question needed. A quick heads-up is enough.')}<div class='needs'>{heads}</div></section>
<nav class='pager' aria-label='More topics'><a class='prev' href='#home'><small>{ic('left')}Back to</small><span>Home</span></a><a class='next' href='#urgent'><small>Mission today?{ic('right')}</small><span>Mission help and change requests</span></a></nav></section>"""

URG=[('at','check-in',True,"I'm at my mission and can't start it","Group chat or the Oppizi app chat",
  "<p class='lead'>Monday to Friday, 9:00 AM to 5:30 PM: post in your group chat or the Oppizi app chat now, and we'll help.</p><p>Not tried the quick fixes yet? Start with <a href='#fix-checkin'>I can't check in</a> or <a href='#fix-scan'>My packs won't scan</a>.</p><p><strong>Weekend or out of hours?</strong> Do your mission anyway, with a manual check-in (the next option).</p>",
  "Urgent: I'm at my mission at [location] and can't start it. [What's wrong]. I've already tried the quick fixes."),
 ('late','clock',True,"I'm running late or going to miss it","Your team leader, then the Oppizi app chat",
  "<p class='lead'>Tell your team leader straight away, and ask to move your start time. If they can't help, the Oppizi app chat.</p><p>You can check in up to 30 minutes after your start time. Any later and the mission is cancelled. The sooner you ask, the easier it is to help.</p>",
  "Urgent: I'm running late for my mission today at [location], due to start at [start time]. Could you move it back [1 hour] to [new start time]? Thanks!"),
 ('packs','pickups',True,"My packs still won't scan after the fixes","Oppizi app chat",
  "<p class='lead'>Send a photo of each pack in the Oppizi app chat, and we'll assign them to you manually.</p><p>Not tried everything yet? Work through <a href='#fix-scan'>My packs won't scan</a> first, including scanning with your team leader.</p>",
  "Urgent: my packs still won't scan and my mission is at [time] at [location]. I've tried the Pickup tab, restarting the app and scanning with my team leader. Here's a photo of each pack."),
 ('weekend','check-in',True,"I can't check in, and it's the weekend or out of hours","Oppizi app chat",
  "<p class='lead'>Do your mission anyway, and work through this checklist in the Oppizi app chat.</p>{manual}",None),
 ('later','booking',False,"I need to change a mission that's coming up","Your team leader, then the Oppizi app chat",
  "<p class='lead'>Send a change request to your team leader as early as possible, with the new day and time you'd like instead.</p>{changepolicy}",
  "Hi! Change request: I can't make my mission on [day] at [time] at [location]. Could we move it to [new day] at [new time]? Thanks!")]
uopts=''.join(f"<details class='uopt{'' if u else ' calm'}' name='urg' id='urgent-{k}'><summary><span class='uo-ico'>{ic(icn)}</span><span class='uo-t'>{esc(t)}</span><span class='uo-tag'>{'Urgent' if u else ('Out of hours' if k=='weekend' else 'Not urgent')}</span>{ic('down','i chev')}</summary><div class='uo-b a'>{resolve(body)}{msgbox(None,urgent=u,text=msg,who=who,open_=True) if msg else ''}</div></details>" for k,icn,u,t,who,body,msg in URG)
URGENT=f"""<section class='view sec kurg' id='urgent' data-view='urgent' data-name='Mission help' hidden>
<header class='page-h'><span class='page-bg' aria-hidden='true'>{ic('swap')}</span><span class='page-ico'>{ic('swap')}</span><div class='page-t'><p class='eyebrow'>Something wrong?</p><h1>Mission help and change requests</h1><p class='key'>Something's wrong with a mission today, or you need to change one? Pick what's happening.</p><p class='sub'>Each one tells you what to do, with a message ready to send.</p></div></header>
<div class='uopts'>{uopts}</div>
<div class='ladder ladder-app'><p class='ld-k'>Where to message</p><ol class='ld-l'>
<li><span class='ld-n'>{ic('users')}</span><div><b>1. Your city's group chat</b><small>Pickups, check-in problems, questions during a mission, and heads-ups like a quiet spot or bad weather.</small><a class='ld-a' href='#' data-group-open>{ic('whatsapp')}<span>Open the group chat</span></a></div></li>
<li><span class='ld-n'>{ic('flag')}</span><div><b>2. Your team leader</b><small>Anything just about you: changing a mission, running late, jackets.</small><small class='ld-tl' data-tl-line></small></div></li>
<li><span class='ld-n'>{ic('contact')}</span><div><b>3. Failing that, the Oppizi app chat</b><small>If your team leader can\u2019t help or doesn\u2019t answer. Manual check-ins (weekends and out of hours) and pay questions always go here.</small></div></li></ol></div>
{opj_hours('oh-urg')}
<nav class='pager' aria-label='More'><a class='prev' href='#home'><small>{ic('left')}Back to</small><span>Home</span></a><a class='next' href='#contact'><small>Not urgent?{ic('right')}</small><span>Still stuck? Contact us</span></a></nav></section>"""


# ---------- welcome: a new BA's first week, step by step (opens by itself on a device's first visit) ----------
FUNNEL=("<div class='funnel' aria-label='From flyer to first order'>"
        "<div><b>Flyer</b><span>in every hand</span></div><i aria-hidden='true'></i>"
        "<div><b>Scan</b><span>the QR code</span></div><i aria-hidden='true'></i>"
        "<div><b>Sign-up</b><span>on Uber Eats</span></div><i aria-hidden='true'></i>"
        "<div><b>First order</b><span>+7.5 DKK for you</span></div></div>")
WSTEPS=[
 ("Pick your city","<p class='lead'>Which city are you doing missions in?</p><p>We'll show you its pickup times, address and group chat everywhere in this guide.</p>"+city_picker()),
 ("Join your city's group chat","<p class='lead'>This is where your team leader pins the week's pickup times every Monday, and posts a pickup notice on the day or the day before.</p><p>It's also where you post a quick heads-up, like “It's quiet here, moving to ___”.</p><p><a class='btn btn-primary' href='#' data-group-open>"+ic('whatsapp')+"<span>Open <span class='city-name'>your city's</span> group chat</span></a></p>"),
 ("Book all your missions, as far ahead as you can","<p class='lead'>Go on the Oppizi app and book all your missions, as far ahead as missions are available.</p><p class='callout'><strong>Book first, then attend a pickup.</strong> Your packs are matched to the missions you've booked.</p><ul><li><strong>New missions every Tuesday.</strong> Missions for the coming week are posted every Tuesday, and the Oppizi team posts a reminder in your city's group chat.</li><li><strong>Book, book ahead, and keep us in the loop.</strong> Ideally, book next week's missions by Friday, so you have time to collect all your packs before the week starts. You can still add missions later, even the day before, if you can get your packs first.</li><li>Up to 3 missions a day, 21 a week. The more you book, the more you earn.</li></ul>"),
 ("Attend a pack pickup","<p class='lead'>Then attend a pack pickup and collect a pack for every mission you've booked.</p><p>Your city's pickup schedule is below as a rough guide, but always check the pinned message in your city's group chat. Your team leader also posts a pickup notice on the day or the day before. Give it a thumbs up if you're coming.</p><p class='callout'><strong>Plan ahead and attend one of your city's pickups!</strong></p><p><strong>Just joined the group chat?</strong> You'll see the message history, and the week's pickup times are pinned at the top. If you don't see them, message your team leader directly. Their WhatsApp is on your city's card below.</p>"+CITYCARD()+"<p>Ideally, collect them all in one go. Lots of packs? Bring a small trolley or wheelie bag. If you can't carry them all, coming to two pickups is fine.</p><p>First pickup? You also collect your jacket. Genuinely can't make any of the times? <a href='"+qhref("None of the pickup times work for me. What should I do?")[0]+"'>Tell us as early as you can</a>.</p>"),
 ("Scan every pack in the Pickup tab","<p class='lead'>As soon as you get them, once per pack.</p><p>Open the Oppizi app, tap <strong>Pickup</strong> in the menu on the left and scan the QR code on each pack. No scan, no check-in.</p>"),
 ("Go out and make it count","<p class='lead'>Find the people, say the offer and put a flyer in every hand.</p>"+FUNNEL+"<p>Your scans and sign-ups show in the app during your mission, and your first-time eaters after it. We see them too, so great work always shows.</p>"),
]
_wn=len(WSTEPS); _wst=''
for k,(h,b) in enumerate(WSTEPS):
    nxt=WSTEPS[k+1][0] if k+1<_wn else ''
    btns=((f"<button type='button' class='btn' data-fix='prev'>{ic('left')}Back</button>" if k else '')+
          (f"<button type='button' class='btn btn-primary' data-fix='next'>Next: {esc(nxt)}{ic('right')}</button>" if nxt else f"<button type='button' class='btn btn-primary' data-fix='done'>{ic('check')}I'm ready</button>"))
    _wst+=(f"<li class='fx-step' data-step='{k}'{' hidden' if k else ''}><div class='fx-h'><span class='fx-n'>Step {k+1} of {_wn}</span><h2>{esc(h)}</h2></div><div class='fx-b a'>{b}</div><div class='fx-btns'>{btns}</div></li>")
WELCOME=f"""<section class='view sec k4' id='welcome' data-view='welcome' data-name='Welcome' hidden>
<header class='page-h wl-h'><span class='page-ico'>{ic('flag')}</span><div class='page-t'><h1>Welcome to Oppizi</h1><p class='key'>Your profile is approved. Here's how your first week works.</p><p class='sub'>Six quick steps. You can come back to this any time from the menu.</p></div></header>
<div class='fixer welcome' data-n='{_wn}'><div class='fx-prog' aria-hidden='true'>{''.join(f"<span class='fx-dot{' on' if k==0 else ''}'></span>" for k in range(_wn))}</div><ol class='fx-steps'>{_wst}</ol>
<div class='fx-done' hidden><span class='fx-ok'>{ic('check')}</span><h2>You're all set. Go and book!</h2><p>Everything else is in this guide when you need it.</p>
<div class='earn earn-sm'><a class="earn-c k9" href="{qhref('How do referral bonuses work?')[0]}"><span class="earn-n">1,400 kr</span><b>For every friend you refer</b></a><a class="earn-c k8" href="{qhref('Is there a bonus for doing more missions?')[0]}"><span class="earn-n">+400 DKK</span><b>For 8 missions in one week</b></a></div>
<div class='fx-btns'><a class='btn btn-primary' href='#home' data-welcomed>Go to the guide</a><button type='button' class='btn' data-fix='restart'>Start again</button></div></div></div>
<p class='wl-skip'><a href='#home' data-welcomed>Skip for now</a></p></section>"""

# ---------- v2: pickup times and notices ----------
# Team leaders can keep pickups up to date without a rebuild: publish the pickup sheet as CSV (File > Share > Publish to web > CSV) and paste the link here.
# One pickup sheet per city, in the Drive folder "BA Field Guide pickup sheets". Each team leader edits only their own.
# Columns: Type | Day or date | Start | End | Note. Read live once each is published to the web (File > Share > Publish to web > CSV);
# the second address works if a sheet is shared as "Anyone with the link" instead.
SHEET_CSV_URL={c:[f"https://docs.google.com/spreadsheets/d/{i}/pub?output=csv",f"https://docs.google.com/spreadsheets/d/{i}/gviz/tq?tqx=out:csv&headers=1&sheet=Pickups"] for c,i in SHEET_IDS.items()}
# Until then: cities with set weekly times use their 'pickups' above. Copenhagen's change each week, so they're dated (this week's voted poll slots).
# Every city has a set weekly schedule underneath; the sheet's extra, instead and cancelled rows sit on top of it.
for _c in CITIES: _c['weekly']=True
PICKUPS_DATED=[]
NOTICES=[]   # ('copenhagen' or 'all', 'YYYY-MM-DD' last day to show, 'text')
ALIAS={'campaign':'offer','handing-out':'offer','rules':'location','check-in-length':'offer-length'}
for _oid,_t in OLD_IDS.items():
    _h=qhref(_t)[0][1:]
    if _h!=_oid: ALIAS[_oid]=_h
ALIAS.update({'pay-2':'pay-1','pay-4':'pay-3','pay-6':'pay-5','pay-8':'pay-13','pay-10':'pay-9','pay-11':'pay-9'})   # the pay answers folded together on 4 Nov
_V88=json.load(open('v88_ids.json'))   # every answer id the live guide had before v89 (19 Nov)
for _i,_t in _V88['ids'].items():
    _h=qhref(_t)[0][1:]
    if _h!=_i: ALIAS[_i]=_h
ALIAS['six-missions']='weekly-bonus'; ALIAS['no-missions']='when-to-book'
ALIAS['manual-check-in']='cant-check-in'; ALIAS['check-in-steps']='how-to-check-in'   # 26 Nov: the normal check-in comes first, manual check-in sits inside "I can't check in"   # 1.2 removed (OPJ 19 Nov)   # v89's first upload called it six-missions (bonus is 8 missions from 19 Nov)
for _k in list(ALIAS):
    _v=ALIAS[_k]
    for _ in range(6):
        if _v in ALIAS and _v!=ALIAS[_v]: _v=ALIAS[_v]
    ALIAS[_k]=_v
_live={aid(x,k+1) for x in SECTIONS for k in range(len(x['qs']))}|{x['id'] for x in SECTIONS}|{'home','urgent','contact','week','now','city','welcome','team-leaders','fix-checkin','fix-scan','fix-login','top-questions','no-one-here'}
_dead=[k for k,v in ALIAS.items() if v not in _live]
assert not _dead, _dead
PICKUPJSON=json.dumps(dict(sheet=SHEET_CSV_URL,dated=PICKUPS_DATED,notices=NOTICES,old=OLD_ORDER,alias=ALIAS)).replace('</','<\\/')

WEEK=re.sub(r"\{NEED:(\w+)\}",lambda m:need_card(m[1],idp='wk-'),WEEK)
NOW=re.sub(r"\{NEED:(\w+)\}",lambda m:need_card(m[1],idp='now-'),NOW)

NEWS=[("Every topic starts with its steps","Four short steps at the top of each topic, with the tips inside the step they belong to, like “Collecting several packs? Bring a rolling suitcase or trolley.”","#pickups","See it on Pickups"),
 ("30 answers instead of 63, all open","Each topic now has a few fuller answers instead of lots of small ones. Nothing folds away, there's an “On this page” list, and every answer still has Copy answer and Copy link. Old links open the answer that now holds their words.","#booking","See Booking"),
 ("Checking in, as 4 pictures","Checking in and out now opens with the normal check-in, drawn from the training slide: the whole unopened pack, a clear photo of the code, the matching code, a selfie in the jacket. Nothing says to open the pack.","#how-to-check-in","See it"),
 ("Can't check in? It depends on when","The quick fix first. Then Monday to Friday, 9:00 AM to 5:30 PM: the group chat or the Oppizi app chat. Weekends and out of hours: the manual check-in checklist, unchanged. A Right now tag shows which one applies.","#cant-check-in","See it"),
 ("Pay: dates first, then the calculator and the diagram","Your next three pay days with real dates, what comes on each payday (missions, first-time eaters, the 400 DKK, referrals), and the diagram now uses this week's dates. Any EU bank account is on the pay page.","#pay","See Pay"),
 ("The 8-mission bonus","8 missions in one week (was 6). The 400 DKK is paid with the following week's pay.","#weekly-bonus","See the answer"),
 ("Freelance wording","No break rule, “campaign jacket” instead of “uniform”, “What does every mission need, to count?” instead of “rules”, missions are “reviewed” rather than “flagged”, and “the Oppizi team” instead of a name.","#what-counts","See an example"),
 ("A zero is always reviewed","Your results now opens with a mission check: one that counts next to one with 0 scans, 0 sign-ups and 0 first-time eaters, marked Reviewed. The same message is a strip on Home and on the mission card.","#tracking","See Your results"),
 ("Your mission card","Everything for a mission on one screen, to screenshot before heading out: what to say, check-in times, the hand-out steps, quiet spots, check-out, manual check-in, zeros and who to ask.","#mission-card","Open the card"),
 ("Flyer to first order","A small animated strip on Your results and on bonuses that shows how a flyer becomes 7.5 DKK.","#your-results","See it"),
 ("Asked most, in the order BAs ask","Pay first, then quiet spots, how to check in, can't check in, scanning, running late, check-out and bonuses. One list, no oversized card.","#top-questions","See it on Home"),
 ("Pickups, week by week","My city and the pickup card show one week at a time, one line per day, with arrows to the next week. Team leaders' own notes in the sheet aren't shown to BAs.","#city","Open My city"),
 ("Who to message, as three steps","1. Your city's group chat (pickups, questions during a mission). 2. Your team leader. 3. Failing that, the Oppizi app chat, where manual check-ins and pay questions always go. The table is gone.","#who-to-message","See it"),
 ("Start here, as six taps","Each first-week step on Home now opens the right place: your city, the group chat, booking, pickups, scanning and checking in.","#start","See it on Home"),
 ("Topics in mission order","Booking, pickups, check in, how to do a mission, then moving spots and help on the spot. “I'm late or can't make it” in the menu is no longer red.","#topics","See the topics")]
WHATSNEW=f"""<section class='view sec k9' id='whats-new' data-view='whats-new' data-name="What's new" hidden>
<header class='page-h'><span class='page-bg' aria-hidden='true'>{ic('sparkle')}</span><span class='page-ico'>{ic('sparkle')}</span><div class='page-t'><p class='eyebrow'>Preview only</p><h1>What's new in this version</h1><p class='key'>{len(NEWS)} changes to make the guide everyone's first stop.</p><p class='sub'>The live guide hasn't changed. Click through each one, then decide what goes live.</p></div></header>
<ol class='news'>{''.join(f"<li><span class='news-n'>{k+1}</span><div><b>{esc(t)}</b><span>{esc(d)}</span>"+(f"<a href='{h}'"+(" data-demo-search='parking'" if h=='#demo-search' else '')+f">{esc(l)}{ic('right')}</a>" if h else f"<em>{esc(l)}</em>")+"</div></li>" for k,(t,d,h,l) in enumerate(NEWS))}</ol>
<p class='news-f'>Nothing is said that wasn't in the guide before, apart from what you confirmed on 19 November.</p>
</section>"""
PV=(f"<div class='pv' role='note'><span class='pv-tag'>Preview</span><span class='pv-t'>Not live yet. Open the new pages:</span><a href='#team-leaders'>Team leader page{ic('right')}</a><a href='#city'>My city{ic('right')}</a></div>" if PREVIEW else '')
CITYSWITCH=(f"<div class='cityswitch' id='cityswitch'><a class='city-go' href='#city' data-view='city' title='Your city&#39;s pickup times, address and info'>{ic('location')}<span class='cg-t'><small><span class='cg-l'>Pickups, address &amp; info</span><span class='cg-s'>Pickups &amp; info</span></small><b data-city-label>Pick your city</b></span>{ic('right','i cg-go')}</a><button type='button' class='city-pill' id='city-pill' aria-haspopup='true' aria-expanded='false' aria-controls='city-menu' aria-label='Change city'>{ic('down','i cp-chev')}</button>"
            f"<div class='city-menu' id='city-menu' hidden><p class='cm-k'>Your city</p><div class='cm-l'>"+''.join(f"<button type='button' class='cp-b cm-b' data-city='{c['id']}' aria-pressed='false'>{c['name']}</button>" for c in CITIES)+f"</div><a class='cm-go' href='#city'>Open My city{ic('right')}</a></div></div>")

# (20 Nov) The training gate and its quiz were removed at OPJ's request.
TRAIN_ON=False
TABBAR=(f"<nav class='tabbar' aria-label='Shortcuts'>"
        f"<a class='tb' href='#home' data-tab='home'>{ic('home')}<span>Home</span></a>"
        f"<button type='button' class='tb' data-tab-search>{ic('search')}<span>Search</span></button>"
        f"<a class='tb tb-urg' href='#urgent' data-tab='urgent'><span class='tb-u'>{ic('swap')}</span><span>Urgent</span></a>"
        f"<a class='tb tb-city' href='#city' data-tab='city'><span class='tb-cp'>{ic('location')}<span data-city-short>My city</span></span></a>"
        f"<a class='tb' href='#contact' data-tab='contact'>{ic('contact')}<span>Contact</span></a></nav>")

# ---------- search intents (OPJ 4 Nov: "the search should recognise what the questions are asking") ----------
# Tested against the whole question after the search's own clean-up (lower case, "can't" -> cant, "don't" -> not, "pick up" -> pickup, "check in" -> checkin)
_PAYW=r"(paid|pay|payment\w*|money|salary|salaries|wage\w*|payday|payout|transfer\w*)"
INTENTS=[
 (r"\b(when|what day|which day|how long|how soon|arriv\w*|receiv\w*|come through|go out|sent|transfer\w*|havent been|not been|not paid|still not|hasnt|yet)\b.*\b"+_PAYW+r"\b|\b"+_PAYW+r"\b.*\b(when|arriv\w*|receiv\w*|come|sent|yet|late|date|day)\b|\bpay ?day\b|\bpay date\b|\bpayment date\b","When will I get paid?",11,r"\b(bonus\w*|tax\w*|skat|how much|bank|account|fewer|wrong|missing money|su)\b"),
 (r"\binvoice\w*\b","When will I get paid?",8,r"\b(wrong|fewer|less|lower|missing|short|incorrect|not right|not add|mistake|error|low)\b"),
 (r"\b(invoice\w*|bonus\w*|payment\w*|pay|paid|money)\b.*\b(wrong|fewer|less|lower|missing|short|incorrect|not right|not add|mistake|error|too low|not enough)\b|\b(wrong|fewer|missing|short|incorrect)\b.*\b(invoice\w*|bonus\w*|payment\w*|money)\b|\bbonus\w*\b.*\b(not paid|didnt get|not received|havent got|not there)\b","My invoice shows fewer bonuses than the app. Am I missing money?",12,None),
 (r"\b450\b|\bfull (amount|pay|450|mission amount)\b|\bpaid (the )?full\b","How much do I get paid?",12,r"\b(tax\w*|skat)\b"),
 (r"\bhow much\b|\bwhat (is|s) the pay\b|\bpay rate\b|\brate\b|\b(pay|paid|money|earn\w*)\b.*\bper mission\b|\bper mission\b.*\b(pay|paid|money|earn\w*)\b|\bfinish\w* early\b|\bunder 3 hours\b|\bless than 3 hours\b|\bpaid in full\b|\bfull pay\b","How much do I get paid?",10,r"\b(tax\w*|skat|bonus\w*|packs?|flyers?)\b"),
 (r"\b(see|check|view|find)\b.*\b(scan\w*|signups?|results|numbers|stats|first ?time eaters?)\b","How do bonuses work?",10,r"\b(not|cant|wont|fail\w*|error)\b"),
 (r"\bbonus\w*\b|\bfirst ?time eater\w*\b|\bfirsttime\b|\bcommission\b|\bper order\b|\bcode\b.*\b(last|expir\w*|valid|window)\b|\bhow long\b.*\bcode\b|\bredemption\b|\bmy (scans|signups|results|numbers|stats)\b","How do bonuses work?",10,r"\b(friend\w*|refer\w*|invite\w*|8 missions|eight missions|6 missions|six missions|400|more missions|wrong|fewer|missing|less|not paid|didnt get|not received)\b"),
 (r"\b(8|eight|6|six) missions\b|\b400\b|\bweekly bonus\b|\bbonus\b.*\bmore missions\b|\bmore missions\b.*\bbonus\b","Is there a bonus for doing more missions?",12,None),
 (r"\b(bank\w*|iban|revolut|lunar|wise|bank details|set ?up|profile)\b|\baccount\b","What do I need to set up to get paid?",10,r"\b(login|log ?in|password|signin|uber ?eats account|sign ?up)\b"),
 (r"\b(tax\w*|skat|cpr|b ?income|b ?indkomst|forskud\w*|arsopgorelse|report\w* (my )?income|register\w*|gross)\b","How does tax work? Does Oppizi report my income to SKAT?",12,None),
 (r"\bsu\b|\bstudent grant\b|\bproof of (work|income|employment)\b|\bpaperwork\b","I need proof of my work for SU. Can Oppizi help?",11,None),
 (r"\b(refer\w*|invite\w*|friend\w*|1400|1 400)\b","How do referral bonuses work?",8,r"\bwork (together )?with\b"),
 (r"\bfriend\w*\b.*\b(get|also|too|receive|paid)\b","Does my friend get 1,400 kr too?",10,r"\b(how|more than|several|many)\b"),
 (r"\b(more than one|several|multiple|many) (friends?|people|person)\b|\bno limit\b","Can I refer more than one person?",11,None),
 (r"\b(book|reserve)\b.*\bpickup\b|\bpickup\b.*\b(slot|book)\b","Do I need to book a pickup slot?",10,None),
 (r"\b(cant|not|unable|miss\w*|none)\b.*\b(pickup\w*|collect\w*)\b|\bpickup\w*\b.*\b(not work|cant)\b","None of the pickup times work for me. What should I do?",10,r"\b(scan\w*|qr)\b"),
 (r"\bwhere\b.*\b(collect|get|pickup)\b.*\bpacks?\b|\b(where|address|location|find|how do i get|directions?|map)\b.*\bpickup\w*\b|\bpickup\w*\b.*\b(where|address|located|find)\b|\b(address|warehouse|storage unit)\b","Where is the pickup, and how do I find it?",9,None),
 (r"\b(when|what time|times?|schedule|hours|today|tomorrow|this week|next)\b.*\bpickup\w*\b|\bpickup\w*\b.*\b(when|time|times|schedule|today|tomorrow|this week|open)\b","When and where are the pickups in my city?",9,r"\b(cant|not|unable|miss\w*|none|where|address|book|slot|two|window|long)\b"),
 (r"\b(any|different|other|another) pickup\b|\bpickup\b.*\b(another|other|different) (day|time)\b","Can I go to any pickup?",10,None),
 (r"\b(two|2|both|several) pickups\b|\bover two\b","Can I collect my packs over two pickups?",10,None),
 (r"\bpickup\b.*\b(window|how long|long)\b|\bhow long\b.*\bpickup\b","How long is the pickup window?",10,None),
 (r"\b(late|running late|delay\w*|behind schedule|not make it on time)\b","How early or late can I check in?",8,r"\b(pay\w*|paid|money|invoice\w*)\b"),
 (r"\b(early|before)\b.*\bcheckin\b|\bcheckin\b.*\b(early|before|window|time)\b","How early or late can I check in?",9,None),
 (r"\b(cancel\w*|move|change|reschedule|swap)\b.*\b(mission|shift|booking)\b|\b(cant|unable to)\b.*\b(make|do|come|attend|go to)\b.*\b(mission|shift)\b|\bcant make it\b","I can't make a mission I've booked. What should I do?",10,r"\b(pin|spot|location|area|pickup|place)\b"),
 (r"\b(sick|ill|unwell|fever|covid|flu|doctor|hospital)\b","I'm unwell and can't work. What should I do?",11,None),
 (r"\b(empty|quiet|nobody|noone|no people|dead|deserted|nothing happening|not busy)\b|\bmove\b.*\b(spot|location|place|area)\b|\b(spot|location|place)\b.*\bmove\b|\b(leave|outside)\b.*\bcircle\b|\beverything ok\b|\bred circle\b","My spot is empty. Can I move?",9,r"\b(packs?|ran out|code|scans?|bank|invoice|taking|takes|using|uses|answer\w*|reply|weekend)\b"),
 (r"\bnobody (is )?(taking|takes|using|uses|scanning|scans)\b|\b(noone|no one) (is )?(taking|takes|using|uses|scanning)\b|\bno scans\b|\bzero scans\b|\bnobody wants\b","Nobody is taking flyers or using my code. What should I do?",12,None),
 (r"\b(rain\w*|weather|wind\w*|snow\w*|storm\w*|cold|wet|umbrella|hail)\b","The weather has turned bad. What should I do?",10,None),
 (r"\b(jacket|uniform|vest|clothes|clothing|hoodie|coat|wear)\b","When and where do I get my uniform?",9,r"\b(return|leaving|quit\w*)\b"),
 (r"\bno flyer codes?\b|\bcodes? (not )?available\b|\bno codes?\b","Why does the app say “There are no flyer codes available”?",12,None),
 (r"\b(cant|not|unable|fail\w*|error|problem|broken|stuck)\b.*\bcheckin\b|\bcheckin\b.*\b(not work\w*|problem|error|fail\w*|broken|cant)\b","#fix-checkin",10,r"\b(weekend|saturday|sunday|holiday|no ?one|nobody|answer\w*)\b"),
 (r"\bhow (do|can|to) i checkin\b|\bcheckin steps\b|\bhow (do|to) checkin\b","How do I check in?",10,None),
 (r"\b(weekend|saturday|sunday|holiday|evening|night|out of hours|after hours)\b.*\b(noone|no one|nobody|answer\w*|reply|respond\w*|help|cant|checkin)\b|\bmanual checkin\b|\b(noone|no one|nobody) (is )?answer\w*\b","I can't check in. What should I do?",12,None),
 (r"\b(scan\w*|qr)\b.*\b(not|cant|fail\w*|error|broken|problem)\b|\b(not|cant)\b.*\bscan\w*\b","#fix-scan",10,r"\b(people|nobody|noone|customers?)\b"),
 (r"\bhow (do|to|can) i scan\b|\bscan (my )?packs?\b|\bpickup tab\b","How do I scan my packs into the app?",10,None),
 (r"\b(login|signin|password|locked out|cant access)\b","#fix-login",10,None),
 (r"\b(cant see|not see|not seeing|no|none|empty|any)\b.*\bmissions?\b.*\b(app|available|see|showing|show)\b|\bno missions\b|\bcant see\b.*\bmissions?\b","Why can't I see any missions in the app?",10,r"\b(make|cancel\w*|move|bonus\w*|8|eight|6|six|more missions|how many|book)\b"),
 (r"\b(add|create|open|extra)\b.*\bmission\b|\bno mission\b.*\b(time|place|location|area|want)\b","There's no mission at the time or place I want. Can you add one?",9,None),
 (r"\b(when|what day)\b.*\b(new missions?|missions? (released|posted|out|come out|available|go up))\b|\bnew missions\b|\bmissions? released\b","When are new missions released?",10,None),
 (r"\bhow many missions\b|\bmissions? (a|per) (day|week)\b|\bmax\w* missions\b","How many missions can I book?",10,None),
 (r"\b(book\w*)\b.*\b(today|tomorrow|same day|last minute)\b","Can I book a mission for today or tomorrow?",10,None),
 (r"\bhow far\b|\bin advance\b|\bbook ahead\b|\bbook early\b|\bweeks ahead\b","How far in advance can I book?",9,None),
 (r"\b(own hours|own schedule|choose (my )?hours|flexible|when (can|do) i work)\b","Can I choose my own hours and where I work?",9,None),
 (r"\b(choose|pick)\b.*\b(area|neighbourhood|neighborhood|where i work)\b","Can I choose the exact area I work in?",9,None),
 (r"\b(leftover|left over|remaining|extra|unused) flyers?\b|\bflyers? left\b|\bflyers?\b.*\b(didnt|not) (hand|give)\w* (them )?out\b","What should I do with any leftover flyers?",10,None),
 (r"\b(ran out|run out|out of flyers|finished (my )?pack|pack (is )?empty|no flyers left)\b","My flyers ran out early. Is that OK?",10,None),
 (r"\b(lost|lose|missing|stolen)\b.*\b(pack\w*|flyers?)\b","What happens if I lose a pack?",11,None),
 (r"\b(leaving|quit\w*|resign\w*|stop working|leave oppizi)\b","I'm leaving Oppizi. What do I need to return?",10,None),
 (r"\bhow long\b.*\bmission\b|\b(3|three) hours\b|\bmission (length|duration)\b","How long is a mission supposed to last?",9,r"\b(under|less than|paid|pay|full)\b"),
 (r"\bwhen\b.*\bcheckout\b|\bcheckout\b.*\bwhen\b","When should I check out?",10,None),
 (r"\bhow (do|to|can) i checkout\b","How do I check out?",10,None),
 (r"\b(forgot|forget|didnt|missed)\b.*\bcheckout\b|\bphone (died|dead|off)\b|\bbattery\b","I forgot to check out, or my phone died. What should I do?",11,None),
 (r"\b(police|security|guard|kicked out|asked to leave|told to leave|private property)\b","The police or a security guard came over. What should I do?",11,None),
 (r"\brules?\b|\b(allowed|not allowed)\b|\b(smoke|smoking|music|headphones)\b","What are the rules during a mission?",8,r"\b(circle|leave|break)\b"),
 (r"\b(with|together)\b.*\b(friend|partner|mate|someone|another ba)s?\b|\b(friend|partner|mate)s?\b.*\b(together|same (mission|time|place|location|shift|spot))\b|\bsame (mission|time|place|location|shift|spot)\b.*\b(friend|partner|mate)s?\b","Can I do missions with a friend?",13,r"\b(refer\w*|invite\w*|1400|1 400|bonus\w*)\b"),
 (r"\b(alone|on my own|by myself)\b","Will I be working on my own?",12,None),
 (r"\bwhat (do|should) i say\b|\bpitch\b|\bwhat to say\b|\bdanish\b|\bannounce\b|\bhow (do|to) i say\b","How do I announce the offer?",10,None),
 (r"\b(the offer|what is the offer|discount|promo\w*|200 dkk|200 kr)\b","What exactly is the offer?",8,r"\b(announce|say|danish|explain)\b"),
 (r"\bexplain\b|\bget (people|them) to scan\b|\bhow do (people|they) use\b","How do I explain the offer and get people to scan?",9,None),
 (r"\bproper distribution\b|\bhow (do|to|should) i hand out\b|\bhand ?out (properly|flyers)\b|\btechnique\b|\bdistribut\w*\b","What does proper distribution look like?",9,None),
 (r"\bwhere (do|should|can) i stand\b|\bbest (place|spot) to stand\b|\bkeep moving\b|\bstand\b","Where should I stand, and should I keep moving?",10,None),
 (r"\b(more people|get people|take (a )?flyers?|people (not|dont) take|refus\w*|said no|say no|rejected)\b","How can I get more people to take a flyer?",9,r"\b(nobody|noone|no one)\b"),
 (r"\btrack\w*\b|\bmetrics\b|\bwhat do you (measure|look at)\b","What do you track on every mission?",8,None),
 (r"\bflag\w*\b|\bzero\b|\blow numbers\b|\bwarning\b","What gets a mission flagged?",10,r"\bno scans\b"),
 (r"\bgood mission\b|\bwhat makes a good\b|\bdo (a )?(good|great) job\b|\bimprove\b|\bbetter numbers\b","What does a good mission look like?",9,None),
 (r"\bgps\b|\bspot checks?\b|\bhow do you know\b|\bwatching\b|\bmonitor\w*\b","How do you know how my mission went?",9,None),
 (r"\bwho (do i|to|should i) (message|contact|ask|call|text)\b|\bcontact\b|\bphone number\b|\bteam leader number\b","#who-to-message",8,None),
]
INTENTJSON=json.dumps([[re_,(t if t.startswith('#') else qhref(t)[0]),w,(n or '')] for re_,t,w,n in INTENTS]).replace('</','<\\/')
for _r in INTENTS: re.compile(_r[0]); _r[3] and re.compile(_r[3])
NUMFONT=open('numfont.b64').read().strip(); CITYJSON=json.dumps(CITIES).replace('</','<\\/'); css=open('style.css').read(); js=open('app.js').read(); LOGO=open('logo.b64').read()
SIDE=SIDE.replace('{LOGO}',LOGO)
POC_ON=os.environ.get('POC','0')=='1'
TITLE="BA Field Guide: proof of concept" if POC_ON else ("BA Field Guide Preview" if PREVIEW else "BA Field Guide Denmark")
HEAD=f"""<title>{TITLE}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400..800&display=swap">
<style>@font-face{{font-family:"OPZ Num";src:url(data:font/woff2;base64,{NUMFONT}) format("woff2");font-weight:100 900;font-display:block}}
{css}</style>"""
exec(open('poc.py').read())   # A to Z index, and the proof-of-concept views when POC=1
def body(share):
    return f"""<div class="app" id="app" data-share="{share}">
<a class="skip" href="#main">Skip to content</a>
{SIDE}
<div class="scrim" id="scrim" hidden></div>
<div class="toast" id="toast" role="status" aria-live="polite" hidden></div>
<script type="application/json" id="city-data">{CITYJSON}</script>
<script type="application/json" id="intent-data">{INTENTJSON}</script>
<script type="application/json" id="pickup-data">{PICKUPJSON}</script>
<script type="application/json" id="opj-data">{json.dumps(dict(start=OPJ_START,end=OPJ_END,hours=OPJ_HOURS_TEXT,away=OPJ_AWAY))}</script>
<div class="main-col">
<header class="topbar">
<button type="button" class="icon-btn menu-btn" id="menu-btn" aria-label="Open menu" aria-controls="side" aria-expanded="false">{ic('menu')}</button>
<a class="brand brand-m" href="#home"><img class="logo" src="data:image/png;base64,{LOGO}" alt="Oppizi" width="79" height="22"></a>
<nav class="crumbs" aria-label="Breadcrumb"><a href="#home">Field Guide</a><span aria-hidden="true">/</span><span class="cur" id="crumb">Home</span></nav>
<div class="searchbox" id="searchbox">
<label class="search" for="q"><span class="sr">Search the guide</span>{ic('search')}<input id="q" type="search" placeholder="Search questions…" autocomplete="off" enterkeyhint="search" role="combobox" aria-expanded="false" aria-controls="results" aria-autocomplete="list"><kbd>/</kbd></label>
<div class="results" id="results" role="listbox" aria-label="Search results" hidden></div>
</div>
{CITYSWITCH}
<a class="btn btn-primary top-cta" href="#contact">{ic('contact')}<span>Contact</span></a>
</header>
<main class="content" id="main">
{PV}
{POCBAR}
{HOME}
{WEEK}
{NOW}
{MCARD}
{CITYPAGE}
{pages}
{FIXVIEWS}
{CONTACT}
{URGENT}
{WELCOME}
{TLPAGE}
{POCVIEWS}
{AZ}
{WHATSNEW if PREVIEW else ''}
<footer class="foot"><span>Last updated 15 December 2026</span><span class="foot-l"><a href="#contact">Still stuck? Contact us</a></span></footer>
</main>
</div>
{TABBAR}
</div>
<script>{js}</script>"""
ART_URL=os.environ.get('ART_URL',"https://claude.ai/artifact/JfpVznQcCcRqPUp6s7GsNY")
open('ba-field-guide-preview.html' if PREVIEW else 'ba-field-guide.html','w').write(HEAD+"\n"+body(ART_URL))
import os,shutil
SITE='site-poc' if POC_ON else ('site-preview' if PREVIEW else 'site')
os.makedirs(SITE,exist_ok=True)
FAV="data:image/svg+xml,"+"%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23EF2B55'/%3E%3Ctext x='32' y='42' font-family='Arial' font-weight='900' font-size='28' text-anchor='middle' fill='white'%3EBA%3C/text%3E%3C/svg%3E"
site=f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Answers to the questions Oppizi Denmark brand ambassadors ask most: location, booking, pickups, check-in, the offer, pay and referrals.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#EF2B55">
<link rel="icon" href="{FAV}">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="manifest.json">
<meta name="apple-mobile-web-app-title" content="BA Guide">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
{HEAD}
</head>
<body>
{body('')}
</body>
</html>"""
open(SITE+'/index.html','w').write(site)
for f in ['referral-part-1.jpg','referral-part-2.jpg','flyering-how.mp4','flyering-how.jpg']:
    if os.path.exists(f): shutil.copy(f,SITE+'/'+f)
# home-screen icon: "Add to Home Screen" shows the Oppizi logo and opens like an app
for f in ['apple-touch-icon.png','icon-192.png','icon-512.png']:
    if os.path.exists('icons/'+f): shutil.copy('icons/'+f,SITE+'/'+f)
json.dump(dict(name="Oppizi BA Field Guide",short_name="BA Guide",start_url="./",scope="./",display="standalone",
  background_color="#F8FAFC",theme_color="#EF2B55",
  icons=[dict(src="icon-192.png",sizes="192x192",type="image/png",purpose="any maskable"),
         dict(src="icon-512.png",sizes="512x512",type="image/png",purpose="any maskable")]),
  open(SITE+'/manifest.json','w'),indent=1)
print(len(HEAD+body('')), sum(len(s['qs']) for s in SECTIONS))
