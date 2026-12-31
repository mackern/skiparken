#!/usr/bin/env python3
"""Lager HTML-sidene på norsk og engelsk (engelsk tekst ligger i engelsk.py).

Prøveversjon:  python3 bygg.py .. https://mackern.github.io/skiparken/
Eget domene:   python3 bygg.py .. https://skitesting.com/
Søkemotorer slipper til først når PRØVE settes til False.
"""
import sys, pathlib, html, math
from urllib.parse import urlparse
UT = pathlib.Path(sys.argv[1])
SITE = sys.argv[2]
ROT = urlparse(SITE).path
PRØVE = True  # True = søkemotorer holdes ute. Sett til False når siden er ferdig.
MENY = [('index.html','Forside'),('hjelp.html','Hjelp'),('artikler/index.html','Artikler'),('om-oss.html','Om oss')]
APP = 'https://app.skitesting.com/'
# Samme side på begge språk
PAR = {'index.html':'en/index.html','hjelp.html':'en/help.html','artikler/index.html':'en/articles/index.html',
 'artikler/parallelltest.html':'en/articles/parallel-test.html','artikler/slip-og-fore.html':'en/articles/grinds-and-conditions.html',
 'artikler/nar-og-hvor.html':'en/articles/when-and-where.html','om-oss.html':'en/about.html'}
MENY_EN = [('en/index.html','Home'),('en/help.html','Help'),('en/articles/index.html','Articles'),('en/about.html','About')]
TIL_NB = {b:a for a,b in PAR.items()}
def adresse(f): return SITE + f.replace('index.html','')

def side(fil, tittel, om, innhold, skript=(), aktiv=None):
    en = fil.startswith('en/'); r = '../' * fil.count('/')
    nb, eng = (TIL_NB[fil], fil) if en else (fil, PAR.get(fil, 'en/index.html'))
    T = (lambda n,e: e if en else n)
    meny = ''.join(f'<a href="{r}{f}"{" aria-current=page" if f==(aktiv or fil) else ""}>{n}</a>' for f,n in T(MENY,MENY_EN))
    språk = f'<a class="sprak" href="{r}{nb}" lang="nb" hreflang="nb">Norsk</a>' if en else f'<a class="sprak" href="{r}{eng}" lang="en" hreflang="en">English</a>'
    js = ''.join(f'<script src="{r}js/{s}.js"></script>\n' for s in skript)
    søk = '<meta name="robots" content="noindex">' if PRØVE or fil=='404.html' else f'''<link rel="canonical" href="{adresse(fil)}">
<link rel="alternate" hreflang="nb" href="{adresse(nb)}">
<link rel="alternate" hreflang="en" href="{adresse(eng)}">'''
    (UT/fil).parent.mkdir(parents=True, exist_ok=True)
    (UT/fil).write_text(f'''<!DOCTYPE html>
<html lang="{T('nb','en')}">
<head>
<meta charset="utf-8">
<title>{tittel}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{html.escape(om)}">
<meta property="og:title" content="{tittel}">
<meta property="og:description" content="{html.escape(om)}">
<meta property="og:image" content="{SITE}bilder/{T('','en/')}deling.png">
{søk}
<link rel="icon" href="{r}bilder/ikon-32.png">
<link rel="apple-touch-icon" href="{r}bilder/ikon-180.png">
<link rel="stylesheet" href="{r}css/stil.css">
</head>
<body>
<a class="hopp" href="#innhold">{T('Hopp til innholdet','Skip to content')}</a>
<header class="topp"><div class="inn">
<a class="merke" href="{r}{T('','en/')}index.html"><img src="{r}bilder/ikon-180.png" alt="" width="34" height="34">Skiparken</a>
<nav aria-label="{T('Hovedmeny','Main menu')}">{meny}{språk}</nav>
</div></header>
<main id="innhold">
{innhold.replace("{r}", r).strip()}
</main>
<footer><div class="inn">
<div>Skiparken<br><a href="mailto:support@skitesting.com">support@skitesting.com</a></div>
<nav aria-label="{T('Bunnmeny','Footer menu')}">{meny.replace(' aria-current=page','')}<a href="{APP}personvern.html{T('','#en')}">{T('Personvern','Privacy')}</a><a href="{APP}vilkar.html{T('','#en')}">{T('Brukervilkår','Terms of use')}</a></nav>
</div></footer>
{js}</body>
</html>
''', encoding='utf-8')

