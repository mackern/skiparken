"""Den engelske utgaven. Kalles fra bygg.py, som eier maler, tegninger og skjermbilder."""

VIDEO = [
 ('kom-i-gang','Getting started','1:54','Create an account and add your first ski.',
  '<ol><li>Tap <b>Create new account</b> and choose whether you are an athlete, or a ski tech, parent or coach.</li><li>Enter your name, club, email and password, and accept the terms.</li><li>Tap <b>+</b> in My Skis. Give the ski a short name, and choose brand, type and temperature category.</li><li>Add the grind if you know it, and tap <b>Save ski</b>.</li></ol>'),
 ('smorer','For ski techs, parents and coaches','2:37','Connect to an athlete, and run the tests on your own phone.',
  '<ol><li>Create your own account, and choose <b>Ski tech, parent or coach</b>. The athlete needs an account too, because that is where the skis are.</li><li>Go to <b>Home</b>, tap <b>Find</b> and search for the name. Choose <b>Can view and edit</b>, and tap <b>Ask for access</b>.</li><li>The athlete accepts under <b>Home</b>, and decides what you can do. Access can be changed or ended at any time.</li><li>Tap <b>Open</b> on the athlete, and create the test under <b>Tests</b>. The result also appears on the athlete\'s phone once you are both online.</li></ol><p class="lite">If you follow several athletes, they are all under <b>Home</b>. The bar at the top shows whose skis you are working on.</p>'),
 ('navngiving','Naming your skis','0:32','A short name makes a pair easy to find, both in the wax room and in the app.',
  '<ul><li>Use something already printed on the ski, such as the last digits of the serial number: 561.</li><li>If you have several brands, you can put the first letter of the brand in front. A Fischer then becomes F-561.</li><li>The colour in the list shows which temperature category you have set for the ski.</li></ul>'),
 ('testtyper','Three ways to test','0:38','A parallel test, a glide-out test and timing do not tell you the same thing. See what works when you are alone, and when there are two of you.',
  '<ul><li><b>Parallel test:</b> two pairs side by side down the same hill. This is the most reliable method.</li><li><b>Glide-out test:</b> you mark how far each pair glides. You can do it alone, but it is less certain.</li><li><b>Time:</b> you time a run down a hill, with a new pair on each run.</li></ul>'),
 ('duell','Running a duel','0:53','Two skiers, two pairs of skis and two runs with a ski swap.',
  '<ol><li>Start side by side, hold on to each other until you are at the same speed, and let go together.</li><li>Read how many centimetres one pair is ahead.</li><li>Swap skis and ski the same tracks again.</li><li>Add the two runs together. Only the total goes into the app.</li></ol><p class="lite"><a href="articles/parallel-test.html">Read more about parallel tests, and try the calculator</a></p>'),
 ('cup','A cup with several pairs','1:15','When you have many pairs, they meet two by two until you have a winner.',
  '<ul><li>With an odd number, one pair gets a walkover and sits out the round.</li><li>Each duel is two runs with a ski swap.</li><li>The app adds up the distances, so every pair gets a number against the cup winner.</li><li>You can set up the duels in advance, or choose skis as you go.</li></ul>'),
 ('produkttest','Testing glide wax and other products','2:15','Find out which glide wax is best in the conditions, without the test counting towards your skis.',
  '<ol><li>Tap <b>+</b> under <b>Tests</b>, and choose <b>Product test</b> as the purpose.</li><li>Enter the conditions, choose the skis, and write which product is on each ski.</li><li>Run a cup, or enter the result directly in the test. The product is shown with the ski.</li><li>Open <b>Statistics</b>, and choose the <b>Product tests</b> report. It lists all the tests with weather, conditions and ranking.</li></ol><p class="lite">Product tests are not included in the ski statistics. If you were testing for a race, you can add the race with the flag on the test.</p>'),
 ('slip','Grinds and the timeline','0:51','See whether a new grind made the ski better.',
  '<ol><li>Record the grind on the ski with type, RA and date.</li><li>Test the ski again, preferably against the same pairs as before.</li><li>Open the timeline, and compare tests in similar conditions before and after the grind.</li></ol>'),
 ('lan','Lend, transfer or sell skis','2:28','Let someone try a pair, or pass it on with its grinds and test history.',
  '<ul><li><b>Lending:</b> open the ski, tap <b>Transfer or lend out</b> and choose <b>Lend out</b>. You must be connected in the app. The borrower accepts under <b>Home</b>, and can test the ski against their own.</li><li><b>After the loan:</b> the borrower taps <b>Return ski</b>. If the ski is staying there, the owner taps <b>Make permanent</b>.</li><li><b>Siblings:</b> if you have access to both, you can tap <b>Add skis from others</b> when you choose skis for a test.</li><li><b>Selling:</b> choose <b>Transfer</b> and <b>With a code</b>, and send the code to the buyer. The buyer taps <b>Have a transfer code?</b> in My Skis.</li></ul><p class="lite">The ski stays yours until the code is used. You arrange the payment yourselves, outside the app.</p>'),
]
ARTIKLER = [
 ('parallelltest','parallel-test','How to run a parallel test','Two pairs of skis, two skiers and two runs. Swap skis between the runs, and you measure the skis, not the skiers.'),
 ('slip-og-fore','grinds-and-conditions','Grinds and conditions: what works when?','Fine structure for cold, dry snow, coarser for wet. Here is why, and when a new grind can be worth it.'),
 ('nar-og-hvor','when-and-where','When and where should you test skis?','The time and the hill decide whether a test tells you anything about race day.'),
]
SPØRSMÅL = [
 ('What does the app cost?','All features are free to begin with. Later, some features will move to a paid Premium version. You will be told at least 30 days in advance.'),
 ('Can I use the app without a connection?','Yes. You can record skis and tests offline, and everything syncs when you are back online. The first time, you need a connection to create an account and log in.'),
 ('How do I give my ski tech or coach access?','You connect by one of you finding the other by name from <b>Home</b> and sending a request. Nobody sees your skis until you have accepted. You decide whether they can only view, or also edit, and you can end the access whenever you like.'),
 ('Can I lend or give away a pair?','Yes. Open the ski and tap <b>Transfer or lend out</b>.'),
 ('Can I change the temperature categories?','Yes. Under <b>Settings</b> and <b>Temperature categories</b> you can choose your own names, colours and degrees for Cold, Medium, Zero and Warm.'),
 ('How do I find out which conditions suit a ski best?','Open <b>Statistics</b> and choose the report <b>Per conditions</b>. It shows the average place in each temperature category. A star marks the best one. Few tests give an uncertain answer.'),
 ('What does RA mean?','RA is a measure of how rough the base is after grinding. You get the number from whoever ground the ski. The field is optional.'),
 ('Can I get my data out?','Yes. Under <b>Settings</b> you can export skis, tests and grinds to Excel.'),
 ('I have forgotten my password','Tap <b>Forgot password?</b> on the login page, and you will get an email with a link. If you cannot find it, check your spam folder.'),
 ('How do I delete my account?','Go to <b>Settings</b> and choose <b>Delete account</b>. Everything is deleted straight away. If you no longer have the app, you can <a href="https://app.skitesting.com/personvern.html#delete">ask for deletion by email</a>.'),
]
FØRE = [('Cold','#16803f','Colder than −8 °C. Finest structure, for cold, dry snow.'),('Medium','#1f66c1','−8 to −2 °C. Fine structure.'),('Zero','#5b6f8a','−2 to +1 °C. Slightly coarser, to reduce suction from moist snow.'),('Warm','#c22f29','Warmer than +1 °C. Coarse structure, for wet snow.')]

