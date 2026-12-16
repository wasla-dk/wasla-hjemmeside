# Bygger wasla.dk forsiden (index.html)
import os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from data import T
from style import S, fontlink
E = html.escape
ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
def img(i, w=700): return f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w={w}'
by = {d['id']: d for d in T}
MODE = {'order': 'Bestilling', 'shop': 'Webshop', 'book': 'Booking', 'contact': 'Kontakt'}

cards = ''.join(
    f'<a class="tc" href="skabeloner/{i}.html" style="--cb:{S[i][3]};--ct:{S[i][4]};--ca:{S[i][5]};--cat:{S[i][6]}">'
    f'<div class="tci"><img src="{img(by[i]["photos"][0],600)}" alt="" loading="lazy" width="600" height="750"></div>'
    f'<i>{MODE[by[i]["mode"]]}</i><b style="font-family:\'{S[i][1]}\'">{E(by[i]["name"])}</b><span>{E(by[i]["kind"])}</span></a>'
    for i in ['pizza','sauna','julelatte','restaurant','frisor','konditori','bil','skonhed','taco','sneaker','dyk','mode','koreskole','smykker','studie','burger','husmodel','vaskeri','hifi','gourmet'])
inds = ['Pizzeria','Frisør','Sauna','Bageri','Bilforhandler','Skønhedsklinik','Køreskole','Restaurant','Urmager','Dykkerskole','Ejendomsmægler','Kafferisteri','Tøjbutik','Cykelværksted','Lydstudie','Guldsmed']
marq = ''.join(f'<span>{x}</span><em>✦</em>' for x in inds)
fonts = fontlink(sorted({S[i][1] for i in S} | {'Instrument Serif'}))
fonts = fonts.replace('family=Instrument+Serif', 'family=Instrument+Serif:ital@0;1')

CASES = [
 ('https://sikkertrafikant.dk', 'SikkerTrafikant', 'Køreskole i Lyngby. 5,0 på Google med 103 anmeldelser.', 'Rigtig kunde', img(9518018, 800)),
 ('cases/bio.html', 'Biograf i 3D', 'Vælg sæde og se lærredet fra netop den plads, før du køber.', '3D-demo', img(7991126, 800)),
 ('cases/stadion.html', 'Stadion', 'Drej arenaen og se banen fra jeres plads.', '3D-demo', img(33920550, 800)),
 ('cases/bolig.html', 'Bolig i 3D', 'Gå rundt i boligen, før I booker fremvisning.', '3D-demo', img(280222, 800)),
 ('cases/flykrav.html', 'FlyKrav', 'Tjek på et minut, om du har krav på erstatning for et forsinket fly.', 'Eget projekt', img(12940608, 800)),
 ('https://parkai.dk', 'ParkAI', 'Tag et billede af p-skiltet, og få at vide, om du må holde der.', 'Eget projekt', img(31538377, 800)),
 ('cases/nour.html', 'Nour', 'Godnathistorier og duaer for børn med lyd.', 'Eget projekt', img(7494466, 800)),
 ('cases/nordic-glow.html', 'Nordic Glow', 'Selvlysende vejmarkering til cykelstier og skovstier.', 'Eget projekt', img(30630599, 800)),
]
caserows = ''.join(f'<a class="cc{" wide" if i in (1,2) else ""} fade" href="{u}"{" target=\"_blank\" rel=\"noopener\"" if u.startswith("http") else ""}><div class="cci zoom"><img src="{im}" alt="" loading="lazy" width="800" height="600"></div><div class="cct"><span class="ctag">{E(t)}</span><b>{E(n)}</b><span>{E(d)}</span></div><span class="ca">↗</span></a>' for i, (u, n, d, t, im) in enumerate(CASES))