# ---------- forsidebildet: skiparken som står i snøen, med appen i midten ----------
def ski(x, topp, vinkel, farge, mørk, navn, lys='#ffffff', stripe=''):
    b = 30; bunn = 800
    return f'''<g transform="rotate({vinkel} {x} {bunn})">
<path id="s" d="M{x-b} {bunn} L{x-b+3} {topp+60} C{x-b+3} {topp+10} {x-14} {topp} {x} {topp} C{x+14} {topp} {x+b-3} {topp+10} {x+b-3} {topp+60} L{x+b} {bunn}Z" fill="{farge}"/>
<path d="M{x-b} {bunn} L{x-b+3} {topp+60} C{x-b+3} {topp+10} {x-14} {topp} {x} {topp} C{x-8} {topp+8} {x-10} {topp+40} {x-10} {topp+80} L{x-12} {bunn}Z" fill="{mørk}" opacity=".55"/>
<path d="M{x-b+2} {topp+285} l{2*b-4} -34 v16 l-{2*b-4} 34z M{x-b+2} {topp+315} l{2*b-4} -34 v16 l-{2*b-4} 34z" fill="{stripe or mørk}"/>
<text x="{x}" y="{topp+110}" text-anchor="middle" transform="rotate(-90 {x} {topp+140}) translate(0 40)" font-size="34" font-weight="800" fill="{lys}">{navn}</text></g>'''.replace(' id="s"','')
def fjell(y, h, n, frø):
    p=f'M0 {y}'
    for i in range(n+1):
        x=1440*i/n; p+=f' L{x:.0f} {y-h*(.35+.65*abs(math.sin(i*frø+1))):.0f}'
    return p+f' V900 H0Z'
def skog(y, n, h, frø):
    d=''
    for i in range(n):
        x=1440*(i+.5)/n+14*math.sin(i*frø); t=h*(.6+.4*abs(math.sin(i*frø*1.7)))
        d+=f'M{x-t*.24:.0f} {y+20} L{x:.0f} {y-t:.0f} L{x+t*.24:.0f} {y+20}Z'
    return d
SCENE = f'''<svg class="scene" viewBox="0 0 1440 800" preserveAspectRatio="xMaxYMax slice" role="img" aria-label="Seks ski står i snøen på hver side av en telefon som viser skiene i Skiparken">
<defs><linearGradient id="snø" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3f7f9"/><stop offset="1" stop-color="#c3d0d9"/></linearGradient></defs>
<path d="{fjell(560,250,9,1.9)}" fill="#33434f" opacity=".6"/>
<path d="{fjell(610,170,13,2.6)}" fill="#1c2833"/>
<path d="{skog(640,60,95,2.3)}" fill="#0b1218"/>
<path d="M0 640 C300 610 700 660 1000 632 S1340 630 1440 645 V800 H0Z" fill="#83949f"/>
{ski(868,150,-5,'#1fbf6b','#0d7540','231')}
{ski(944,90,-2.5,'#34424e','#141d25','513','#d9ff3f','#d9ff3f')}
{ski(1318,120,2.5,'#ff4d3d','#a8241a','877')}
{ski(1384,200,2.5,'#3f8fe8','#1b58ab','648')}
<g transform="rotate(1 1136 800)"><rect x="996" y="150" width="280" height="640" rx="42" fill="#262f38"/><rect x="998" y="152" width="276" height="640" rx="40" fill="none" stroke="#6b7a87" stroke-width="2"/>
<clipPath id="skjerm"><rect x="1007" y="161" width="258" height="620" rx="32"/></clipPath><image href="{{r}}bilder/app-ski.webp" x="1007" y="161" width="258" height="527" clip-path="url(#skjerm)"/></g>
{ski(1010,330,-7,'#f3f7f9','#a9b8c4','402','#0c1116')}
{ski(1262,310,4,'#d9ff3f','#8fae12','561','#0c1116')}
<path d="M0 716 C260 676 560 736 820 700 C940 684 1020 706 1140 694 C1270 682 1360 690 1440 704 V800 H0Z" fill="url(#snø)"/>
<path d="M0 760 C300 736 700 776 1440 742" fill="none" stroke="#8d9ca8" stroke-width="5"/><path d="M0 778 C300 754 700 794 1440 760" fill="none" stroke="#8d9ca8" stroke-width="5"/>
</svg>'''