def lag(b):
    side, bilde, APP = b['side'], b['bilde'], b['APP']
    scene = b['SCENE'].replace('bilder/app-','bilder/en/app-').replace(b['SCENE'].split('aria-label="')[1].split('"')[0],'Skis standing in the snow on both sides of a phone showing the ski list in Skiparken')
    def kort(n):
        v = next(v for v in VIDEO if v[0]==n)
        return f'<a class="kort" href="help.html#{n}"><img src="{{r}}bilder/video-{n}.jpg" alt="" loading="lazy" width="960" height="540"><h3>{v[1]}</h3><p>{v[3]}</p></a>'
    def app(n, alt): return f'<img src="{{r}}bilder/en/app-{n}.webp" alt="{alt}" width="760" height="1551" loading="lazy">'

    side('en/index.html','Skiparken: keep track of your cross-country skis','Skiparken is an app for cross-country skis: ski tests, cups, grinds and statistics in one place. For athletes, parents, ski techs and coaches.',f'''
<section class="hero">
<div class="inn"><div class="tekst"><div>
<h1>Know which skis run best in today’s conditions</h1>
<p>Skiparken keeps track of your cross-country skis, your tests and your grinds. No more relying on memory before the next race.</p>
<div class="rad"><a class="knapp" href="help.html">See how it works</a></div>
<small>Coming to iPhone and Android. The app is being tested now.</small>
</div></div></div>
{scene}
</section>
<section class="band flush"><div class="inn duo">
<div><h2>Log the test while you are still on the hill</h2>
<p>Enter distance, time or placement for each pair, and how the skis felt. Temperature, precipitation and snow type are saved with it, so the test still makes sense next winter.</p>
<p>The app works offline. Everything syncs when you are back online.</p></div>
<div class="utsnitt">{app('resultat','Results from a test, with centimetres behind and feeling for each pair')}</div>
</div></section>
<section class="band is flush"><div class="inn duo">
<div><h2>Find the winner with a cup</h2>
<p>The pairs meet two by two in parallel tests until one is left. The app sets up the rounds and works out how far each pair is behind the winner.</p>
<p><a href="help.html#cup" style="font-weight:700">Watch the cup video</a></p></div>
<div class="utsnitt">{app('cup','A cup where ski 513 has beaten 648 and 231')}</div>
</div></section>
<section class="band"><div class="inn duo">
<div class="tlf">{app('fore','The Per conditions report in Statistics, with the average place in cold, medium, zero and warm conditions for each ski')}</div>
<div><h2>See which conditions suit each ski</h2>
<p>One test can be luck. The “Per conditions” report gathers all your tests and shows how each pair has done in cold, medium, zero and warm conditions. It also tells you whether you have put the ski in the right category.</p>
<p>You can filter the statistics by season, temperature, snow type and technique. The timeline on each ski shows tests and grinds together, so you can see whether the new grind really helped.</p></div>
</div></section>
<section class="band natt"><div class="inn duo">
<div><h2>When you help others</h2>
<p>If you are a ski tech, coach or parent, you can open the skis of athletes who have given you access. The athlete decides whether you can only view, or also edit.</p>
<p>You get a notice in the app when new tests are recorded.</p></div>
<div class="tlf">{app('hjem','The Home page with three athletes the user has access to')}</div>
</div></section>
<section class="band"><div class="inn">
<h2>Learn to use the app</h2>
<div class="tre">{kort('kom-i-gang')}{kort('duell')}{kort('slip')}</div>
<p style="margin:28px 0 0"><a href="help.html">All the help videos</a></p>
</div></section>
<section class="band is"><div class="inn duo" style="align-items:start">
<div><h2>Free to begin with</h2>
<p>All features are free at the start. Later, some features will move to a paid Premium version.</p></div>
<div><p><b>You will be told at least 30 days in advance.</b> You keep everything you have entered, and you pay nothing unless you choose to.</p>
<p><b>No ads and no tracking in the app.</b> Your information is not sold. <a href="{APP}personvern.html#en" style="color:inherit">Read the privacy policy</a></p></div>
</div></section>
''')

    leksjoner = ''.join(b['leksjon'](v).replace('src="bilder/','src="{r}bilder/').replace('Spill av: ','Play: ').replace('Spill av · ','Play · ') for v in VIDEO)
    side('en/help.html','Help and videos – Skiparken','Short videos showing how to use Skiparken, and answers to common questions.',f'''
<section class="band natt" style="padding-bottom:clamp(32px,4vw,56px)"><div class="inn">
<h1>Help and videos</h1>
<p class="ingress" style="margin:18px 0 0">Short videos without sound. The text in them is in Norwegian for now, so the steps are written in English beside each one.</p>
<nav class="innhold" aria-label="On this page">{''.join(f'<a href="#{v[0]}">{v[1]}</a>' for v in VIDEO)}<a href="#questions">Common questions</a></nav>
</div></section>
<div class="band"><div class="inn">{leksjoner}</div></div>
<section class="band is" id="questions" style="--strek:#3a4753"><div class="inn duo" style="align-items:start">
<div><h2>Common questions</h2><p>If you cannot find the answer, write to <a href="mailto:support@skitesting.com" style="color:inherit">support@skitesting.com</a>.</p></div>
<div>{''.join(f'<details><summary>{s}</summary><p>{a}</p></details>' for s,a in SPØRSMÅL).replace('<a href','<a style="color:inherit" href')}</div>
</div></section>
''',['videoer'])

    side('en/articles/index.html','Articles about skis and testing – Skiparken','Articles about testing cross-country skis, grinds and snow conditions.',f'''
<section class="band natt" style="padding-block:clamp(36px,5vw,64px)"><div class="inn"><h1>Articles</h1><p class="ingress" style="margin:16px 0 0">About testing, grinds and conditions, for getting more out of the skis you already have.</p></div></section>
<div class="band"><div class="inn liste" style="max-width:920px">{''.join(f'<a href="{f}.html">{bilde(n)}<div><h2>{t}</h2><p>{o}</p></div></a>' for n,f,t,o in ARTIKLER)}</div></div>
''')

    def artikkel(n, brød, kilder, skript=()):
        f,t,o = next((f,t,o) for a,f,t,o in ARTIKLER if a==n)
        side(f'en/articles/{f}.html',f'{t} – Skiparken',o,f'''
<div class="band natt" style="padding-block:clamp(36px,5vw,64px)"><div style="max-width:720px;margin-inline:auto"><h1 style="font-size:clamp(32px,4.4vw,48px)">{t}</h1><p class="ingress" style="margin:18px 0 0">{o}</p></div></div>
<div class="band"><article class="tekst">{brød}
<div class="kilder"><b>Sources</b><ul>{''.join(f'<li><a href="{u}">{x}</a></li>' for x,u in kilder)}</ul><p style="margin:0"><a href="index.html">All articles</a></p></div></article></div>
''',skript,'en/articles/index.html')

    tur = lambda i,c,v: f'<fieldset><legend>Run {i}</legend><select id="foran{i}" aria-label="Which ski was ahead in run {i}"><option value="A"{" selected" if v=="A" else ""}>Ski A was ahead</option><option value="B"{" selected" if v=="B" else ""}>Ski B was ahead</option></select><input id="cm{i}" type="number" inputmode="numeric" min="0" max="999" value="{c}" aria-label="Centimetres in run {i}"></fieldset>'
    artikkel('parallelltest',f'''
<p>In a parallel test, two skiers glide side by side down the same hill, each on their own pair. You can read the difference between the pairs directly in centimetres. All you need is two skiers, two pairs of skis and an even hill.</p>
<h2>Make the skis equal first</h2>
<p>To compare the skis, everything else has to be the same. Use the same glide wax and the same brushing on every pair. Otherwise you will not know whether it was the ski or the wax that won.</p>
<h2>How to do it</h2>
<ol><li>Find a gentle hill with two equally fast tracks, preferably with a flat at the end.</li>
<li>Stand side by side, and hold on to each other until you are at the same speed.</li>
<li>Let go at a fixed point, and stand completely still.</li>
<li>Read the distance between the pairs at a fixed finish point.</li>
<li>Swap skis with each other, and ski the same tracks again.</li></ol>
<h2>Why you have to swap skis</h2>
<p>A heavier skier, a lower position or a slightly faster track can be worth many centimetres. When you swap skis and keep your tracks, that advantage counts once for each pair. What is left when you add the runs together is the difference between the skis.</p>
<h2>Add the two runs together</h2>
<p>If the same ski is ahead both times, add the distances. If the other ski is ahead in run two, subtract. This total is what you enter in Skiparken, not each run.</p>
<div class="kalk"><h3>Try it</h3>{tur(1,30,'A')}{tur(2,15,'B')}<output id="svar" for="foran1 cm1 foran2 cm2"></output></div>
<p>Some people use the average of the two runs instead. The skis end up in the same order, but the numbers are half the size. So use the same method every time.</p>
<h2>When it is nearly even</h2>
<p>If only a few centimetres separate them, you may not get the same result next time. Do another round, or let the feel of the skis decide. Note it along with the result.</p>
''',[('ProXCskiing: Ski testing: How, where, and when (part 1)','https://www.proxcskiing.com/equipment/ski-testing-how-where-and-when-part-1/'),('ProXCskiing: Ski testing: Where and when (part 2)','https://www.proxcskiing.com/equipment/ski-testing-where-and-when-part-2/')],['parallelltest'])

    artikkel('slip-og-fore',f'''
<p>When a ski is ground, the stone cuts a pattern of small grooves in the base. The pattern is called structure. It decides how much of the base touches the snow, and how easily the water under the ski gets away.</p>
<h2>Water is the difference between cold and warm</h2>
<p>A thin film of water forms under the ski as it glides. On wet snow there is too much of it, and the ski gets sucked down. You then need deeper grooves to lead the water away. On cold snow there is little water, and the snow crystals are hard and sharp. A sharp, coarse structure then works against you.</p>
<p>The main rule is therefore: the wetter the snow, the coarser the structure. The overview links this to the four temperature categories in Skiparken, with the degrees the app starts with. Workshops set the limits differently, and the ranges often overlap, so ask whoever grinds your skis.</p>
<div class="føre">{''.join(f'<div style="background:{c}"><b>{n}</b><span>{t}</span></div>' for n,c,t in FØRE)}</div>
<p>If in doubt, a structure that is slightly too fine is usually better than one that is too coarse, according to Swix. You can make a fine grind coarser for the day with a structure tool, but you cannot make a coarse grind finer without grinding again.</p>
<h2>When should you grind again?</h2>
<ul><li><b>New skis:</b> the factory grind is made to suit most people. A grind for your conditions can give you more.</li>
<li><b>Skis in regular use:</b> a common piece of advice is to consider a new grind about once a year.</li>
<li><b>Damage:</b> scratches, gouges or a base burnt by too much heat.</li></ul>
<p>If the ski runs well, there is no reason to grind it just because a year has passed. On very cold, dry snow, a ski that has been used and waxed many times can run better than a freshly ground one, because the structure has become more rounded.</p>
<h2>Find out whether the grind worked</h2>
<p>A new grind is not automatically better. Test the ski against the same pairs before and after, and only compare tests in roughly the same conditions. If the ski goes from fourth to second in the cold several times in a row, that is a good sign. A single test says little.</p>
<p>Skiparken shows grinds and tests on the same timeline. <a href="../help.html#slip">Watch the video about grinds and the timeline</a>.</p>
''',[('Swix: Guide to base structuring','https://swixsport.com/eu/article/wax-manual/guide-to-base-structuring'),('ProXCskiing: Are you grinding your skis correctly? (with Oslo Sportslager’s categories)','https://www.proxcskiing.com/equipment/are-you-grinding-your-skis-correctly-expert-advice-for-superior-glide/'),('Almqvist et al. (2022), Frontiers in Sports and Active Living: on friction between skis and snow','https://pmc.ncbi.nlm.nih.gov/articles/PMC8980609')])

    artikkel('nar-og-hvor','''
<p>A ski test tells you which skis were best there and then. The more the test resembles the race, the more the answer is worth.</p>
<h2>Test on the course if you can</h2>
<p>The snow on the course may be different from the snow in the stadium. Some places have man-made snow in the stadium and natural snow elsewhere. If you only test where it is easiest to get to, you may end up with the wrong pair.</p>
<p>Think about the sun too. The snow on a south-facing hill can be soft while it is still hard on the north side. Try both if you can.</p>
<h2>Choose the right hill</h2>
<ul><li>Use two equal tracks. Check that one is not faster than the other.</li>
<li>A long downhill that runs out onto a flat shows the differences best.</li>
<li>Let the skis glide for more than five seconds after you let go.</li></ul>
<h2>The day before, and one last check</h2>
<p>The day before the race is often the best time, ideally when conditions are close to what you expect. You can then rule out most of the pairs without rushing. If you have time on race day, compare only the best two.</p>
<p>Be a little careful about trusting the last test. Conditions at the start may differ from what you meet halfway round or towards the finish.</p>
<h2>Write down the conditions every time</h2>
<p>The result is worth little a year from now if you do not know what the snow was like. Note this along with the test:</p>
<ul><li>air temperature and snow temperature</li><li>natural or man-made snow, and whether it is new or old</li><li>precipitation</li><li>how the skis felt, not just which one won</li></ul>
<p>After a few tests in similar conditions you start to see a pattern. You can then turn up to the next race with two or three candidates instead of every pair you own.</p>
''',[('ProXCskiing: Ski testing: Where and when (part 2)','https://www.proxcskiing.com/equipment/ski-testing-where-and-when-part-2/'),('ProXCskiing: Ski testing: How, where, and when (part 1)','https://www.proxcskiing.com/equipment/ski-testing-how-where-and-when-part-1/')])

    side('en/about.html','About – Skiparken','Who makes Skiparken, and how to get in touch.','''
<section class="band natt" style="padding-block:clamp(36px,5vw,64px)"><div style="max-width:720px;margin-inline:auto"><h1>About</h1><p class="ingress" style="margin:16px 0 0">Skiparken is made by Tommy Sørlien.</p></div></section>
<div class="band"><article class="tekst">
<p>Many skiers have more pairs than they can keep in their head. Which pair ran so well on the new snow last year? When were they last ground, and did it actually make them better? Skiparken keeps the answers in one place.</p>
<p>The app is made for cross-country skiing, with skate, classic and double pole. It is for athletes, and for the parents, ski techs and coaches who help them. “Skipark” is Norwegian for the collection of skis you own.</p>
<h2>Contact</h2>
<p>Do you have a question, a bug to report or a suggestion? Write to <a href="mailto:support@skitesting.com">support@skitesting.com</a>.</p>
</article></div>
''')