out = f'''<!doctype html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Wasla – hjemmesider, Google og sociale medier til små virksomheder</title>
<meta name="description" content="Wasla er arabisk og betyder forbindelse. Vi forbinder jeres virksomhed med kunderne: hjemmeside, Google, sociale medier, bogføring og CVR. Du taler med Ali hele vejen.">
<link rel="canonical" href="https://wasla.dk/">
<meta property="og:title" content="Wasla – vi forbinder jeres virksomhed med kunderne">
<meta property="og:description" content="Hjemmeside, Google, sociale medier, bogføring og CVR. Du taler med Ali hele vejen.">
<meta property="og:url" content="https://wasla.dk/"><meta property="og:type" content="website"><meta property="og:image" content="https://wasla.dk/og-wasla.jpg"><meta property="og:locale" content="da_DK"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0e1311">
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;700;800&family=Barlow+Condensed:wght@600;700;800&display=swap" rel="stylesheet">
{fonts}
<link rel="stylesheet" href="fx.css?v=4">
<link rel="stylesheet" href="w.css?v=8">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"ProfessionalService","name":"Wasla","url":"https://wasla.dk/","logo":"https://wasla.dk/some/profilbillede.png","image":"https://wasla.dk/og-wasla.jpg","telephone":"+45 60 48 44 70","founder":{{"@type":"Person","name":"Ali"}},"areaServed":"DK","knowsLanguage":["da","ar","en","ku","tr"],"description":"Wasla hjælper små virksomheder med hjemmeside, Google, sociale medier, bogføring og CVR.","priceRange":"$$"}}</script>
</head>
<body>
<div class="pre" id="pre" aria-hidden="true"><b id="prec">0</b><span>Wasla</span></div>
<script>document.documentElement.classList.add("js");setTimeout(function(){{var p=document.getElementById("pre");if(p)p.classList.add("out")}},2600)</script>
<div class="prog" aria-hidden="true"></div>
<header class="top"><div class="wrap">
<a class="logo" href="#" aria-label="Wasla forside"><svg width="34" height="22" viewBox="0 0 34 22" aria-hidden="true"><path d="M5 16 C 11 2, 23 2, 29 16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><circle cx="5" cy="16" r="4.5" fill="currentColor"/><circle cx="29" cy="16" r="4.5" fill="var(--mint)"/></svg>Wasla</a>
<nav class="menu" aria-label="Menu"><a href="#arbejde"><i>01.</i>Eksempler</a><a href="#cases"><i>02.</i>Cases</a><a href="#ydelser"><i>03.</i>Ydelser</a><a href="#priser"><i>04.</i>Priser</a><a href="#om"><i>05.</i>Om Ali</a></nav>
<a class="pill" href="#kontakt">Book en snak</a>
</div></header>
<main>

<section class="hero dark">
<div class="hbg" aria-hidden="true"><img src="https://images.pexels.com/photos/17476619/pexels-photo-17476619.jpeg?auto=compress&cs=tinysrgb&w=1920" alt="" width="1920" height="1280" fetchpriority="high"></div>
<div class="wrap hgrid">
<div class="htxt">
<p class="eyebrow"><span class="dot"></span>Wasla er arabisk og betyder <em>forbindelse</em></p>
<h1><b>Vi forbinder</b> <span>jeres virksomhed</span> <b>med kunderne.</b></h1>
<p class="lead">I passer det, I er bedst til. Vi klarer hjemmeside, Google og sociale medier, så kunderne finder jer og vælger jer.</p>
<div class="act"><a class="btn" href="#kontakt">Book en gratis snak</a><a class="btn ghost" href="skabeloner.html">Se 32 eksempler</a><a class="btn ghost" href="#cases">Se cases</a></div>
<ul class="trust"><li>Gratis første snak</li><li>Fast pris, før vi går i gang</li><li>Svar inden for én hverdag</li></ul>
</div>
<div class="netwrap" aria-hidden="true"><canvas id="net"></canvas></div>
<div class="avail"><span>Lyngby · Hele Danmark</span><b>Tager nye kunder <i></i></b></div>
</div>
<div class="marq" aria-hidden="true"><div>{marq}{marq}</div></div>
</section>


<section class="sec pil" id="hvad">
<div class="wrap shead fade"><p class="kick">Det hele hænger sammen</p><h2>Først skal de finde jer.<br><em>Så skal de vælge jer.</em></h2><p class="mut">Mange bureauer laver én af delene. Vi tager begge, så Google, Instagram og hjemmesiden arbejder sammen i stedet for hver for sig.</p></div>
<div class="wrap pgrid">
<a class="pc fade" href="#ydelser"><img src="https://images.pexels.com/photos/15636542/pexels-photo-15636542.jpeg?auto=compress&cs=tinysrgb&w=1200" alt="" loading="lazy" width="1200" height="1500"><div><h3>Bliv fundet</h3><p>Google-profil, anmeldelser, Instagram, TikTok og Facebook. Så I er dem, folk ser først.</p><span>Google · SoMe · Anmeldelser →</span></div></a>
<a class="pc fade" href="skabeloner.html"><img src="https://images.pexels.com/photos/5763195/pexels-photo-5763195.jpeg?auto=compress&cs=tinysrgb&w=1200" alt="" loading="lazy" width="1200" height="1500"><div><h3>Bliv valgt</h3><p>En hjemmeside, der ligner jer, med booking, bestilling eller webshop. Så besøget bliver til en kunde.</p><span>Hjemmeside · Booking · Webshop →</span></div></a>
</div>
</section>

<section class="scrolly" id="saadan">
<div class="wrap sgrid">
<div class="ssteps">
<p class="kick">Sådan bliver en søgning til en kunde</p>
<div class="ss on" data-s="0"><span>01</span><h3>Kunden søger på Google</h3><p>“Frisør Valby”. Med en stærk Google-profil og en hurtig side ligger I øverst, når det tæller.</p></div>
<div class="ss" data-s="1"><span>02</span><h3>Finder en side, der ligner jer</h3><p>Ikke en skabelon, man har set hundrede gange. Jeres farver, jeres billeder, jeres stemme.</p></div>
<div class="ss" data-s="2"><span>03</span><h3>Ser priserne med det samme</h3><p>Ingen “ring for pris”. Kunden ved, hvad det koster, og stoler mere på jer.</p></div>
<div class="ss" data-s="3"><span>04</span><h3>Booker på 30 sekunder</h3><p>Dag, tid, navn. Færdig. Også klokken 23, når I har lukket.</p></div>
<div class="ss" data-s="4"><span>05</span><h3>Og I får beskeden</h3><p>SMS til kunden, besked til jer. Ingen telefon, der ringer midt i en klipning.</p></div>
</div>
<div class="sphone"><div class="ph big"><iframe id="sframe" src="skabeloner/frisor.html" title="Live eksempel: frisør" loading="lazy" tabindex="-1"></iframe>
<div class="ov ov0 on"><div class="gbar">frisør valby</div><div class="gres"><small>wasla.dk › salon-klip</small><b>Salon Klip – frisør og barber i Valby</b><span>★★★★★ 4,9 · 212 anmeldelser · Åben nu</span><em>Book online på 30 sekunder.</em></div><div class="gres dim"><b>Anden frisør</b><span>★★★☆☆ 3,4</span></div><div class="gres dim"><b>Tredje frisør</b><span>Ingen hjemmeside</span></div></div>
<div class="ov ov4"><div class="toast"><b>✓ Ny booking</b><span>Herreklip · i morgen kl. 14:00<br>Mads, 20 30 40 50</span></div></div>
</div><p class="phcap">Live side. Prøv selv: <a href="skabeloner/frisor.html">åbn frisøren</a></p></div>
</div>
</section>

<section class="sec" id="arbejde">
<div class="wrap shead fade"><p class="kick">01 · Arbejde</p><h2>32 brancher.<br><em>32 personligheder.</em></h2><p class="mut">Ingen skabelon ligner den næste. Hver side har sin egen skrift, sine egne farver og en funktion, der passer til branchen: bestilling, booking eller webshop. Træk sidelæns, og klik for at prøve.</p></div>
<div class="rail" tabindex="0" aria-label="Eksempler, rul sidelæns">{cards}<a class="tc more" href="skabeloner.html"><b>Se alle 32</b><span>→</span></a></div>
<div class="wrap railnav"><button class="rb" data-d="-1" aria-label="Forrige">←</button><button class="rb" data-d="1" aria-label="Næste">→</button></div>
</section>

<section class="sec dark" id="cases">
<div class="wrap shead fade"><p class="kick">02 · Cases</p><h2>Rigtige kunder<br><em>og egne projekter.</em></h2><p class="mut">SikkerTrafikant er en rigtig kunde. De andre er projekter og demoer, vi selv har bygget. Klik og prøv dem.</p></div>
<div class="wrap cgrid">{caserows}</div>
</section>

<section class="sec" id="ydelser">
<div class="wrap shead fade"><p class="kick">03 · Ydelser</p><h2>Alt det, der får<br><em>kunderne ind ad døren.</em></h2><p class="mut">Priserne er ekskl. moms. Ingen binding på de månedlige ydelser.</p></div>
<div class="wrap grid8">
<div class="sv big fade"><span class="sn">Hjemmeside</span><b class="sp">fra 9.495 kr.</b><p>Op til 5 sider med booking, bestilling eller webshop. Klar på cirka 14 dage, og I ejer den selv.</p><a href="skabeloner.html">Se eksempler →</a></div>
<div class="sv fade"><span class="sn">Google-profil</span><b class="sp">1.795 kr./md.</b><p>Profil, fotos og åbningstider. Vi svarer på anmeldelser og sender en rapport hver måned.</p></div>
<div class="sv fade"><span class="sn">Sociale medier</span><b class="sp">fra 795 kr./md.</b><p>Faste opslag på Facebook, Instagram og TikTok. I godkender, før noget går ud.</p><a href="some.html">Læs mere →</a></div>
<div class="sv fade"><span class="sn">Foto og video</span><b class="sp">fra 2.395 kr./md.</b><p>Fotodag hos jer, reels og korte film, der viser jer, som I er.</p></div>
<div class="sv fade"><span class="sn">AI-assistent</span><b class="sp">fra 1.195 kr./md.</b><p>Svarer jeres kunder på hjemmesiden, Messenger og WhatsApp, også om aftenen.</p></div>
<div class="sv fade"><span class="sn">Bogføring og bank</span><b class="sp">fra 2.395 kr./md.</b><p>Send bilag på WhatsApp. Banken forbindes, og momsen er klar til godkendelse.</p></div>
<div class="sv fade"><span class="sn">Anmeldelser</span><b class="sp">med i pakkerne</b><p>NFC- og QR-kort ved kassen, der sender kunden direkte til jeres Google-anmeldelse.</p></div>
<div class="sv fade"><span class="sn">Start virksomhed</span><b class="sp">fra 2.395 kr.</b><p>CVR, moms og MitID Erhverv sammen med jer. Alt står i jeres navn.</p></div>
</div>
</section>

<section class="sec" id="proces">
<div class="wrap shead fade"><p class="kick">04 · Sådan foregår det</p><h2>Fra første snak<br><em>til første kunde.</em></h2></div>
<div class="wrap steps">
<svg class="wire" viewBox="0 0 1000 40" preserveAspectRatio="none" aria-hidden="true"><path d="M10 20 C 250 -10, 350 50, 500 20 S 760 -10, 990 20" pathLength="1"/></svg>
<div class="st fade"><b>1</b><h3>Vi tager en snak</h3><p>20 minutter i telefonen eller over kaffe. Gratis, og du taler med mig, Ali.</p></div>
<div class="st fade"><b>2</b><h3>Vi bygger</h3><p>Du får et udkast på få dage. Vi retter, til du siger, at det er dig.</p></div>
<div class="st fade"><b>3</b><h3>Kunderne kommer</h3><p>Siden går live, Google er sat op, og opslagene kører. Vi holder øje for dig.</p></div>
</div>
</section>

<section class="sec dark" id="priser">
<div class="wrap shead fade"><p class="kick">04 · Priser</p><h2>Kendt pris.<br><em>Ingen overraskelser.</em></h2><p class="mut">Betal månedligt uden opstart, eller køb det hele én gang. Priserne er ekskl. moms.</p></div>
<div class="wrap"><div class="ptabs" role="tablist"><button role="tab" aria-selected="true" data-t="md">Månedligt · 0 kr. i opstart</button><button role="tab" aria-selected="false" data-t="en">Engangspris</button></div></div>
<div class="wrap plans pset on" data-t="md">
<div class="plan fade"><h3>Synlig</h3><span class="mut">Bliv fundet på Google</span><div class="pr">1.795 kr.</div><span class="mut sm">pr. måned</span><ul><li>Google-profil sat op og passet</li><li>Svar på alle anmeldelser</li><li>NFC-skilt til anmeldelser</li></ul><a class="btn ghost" href="#kontakt">Vælg Synlig</a></div>
<div class="plan hi fade"><span class="badge">Mest valgt</span><h3>Alt-i-én</h3><span class="mut">Ny side og kunder fra dag ét</span><div class="pr">3.495 kr.</div><span class="mut sm">pr. måned</span><ul><li>Ny hjemmeside med booking</li><li>Fotodag hos jer</li><li>1 opslag om ugen</li><li>Alt fra Synlig</li></ul><a class="btn" href="#kontakt">Vælg Alt-i-én</a></div>
<div class="plan fade"><h3>Vækst</h3><span class="mut">Mere synlighed</span><div class="pr">6.995 kr.</div><span class="mut sm">pr. måned</span><ul><li>2 opslag om ugen</li><li>1 video om måneden</li><li>Lokale sider til Google</li></ul><a class="btn ghost" href="#kontakt">Vælg Vækst</a></div>
<div class="plan fade"><h3>Komplet</h3><span class="mut">Vi klarer det hele</span><div class="pr">11.995 kr.</div><span class="mut sm">pr. måned</span><ul><li>Alt fra Vækst</li><li>Bogføring inkluderet</li><li>Én fast kontakt: Ali</li></ul><a class="btn ghost" href="#kontakt">Vælg Komplet</a></div>
</div>
<div class="wrap plans pset" data-t="en">
<div class="plan fade"><h3>Start Basis</h3><span class="mut">Kom lovligt i gang</span><div class="pr">2.395 kr.</div><span class="mut sm">engangsbeløb</span><ul><li>CVR-registrering sammen med jer</li><li>Moms og MitID Erhverv</li><li>Bogføringssystem sat op</li></ul><a class="btn ghost" href="#kontakt">Vælg</a></div>
<div class="plan hi fade"><span class="badge">Mest valgt</span><h3>Start Komplet</h3><span class="mut">Alt fra dag ét</span><div class="pr">7.995 kr.</div><span class="mut sm">engangsbeløb</span><ul><li>Alt fra Start Basis</li><li>Logo, domæne og firmamail</li><li>Google-profil og hjemmeside</li><li>Bank forbundet til bogføringen</li></ul><a class="btn" href="#kontakt">Vælg</a></div>
<div class="plan fade"><h3>Kun hjemmeside</h3><span class="mut">Uden binding</span><div class="pr">fra 9.495 kr.</div><span class="mut sm">engang · drift fra 245 kr./md.</span><ul><li>Op til 5 sider og 2 sprog</li><li>Booking, bestilling eller webshop</li><li>Mobilvenlig, og I ejer den</li></ul><a class="btn ghost" href="#kontakt">Vælg</a></div>
<div class="plan fade"><h3>Sociale medier</h3><span class="mut">Uden binding</span><div class="pr">fra 795 kr./md.</div><span class="mut sm">pr. måned</span><ul><li>3 opslag og 3 stories om ugen</li><li>I godkender alt</li><li>Annoncer som tilvalg</li></ul><a class="btn ghost" href="some.html">Læs mere</a></div>
</div>
<div class="wrap own fade"><div><b>I ejer det hele.</b><span>Hjemmeside, domæne, profiler, billeder og video står i jeres navn fra dag ét. Stopper I, tager I det hele med. Månedspakkerne har 12 måneders binding og derefter 1 måneds opsigelse.</span></div></div>
</section>

<section class="sec" id="tjek">
<div class="wrap tgrid">
<div class="fade"><p class="kick">Gratis tjek · 30 sekunder</p><h2>Hvor hurtig er<br><em>jeres side?</em></h2><p class="mut">Skriv jeres adresse. Vi måler hastighed, Google-venlighed og tilgængelighed med Googles eget værktøj, lige her på siden.</p>
<form id="audit" class="aform"><input id="aurl" type="text" inputmode="url" placeholder="jeresfirma.dk" required aria-label="Jeres hjemmeside"><button class="btn" type="submit">Tjek min side</button></form>
<div id="ares" class="ares" role="status" aria-live="polite"></div></div>
<div class="aicall fade"><p class="kick">AI-telefon</p><h3>Mister I opkald?</h3><p>Når I står med en kunde, tager vores AI-telefon den. Den kender jeres priser og åbningstider, booker tider og siger altid, at den er en AI. I får en besked med det samme.</p><div class="aip"><b>1.795 kr./md.</b><span>inkl. 200 minutter · chat og telefon samlet 2.395 kr./md.</span></div><a class="btn ghost" href="#kontakt">Hør hvordan</a></div>
</div>
</section>

<section class="sec" id="om">
<div class="wrap about">
<div class="fade"><p class="kick">06 · Om Ali</p><blockquote>“Jeg har selv startet virksomhed i Danmark. Jeg ved, hvor svært det er at blive fundet, når man har travlt med <em>det, man er god til</em>.”</blockquote><p class="sig">Ali · grundlægger af Wasla og kørelærer hos SikkerTrafikant i Lyngby</p></div>
<div class="nums fade">
<div><b class="cnt">32</b><span>skabeloner i hver sin stil</span></div>
<div><b class="cnt">103</b><span>anmeldelser på Google, 5,0 i snit</span></div>
<div><b class="cnt">14</b><span>dage til en færdig hjemmeside</span></div>
<div><b class="cnt">5</b><span>sprog: dansk, engelsk, arabisk, kurdisk og tyrkisk</span></div>
</div>
</div>
</section>

<section class="sec dark" id="kontakt">
<div class="wrap action">
<div class="fade"><p class="kick">07 · Kontakt</p><h2 class="huge">Lad os tage<br><em>en snak.</em></h2><p class="mut">Skriv, hvad du gerne vil have hjælp til. Jeg svarer inden for én hverdag.</p>
<div class="clinks"><a href="tel:+4560484470">Ring 60 48 44 70</a><a href="https://wa.me/4560484470" target="_blank" rel="noopener">Skriv på WhatsApp</a><a href="#kontakt" data-wchat="book">Book et møde</a></div></div>
<div class="card fade"><form id="cf"><label for="n">Navn</label><input id="n" required autocomplete="name"><label for="t">Telefon</label><input id="t" type="tel" required autocomplete="tel"><label for="b">Hvad vil du have hjælp til?</label><textarea id="b" rows="4"></textarea><button class="btn" type="submit">Send</button></form>
<div class="done" id="ok" role="status"></div><p class="sm mut">Jeg bruger kun dine oplysninger til at kontakte dig. Læs <a href="privatliv.html">privatlivspolitikken</a>.</p></div>
</div>
</section>
</main>
<footer class="foot dark"><div class="wrap">
<div class="mega" aria-hidden="true">Wasla</div>
<div class="fcols"><div><b>Wasla</b><span class="mut">Wasla er arabisk og betyder forbindelse.</span></div><div><b>Kontakt</b><a href="tel:+4560484470">60 48 44 70</a><a href="https://wa.me/4560484470" target="_blank" rel="noopener">WhatsApp</a></div><div><b>Mere</b><a href="alt.html">Priser og FAQ på flere sprog</a><a href="merch.html">Tryk og merch</a><a href="privatliv.html">Privatlivspolitik</a></div></div>
<p class="fine">© <span class="yr">2026</span> Wasla · wasla.dk · Fotos i eksemplerne er fra Pexels.</p>
</div></footer>
<script>
document.getElementById('cf').addEventListener('submit',async function(e){{e.preventDefault();var v=function(i){{return document.getElementById(i).value.trim()}};
var msg='Hej Ali, jeg hedder '+v('n')+' ('+v('t')+'). '+v('b');var fd=new URLSearchParams();fd.append('entry.1793443643','navn: '+v('n')+'\\ntelefon: '+v('t')+'\\nbesked: '+v('b')+'\\nside: '+location.href);
try{{await fetch('https://docs.google.com/forms/d/e/1FAIpQLScw_bkQncbWB_L1-tOPuCHmiWe8b0I_RMz8Nk7XDziTE82Jlw/formResponse',{{method:'POST',mode:'no-cors',body:fd}})}}catch(x){{}}
var ok=document.getElementById('ok');ok.innerHTML='Tak! Jeg ringer dig op inden for én hverdag. Vil du have svar hurtigere, så <a href="https://wa.me/4560484470?text='+encodeURIComponent(msg)+'" target="_blank" rel="noopener">send beskeden på WhatsApp</a>.';ok.classList.add('on');e.target.reset()}});
</script>
<script src="ro.js" defer></script>
<script src="w.js?v=5" defer></script>
<script src="wchat.js" defer></script>
<script src="fx.js?v=3" defer></script>
</body>
</html>
'''
open(os.path.join(ROOT, 'index.html'), 'w').write(out)
print('index.html', len(out))