# ---------- videoer ----------
VIDEO = [
 ('kom-i-gang','Kom i gang','1:54','Lag en konto og legg inn den første skien.',
  '<ol><li>Trykk <b>Opprett ny konto</b> og velg om du er utøver, eller smører, forelder eller trener.</li><li>Fyll inn navn, klubb, e-post og passord, og godta vilkårene.</li><li>Trykk <b>+</b> i Mine ski. Gi skien et kort navn, og velg merke, type og temperaturkategori.</li><li>Legg til slipen hvis du kjenner den, og trykk <b>Lagre ski</b>.</li></ol>'),
 ('smorer','For smører, forelder og trener','2:37','Koble deg til en utøver, og kjør testene på din egen telefon.',
  '<ol><li>Lag din egen konto, og velg <b>Smører, forelder eller trener</b>. Utøveren må også ha konto, for skiene ligger der.</li><li>Gå til <b>Hjem</b>, trykk <b>Finn</b> og søk på navnet. Velg <b>Kan se og endre</b>, og trykk <b>Be om tilgang</b>.</li><li>Utøveren godtar på <b>Hjem</b>, og bestemmer hva du får gjøre. Tilgangen kan endres eller avsluttes når som helst.</li><li>Trykk <b>Åpne</b> på utøveren, og lag testen under <b>Tester</b>. Resultatet kommer også på telefonen til utøveren når begge har nett.</li></ol><p class="lite">Følger du flere utøvere, ligger alle på <b>Hjem</b>. Linjen øverst viser hvem sine ski du er inne på.</p>'),
 ('navngiving','Gi skiene gode navn','0:32','Et kort navn gjør paret lett å finne igjen, både i skiboden og i appen.',
  '<ul><li>Bruk noe som allerede står på skien, for eksempel de siste sifrene i serienummeret: 561.</li><li>Har du flere skimerker, kan du sette forbokstaven i merket foran. Da blir en Fischer til F-561.</li><li>Fargen i listen viser hvilken temperaturkategori du har satt på skien.</li></ul>'),
 ('testtyper','Tre måter å teste på','0:38','Parallelltest, lengdetest og tidtaking gir ulikt svar. Se hva som passer når du er alene, og når dere er to.',
  '<ul><li><b>Parallelltest:</b> to par side om side ned samme bakke. Dette er den mest pålitelige metoden.</li><li><b>Lengdetest:</b> du merker av hvor langt hvert par glir. Den går fint alene, men er mer usikker.</li><li><b>Tid:</b> du tar tiden ned en bakke, med et nytt par på hvert drag.</li></ul>'),
 ('duell','Slik kjører dere en duell','0:53','To løpere, to par ski og to turer med skibytte.',
  '<ol><li>Start side om side, hold i hverandre til farten er lik, og slipp samtidig.</li><li>Les av hvor mange centimeter det ene paret er foran.</li><li>Bytt ski og kjør samme spor en gang til.</li><li>Legg sammen de to turene. Bare summen skal inn i appen.</li></ol><p class="lite"><a href="artikler/parallelltest.html">Les mer om parallelltest, og prøv kalkulatoren</a></p>'),
 ('cup','Cup med flere par','1:15','Når du har mange par, møtes de to og to til dere har en vinner.',
  '<ul><li>Er det et oddetall, får ett par walkover og står over runden.</li><li>Hver duell er to turer med skibytte.</li><li>Appen legger sammen avstandene, så alle par får et tall mot cupvinneren.</li><li>Dere kan sette opp duellene på forhånd, eller velge ski underveis.</li></ul>'),
 ('produkttest','Test glider og andre produkter','2:15','Finn ut hvilken glider som er best på føret, uten at testen teller på skiene.',
  '<ol><li>Trykk <b>+</b> under <b>Tester</b>, og velg <b>Produkttest</b> som formål.</li><li>Fyll inn føret, velg skiene, og skriv hvilket produkt som ligger på hver ski.</li><li>Kjør en cup, eller legg inn resultatet rett i testen. Produktet står sammen med skien.</li><li>Åpne <b>Statistikk</b>, og velg rapporten <b>Produkttester</b>. Der ligger testene samlet, med vær, føre og rekkefølge.</li></ol><p class="lite">Produkttester er ikke med i skistatistikken. Testet du fram mot et renn, kan du legge inn rennet med flagget på testen.</p>'),
 ('slip','Slip og tidslinje','0:51','Se om en ny slip gjorde skien bedre.',
  '<ol><li>Registrer slipen på skien med type, RA og dato.</li><li>Test skien på nytt, helst mot de samme parene som før.</li><li>Åpne tidslinjen, og sammenlign tester på likt føre før og etter slipen.</li></ol>'),
 ('lan','Lån ut, overfør eller selg ski','2:28','La noen prøve et par, eller gi det videre med slip og testhistorikk.',
  '<ul><li><b>Låne ut:</b> åpne skien, trykk <b>Overfør eller lån ut</b> og velg <b>Lån ut</b>. Dere må være koblet sammen i appen. Mottakeren godtar på <b>Hjem</b>, og kan teste skien mot sine egne.</li><li><b>Etter lånet:</b> den som låner, trykker <b>Lever tilbake</b>. Skal skien bli der, trykker eieren <b>Gjør permanent</b>.</li><li><b>Søsken:</b> har du tilgang til begge, kan du trykke <b>Legg til ski fra andre</b> når du velger ski til en test.</li><li><b>Selge:</b> velg <b>Overfør</b> og <b>Med kode</b>, og send koden til kjøperen. Kjøperen trykker <b>Har du en overføringskode?</b> i Mine ski.</li></ul><p class="lite">Skien er din til koden er brukt. Betalingen ordner dere selv, utenfor appen.</p>'),
]
TITTEL = {v[0]:v for v in VIDEO}
def leksjon(v):
    n,t,l,om,steg = v
    return f'''<section class="leksjon" id="{n}">
<div class="video" data-video="{n}" data-tittel="{t}"><button type="button" aria-label="Spill av: {t}, {l}"><img src="bilder/video-{n}.jpg" alt="" loading="lazy" width="960" height="540"><span class="spill"><svg width="18" height="20" viewBox="0 0 18 20" aria-hidden="true"><path d="M1 1v18l16-9z" fill="currentColor"/></svg>Spill av · {l}</span></button></div>
<div><h2>{t}</h2><p>{om}</p>{steg}</div>
</section>'''
def videokort(n):
    v=TITTEL[n]
    return f'<a class="kort" href="hjelp.html#{n}"><img src="bilder/video-{n}.jpg" alt="" loading="lazy" width="960" height="540"><h3>{v[1]}</h3><p>{v[3]}</p></a>'

ARTIKLER = [
 ('parallelltest','Slik gjør dere en parallelltest','To par ski, to løpere og to turer. Med skibytte mellom turene er det skiene dere måler, ikke løperne.'),
 ('slip-og-fore','Slip og føre: hva passer når?','Fin struktur til kald og tørr snø, grovere til våt. Her er hvorfor, og når det kan lønne seg å slipe på nytt.'),
 ('nar-og-hvor','Når og hvor bør du teste ski?','Tidspunktet og bakken avgjør om testen forteller noe om renndagen.'),
]
# Små tegninger til artikkellisten
def bilde(n):
    if n=='parallelltest':
        g='<rect width="260" height="162" fill="#2b3b49"/><path d="M0 60 L260 96 V162 H0Z" fill="#dfe7ec"/><g transform="rotate(8 130 100)"><path d="M70 88 H176 q12 0 18 -10" stroke="#ff4d3d" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M34 118 H140 q12 0 18 -10" stroke="#0c1116" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M160 66 V140 M196 66 V140" stroke="#0c1116" stroke-width="2" stroke-dasharray="3 5"/><path d="M160 138 H196" stroke="#0c1116" stroke-width="4"/></g>'
    elif n=='slip-og-fore':
        fin=''.join(f'<path d="M{x} 0 V162" stroke="#8fc0ff" stroke-width="1.5"/>' for x in range(6,128,7))
        grov=''.join(f'<path d="M{x-40} 162 L{x+40} 0 M{x+40} 162 L{x-40} 0" stroke="#7d1a16" stroke-width="4"/>' for x in range(130,300,26))
        g=f'<rect width="130" height="162" fill="#1f66c1"/>{fin}<clipPath id="h"><rect x="130" width="130" height="162"/></clipPath><g clip-path="url(#h)"><rect x="130" width="130" height="162" fill="#e0413a"/>{grov}</g>'
    else:
        g='<rect width="260" height="162" fill="#1c2833"/><circle cx="196" cy="58" r="30" fill="#d9ff3f"/><path d="M0 40 C60 44 96 120 170 126 S230 128 260 126 V162 H0Z" fill="#dfe7ec"/><path d="M34 47 V22 h26 l-7 8 7 8 H34" stroke="#d9ff3f" stroke-width="3" fill="#d9ff3f"/><path d="M196 126 V101 h26 l-7 8 7 8 H196" stroke="#ff4d3d" stroke-width="3" fill="#ff4d3d"/>'
    return f'<svg viewBox="0 0 260 162" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{g}</svg>'

# ---------- sidene ----------
side('index.html','Skiparken: hold orden på langrennsskiene','Skiparken er en app for langrennsski: skitester, cup, slip og statistikk på ett sted. For utøvere, foreldre, smørere og trenere.',f'''
<section class="hero">
<div class="inn"><div class="tekst"><div>
<h1>Vit hvilke ski som går best på dagens føre</h1>
<p>Skiparken er appen som holder orden på langrennsskiene, testene og slipene dine. Da slipper du å stole på hukommelsen før neste renn.</p>
<div class="rad"><a class="knapp" href="hjelp.html">Se hvordan den virker</a></div>
<small>Kommer til iPhone og Android. Appen testes nå.</small>
</div></div></div>
{SCENE}
</section>
<section class="band flush"><div class="inn duo">
<div><h2>Noter testen mens dere står i bakken</h2>
<p>Skriv inn avstand, tid eller plassering for hvert par, og hvordan skiene føltes. Temperatur, nedbør og snøtype følger med, så testen fortsatt gir mening neste vinter.</p>
<p>Appen virker uten nett. Alt synkroniseres når du er på nett igjen.</p></div>
<div class="utsnitt"><img src="bilder/app-resultat.webp" alt="Resultatliste fra en test, med antall centimeter bak og følelse for hvert par" width="760" height="1551" loading="lazy"></div>
</div></section>
<section class="band is flush"><div class="inn duo">
<div><h2>Finn vinneren med cup</h2>
<p>Parene møtes to og to i parallelltest til ett står igjen. Appen setter opp rundene og regner ut hvor langt bak vinneren hvert par er.</p>
<p><a href="hjelp.html#cup" style="font-weight:700">Se video om cup</a></p></div>
<div class="utsnitt"><img src="bilder/app-cup.webp" alt="Cup der ski 513 har slått 648 og 231" width="760" height="1551" loading="lazy"></div>
</div></section>
<section class="band"><div class="inn duo">
<div class="tlf"><img src="bilder/app-fore.webp" alt="Rapporten Per føre i Statistikk, med snittplassering på kaldt, medium, null og varmt føre for hver ski" width="760" height="1551" loading="lazy"></div>
<div><h2>Se hvilket føre hver ski er best på</h2>
<p>Én test kan være flaks. Rapporten «Per føre» samler alle testene og viser hvordan hvert par har gått på kaldt, medium, null og varmt føre. Da ser du også om skien er merket med riktig kategori.</p>
<p>Statistikken kan filtreres på sesong, temperatur, snøtype og teknikk. Tidslinjen på hver ski viser testene sammen med slipene. Da ser du om den nye slipen faktisk hjalp.</p></div>
</div></section>
<section class="band natt"><div class="inn duo">
<div><h2>For deg som hjelper andre</h2>
<p>Er du smører, trener eller forelder, kan du åpne skiparken til utøvere som har gitt deg tilgang. Utøveren bestemmer om du bare kan se, eller også endre.</p>
<p>Du får varsel i appen når det er registrert nye tester.</p></div>
<div class="tlf"><img src="bilder/app-hjem.webp" alt="Hjem-siden med tre utøvere brukeren har tilgang til" width="760" height="1551" loading="lazy"></div>
</div></section>
<section class="band"><div class="inn">
<h2>Lær å bruke appen</h2>
<div class="tre">{videokort('kom-i-gang')}{videokort('duell')}{videokort('slip')}</div>
<p style="margin:28px 0 0"><a href="hjelp.html">Alle hjelpevideoene</a></p>
</div></section>
<section class="band is"><div class="inn duo" style="align-items:start">
<div><h2>Gratis den første tiden</h2>
<p>Alle funksjoner er gratis nå i starten. Senere flyttes enkelte funksjoner til en betalt Premium-versjon.</p></div>
<div><p><b>Du får beskjed minst 30 dager før.</b> Alt du har lagt inn, beholder du, og du betaler ikke noe uten at du selv velger det.</p>
<p><b>Ingen reklame og ingen sporing i appen.</b> Opplysningene dine selges ikke. <a href="{APP}personvern.html" style="color:inherit">Les personvernerklæringen</a></p></div>
</div></section>
''')

SPØRSMÅL = [
 ('Hva koster appen?','Alle funksjoner er gratis den første tiden. Senere flyttes enkelte funksjoner til en betalt Premium-versjon. Du får beskjed minst 30 dager før.'),
 ('Kan jeg bruke appen uten nett?','Ja. Du kan registrere ski og tester uten nett, og alt synkroniseres når du er på nett igjen. Første gang må du være på nett for å lage konto og logge inn.'),
 ('Hvordan gir jeg smøreren eller treneren tilgang?','Dere kobler dere sammen ved at den ene søker opp den andre på navn fra <b>Hjem</b> og sender en forespørsel. Ingen ser skiene dine før du har godtatt. Du bestemmer om de bare kan se, eller også endre, og du kan avslutte tilgangen når du vil.'),
 ('Kan jeg låne bort eller gi bort et par ski?','Ja. Åpne skien og trykk <b>Overfør eller lån ut</b>.'),
 ('Kan jeg endre temperaturkategoriene?','Ja. Under <b>Innstillinger</b> og <b>Temperaturkategorier</b> kan du velge egne navn, farger og grader for Kald, Medium, Null og Varm.'),
 ('Hvordan finner jeg ut hvilket føre en ski er best på?','Åpne <b>Statistikk</b> og velg rapporten <b>Per føre</b>. Den viser snittplasseringen i hver temperaturkategori. En stjerne markerer det beste føret. Få tester gir et usikkert svar.'),
 ('Hva betyr RA?','RA er et mål på hvor ru sålen er etter slipen. Tallet får du fra den som har slipt skien. Feltet er valgfritt.'),
 ('Kan jeg få ut dataene mine?','Ja. Under <b>Innstillinger</b> kan du eksportere ski, tester og slip til Excel.'),
 ('Jeg har glemt passordet','Trykk <b>Glemt passord?</b> på innloggingssiden, så får du en e-post med lenke. Finner du den ikke, kan den ha havnet i søppelposten.'),
 ('Hvordan sletter jeg kontoen?',f'Gå til <b>Innstillinger</b> og velg <b>Slett konto</b>. Alt slettes med en gang. Har du ikke appen lenger, kan du <a href="{APP}personvern.html#sletting">be om sletting på e-post</a>.'),
]
side('hjelp.html','Hjelp og videoer – Skiparken','Korte videoer som viser hvordan du bruker Skiparken, og svar på vanlige spørsmål.',f'''
<section class="band natt" style="padding-bottom:clamp(32px,4vw,56px)"><div class="inn">
<h1>Hjelp og videoer</h1>
<p class="ingress" style="margin:18px 0 0">Korte videoer med tekst på norsk. De er uten lyd, så du kan se dem hvor som helst.</p>
<nav class="innhold" aria-label="På denne siden">{''.join(f'<a href="#{v[0]}">{v[1]}</a>' for v in VIDEO)}<a href="#sporsmal">Vanlige spørsmål</a></nav>
</div></section>
<div class="band"><div class="inn">{''.join(map(leksjon,VIDEO))}</div></div>
<section class="band is" id="sporsmal" style="--strek:#3a4753"><div class="inn duo" style="align-items:start">
<div><h2>Vanlige spørsmål</h2><p>Finner du ikke svaret, skriv til <a href="mailto:support@skitesting.com" style="color:inherit">support@skitesting.com</a>.</p></div>
<div>{''.join(f'<details><summary>{s}</summary><p>{a}</p></details>' for s,a in SPØRSMÅL).replace('<a href','<a style="color:inherit" href')}</div>
</div></section>
''',['videoer'])

side('artikler/index.html','Artikler om ski og testing – Skiparken','Artikler om testing av langrennsski, slip og føre.',f'''
<section class="band natt" style="padding-block:clamp(36px,5vw,64px)"><div class="inn"><h1>Artikler</h1><p class="ingress" style="margin:16px 0 0">Om testing, slip og føre, for deg som vil ha mer ut av skiene du allerede har.</p></div></section>
<div class="band"><div class="inn liste" style="max-width:920px">{''.join(f'<a href="{n}.html">{bilde(n)}<div><h2>{t}</h2><p>{o}</p></div></a>' for n,t,o in ARTIKLER)}</div></div>
''')

def artikkel(n, brød, kilder, skript=()):
    t,o = next((t,o) for a,t,o in ARTIKLER if a==n)
    k=''.join(f'<li><a href="{u}">{x}</a></li>' for x,u in kilder)
    side(f'artikler/{n}.html',f'{t} – Skiparken',o,f'''
<div class="band natt" style="padding-block:clamp(36px,5vw,64px)"><div style="max-width:720px;margin-inline:auto"><h1 style="font-size:clamp(32px,4.4vw,48px)">{t}</h1><p class="ingress" style="margin:18px 0 0">{o}</p></div></div>
<div class="band"><article class="tekst">{brød}
<div class="kilder"><b>Kilder</b><ul>{k}</ul><p style="margin:0"><a href="index.html">Alle artikler</a></p></div></article></div>
''',skript,'artikler/index.html')

TUR = lambda i,c,v: f'<fieldset><legend>{i}. tur</legend><select id="foran{i}" aria-label="Hvilken ski var foran i tur {i}"><option value="A"{" selected" if v=="A" else ""}>Ski A var foran</option><option value="B"{" selected" if v=="B" else ""}>Ski B var foran</option></select><input id="cm{i}" type="number" inputmode="numeric" min="0" max="999" value="{c}" aria-label="Antall centimeter i tur {i}"></fieldset>'
artikkel('parallelltest',f'''
<p>I en parallelltest glir to løpere side om side ned samme bakke, med hvert sitt par ski. Forskjellen mellom parene kan leses rett av i centimeter. Metoden krever ikke annet utstyr enn to løpere, to par ski og en jevn bakke.</p>
<h2>Gjør skiene like først</h2>
<p>Skal du sammenligne skiene, må alt annet være likt. Bruk samme glider og samme børsting på alle parene. Ellers vet du ikke om det er skien eller smøringen som vant.</p>
<h2>Slik gjør dere det</h2>
<ol><li>Finn en slak bakke med to spor som er like raske, og gjerne en flate i enden.</li>
<li>Still dere side om side, og hold i hverandre til farten er lik.</li>
<li>Slipp på et fast punkt, og stå helt rolig.</li>
<li>Les av avstanden mellom parene ved et fast målpunkt.</li>
<li>Bytt ski med hverandre, og kjør samme spor en gang til.</li></ol>
<h2>Hvorfor dere må bytte ski</h2>
<p>En tyngre løper, en lavere stilling eller et litt raskere spor kan gi mange centimeter. Når dere bytter ski og beholder sporene, slår den fordelen ut begge veier. Det som er igjen når turene legges sammen, er forskjellen mellom skiene.</p>
<h2>Legg sammen de to turene</h2>
<p>Er samme ski foran begge ganger, plusser du avstandene. Er den andre skien foran i tur to, trekker du fra. Det er denne summen du legger inn i Skiparken, ikke hver tur.</p>
<div class="kalk"><h3>Prøv selv</h3>{TUR(1,30,'A')}{TUR(2,15,'B')}<output id="svar" for="foran1 cm1 foran2 cm2"></output></div>
<p>Noen regner i stedet snittet av de to turene. Rekkefølgen på skiene blir den samme, men tallene blir halvparten så store. Bruk derfor samme regnemåte hver gang.</p>
<h2>Når det er nesten likt</h2>
<p>Er det bare noen få centimeter som skiller, er det ikke sikkert at resultatet blir det samme neste gang. Kjør en runde til, eller la følelsen på skiene avgjøre. Noter den sammen med resultatet.</p>
''',[('ProXCskiing: Ski testing: How, where, and when (part 1)','https://www.proxcskiing.com/equipment/ski-testing-how-where-and-when-part-1/'),('ProXCskiing: Ski testing: Where and when (part 2)','https://www.proxcskiing.com/equipment/ski-testing-where-and-when-part-2/')],['parallelltest'])

FØRE=[('Kald','#16803f','Kaldere enn −8 °C. Fineste struktur, til kald og tørr snø.'),('Medium','#1f66c1','−8 til −2 °C. Fin struktur.'),('Null','#5b6f8a','−2 til +1 °C. Litt grovere, for å redusere suget fra fuktig snø.'),('Varm','#c22f29','Varmere enn +1 °C. Grov struktur, til våt snø.')]
artikkel('slip-og-fore',f'''
<p>Når en ski slipes, lager steinen et mønster av små riller i sålen. Mønsteret kalles struktur. Det bestemmer hvor mye av sålen som ligger mot snøen, og hvor lett vannet under skien slipper unna.</p>
<h2>Vannet er forskjellen på kaldt og varmt føre</h2>
<p>Under skien dannes det en tynn film av vann når skien glir. På våt snø blir det for mye av det, og skien suger seg fast. Da trengs dypere riller som leder vannet bort. På kald snø er det lite vann, og snøkrystallene er harde og skarpe. En skarp og grov struktur blir da en ulempe.</p>
<p>Et hovedtrekk er derfor: jo våtere snø, jo grovere struktur. Oversikten kobler dette til de fire temperaturkategoriene i Skiparken, med gradene appen starter med. Verkstedene setter grensene ulikt, og områdene overlapper gjerne. Spør derfor den som sliper skiene dine.</p>
<div class="føre">{''.join(f'<div style="background:{c}"><b>{n}</b><span>{t}</span></div>' for n,c,t in FØRE)}</div>
<p>Er du i tvil, er det vanligvis bedre med litt for fin struktur enn for grov, ifølge Swix. En fin slip kan gjøres grovere for dagen med et rilleverktøy, men en grov slip kan ikke gjøres finere uten å slipe på nytt.</p>
<h2>Når bør du slipe på nytt?</h2>
<ul><li><b>Nye ski:</b> fabrikkslipen er laget for å passe de fleste. En slip til ditt føre kan gi mer.</li>
<li><b>Ski som brukes jevnlig:</b> et vanlig råd er å vurdere ny slip omtrent en gang i året.</li>
<li><b>Skader:</b> riper, hakk eller en såle som er brent av for mye varme.</li></ul>
<p>Går skien godt, er det ingen grunn til å slipe bare fordi det har gått et år. På svært kald og tørr snø kan en ski som er brukt og smurt mange ganger, gå bedre enn en nyslipt, fordi strukturen er blitt rundere.</p>
<h2>Finn ut om slipen virket</h2>
<p>En ny slip er ikke automatisk bedre. Test skien mot de samme parene før og etter, og sammenlign bare tester på omtrent samme føre. Går skien fra nummer fire til nummer to i kulda flere ganger på rad, er det et godt tegn. Én enkelt test sier lite.</p>
<p>I Skiparken ligger slipene og testene på samme tidslinje. <a href="../hjelp.html#slip">Se videoen om slip og tidslinje</a>.</p>
''',[('Swix: Guide to base structuring','https://swixsport.com/eu/article/wax-manual/guide-to-base-structuring'),('ProXCskiing: Are you grinding your skis correctly? (med Oslo Sportslagers inndeling)','https://www.proxcskiing.com/equipment/are-you-grinding-your-skis-correctly-expert-advice-for-superior-glide/'),('Almqvist m.fl. (2022), Frontiers in Sports and Active Living: om friksjon mellom ski og snø','https://pmc.ncbi.nlm.nih.gov/articles/PMC8980609')])

artikkel('nar-og-hvor','''
<p>En skitest forteller hvilke ski som var best der og da. Jo mer testen ligner på rennet, jo mer er svaret verdt.</p>
<h2>Test i løypa hvis du kan</h2>
<p>Snøen i løypa kan være en annen enn på stadion. Noen steder er det kunstsnø på stadion og natursnø ellers. Tester du bare der det er lettest å komme til, kan du ende med feil par.</p>
<p>Tenk også på sola. Snøen i en sørvendt bakke kan være myk mens den fortsatt er hard på nordsiden. Prøv gjerne begge steder.</p>
<h2>Velg riktig bakke</h2>
<ul><li>Bruk to like spor. Sjekk at det ene ikke er raskere enn det andre.</li>
<li>En lang nedkjøring som går over i en flate, viser forskjellene best.</li>
<li>La skiene gli i mer enn fem sekunder etter at dere slipper.</li></ul>
<h2>Dagen før, og en siste sjekk</h2>
<p>Dagen før rennet er ofte det beste tidspunktet, helst når føret ligner på det dere venter. Da kan du sortere bort de fleste parene i ro og mak. Har du tid på renndagen, sammenligner du bare de to beste.</p>
<p>Vær litt forsiktig med å stole på den siste testen. Føret ved start kan være et annet enn det du møter midt i løypa eller mot slutten.</p>
<h2>Skriv ned føret hver gang</h2>
<p>Resultatet er lite verdt om et år hvis du ikke vet hvordan snøen var. Noter dette sammen med testen:</p>
<ul><li>lufttemperatur og snøtemperatur</li><li>natursnø eller kunstsnø, og om den er ny eller gammel</li><li>nedbør</li><li>hvordan skiene føltes, ikke bare hvem som vant</li></ul>
<p>Etter noen tester på likt føre begynner du å se et mønster. Da kan du møte til neste renn med to eller tre aktuelle par i stedet for alle sammen.</p>
''',[('ProXCskiing: Ski testing: Where and when (part 2)','https://www.proxcskiing.com/equipment/ski-testing-where-and-when-part-2/'),('ProXCskiing: Ski testing: How, where, and when (part 1)','https://www.proxcskiing.com/equipment/ski-testing-how-where-and-when-part-1/')])

side('om-oss.html','Om oss – Skiparken','Hvem som lager Skiparken, og hvordan du tar kontakt.','''
<section class="band natt" style="padding-block:clamp(36px,5vw,64px)"><div style="max-width:720px;margin-inline:auto"><h1>Om oss</h1><p class="ingress" style="margin:16px 0 0">Skiparken lages av Tommy Sørlien.</p></div></section>
<div class="band"><article class="tekst">
<p>Mange har flere par ski enn de klarer å huske. Hvilket par var det som gikk så godt på nysnøen i fjor? Når fikk de ny slip, og ble de egentlig bedre? Skiparken samler svarene på ett sted.</p>
<p>Appen er laget for langrenn, med skøyting, klassisk og staking. Den er for utøvere, og for foreldre, smørere og trenere som hjelper dem.</p>
<h2>Kontakt</h2>
<p>Har du et spørsmål, en feil å melde eller et forslag? Skriv til <a href="mailto:support@skitesting.com">support@skitesting.com</a>.</p>
</article></div>
''')
side('404.html','Fant ikke siden – Skiparken','Siden finnes ikke.','''
<section class="band"><div class="inn"><h1>Fant ikke siden</h1><p style="margin:18px 0 24px">Adressen kan være feil, eller siden kan være flyttet.<br><span lang="en">Page not found. The address may be wrong, or the page may have moved.</span></p><a class="knapp" href="index.html">Til forsiden</a></div></section>
''')
import re
p=UT/'404.html'; s=p.read_text('utf-8')  # 404 kan vises på alle adresser, så lenkene må starte fra roten
p.write_text(re.sub(r'(href|src)="(?!https?:|mailto:|#|/)', lambda m: m[0]+ROT, s),'utf-8')

import engelsk
engelsk.lag(globals())
(UT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{adresse(f)}</loc></url>\n' for par in PAR.items() for f in par)+'</urlset>\n','utf-8')
