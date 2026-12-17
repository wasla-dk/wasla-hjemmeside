# Bygger lokale sider: /webdesigner-lyngby/, /webdesigner-gentofte/, /webdesigner-virum/, /webdesigner-holte/
import os, sys, html, json
sys.path.insert(0, os.path.dirname(__file__))
from data import T
from style import S, fontlink
E = html.escape
ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
def img(i, w=700): return f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w={w}'
by = {d['id']: d for d in T}
MODE = {'order': 'Bestilling', 'shop': 'Webshop', 'book': 'Booking', 'contact': 'Kontakt'}

P = [
 dict(slug='lyngby', by='Kongens Lyngby', kort='Lyngby',
  h1='Hjemmeside til virksomheder i <em>Kongens Lyngby.</em>',
  lead='Wasla holder til i Lyngby. Ali er selv kørelærer i byen, så du får en, der kender gaderne, kunderne og konkurrencen, og som kan komme forbi.',
  why=[('Vi sidder i Lyngby', 'Mød Ali på en café ved Lyngby Hovedgade eller hos dig i butikken. Du behøver ikke køre til København for at tale med dit bureau.'),
       ('En rigtig kunde fra byen', 'Køreskolen SikkerTrafikant i Lyngby har 106 anmeldelser og 5,0 på Google. Hjemmesiden, Google-profilen og opslagene laver vi.'),
       ('Kunder, der søger lokalt', 'Når folk skriver "frisør Lyngby" eller "pizza nær mig", er det Google-profilen og en hurtig mobilside, der afgør, hvem de ringer til.')],
  tpl=['frisor', 'restaurant', 'koreskole', 'konditori'],
  faq=[('Kan vi mødes i Lyngby?', 'Ja. Ali bor og arbejder i Lyngby, så et møde hos dig eller på en café i byen er det nemmeste.'),
       ('Hvor hurtigt kan vi komme op på Google i Lyngby?', 'Google-profilen kan være sat op og bekræftet på få dage. Hvor højt I ligger, afhænger af anmeldelser, billeder og hvor aktiv profilen er, og det arbejder vi med hver måned.'),
       ('Hvad hvis vi allerede har en hjemmeside?', 'Så kigger vi på den sammen. Mange sider skal bare gøres hurtigere og sættes ordentligt op til Google. Vi kan også flytte og passe den for jer.')]),
 dict(slug='gentofte', by='Gentofte og Hellerup', kort='Gentofte',
  h1='Hjemmeside til butikker og klinikker i <em>Gentofte og Hellerup.</em>',
  lead='Kunderne i Gentofte og Hellerup forventer kvalitet, også online. En side, der ser billig ud, koster kunder, før de har set jer i virkeligheden.',
  why=[('Design, der matcher butikken', 'Vi bygger ikke den samme side til alle. Hver skabelon har sin egen stil, og vi tilpasser farver, skrift og billeder til jeres forretning.'),
       ('Booking uden telefonkø', 'Klinikker og saloner kan lade kunderne booke selv, også om aftenen. I får besked med det samme.'),
       ('Kort fra Lyngby', 'Wasla sidder i nabokommunen, så vi kommer gerne forbi Gentofte Hovedgade eller Strandvejen til en snak.')],
  tpl=['skonhed', 'smykker', 'mode', 'gourmet'],
  faq=[('Kan siden være på flere sprog?', 'Ja. Op til 2 sprog er med i hjemmesiden, og Ali taler selv dansk, engelsk, arabisk, kurdisk og tyrkisk.'),
       ('Kan kunderne booke tid direkte?', 'Ja. Booking, bestilling eller webshop er med i hjemmesiden fra 9.495 kr.'),
       ('Ejer vi selv siden?', 'Ja. Hjemmeside, domæne og billeder står i jeres navn fra dag ét.')]),
 dict(slug='virum', by='Virum og Sorgenfri', kort='Virum',
  h1='Bliv fundet af kunderne i <em>Virum og Sorgenfri.</em>',
  lead='I Virum vælger folk den butik eller håndværker, de finder først på Google Maps. Det handler mindre om en stor hjemmeside og mere om en profil, der er levende og har gode anmeldelser.',
  why=[('Google Maps først', 'Vi sætter jeres Google-profil op med fotos, åbningstider og ydelser, og vi svarer på alle jeres anmeldelser.'),
       ('Flere anmeldelser', 'Et NFC- eller QR-skilt ved kassen sender kunden direkte til jeres anmeldelse. Det er med i pakkerne.'),
       ('En enkel side, der sælger', 'Mange små virksomheder har brug for én hurtig side med telefon, priser og booking. Den kan være klar på cirka 14 dage.')],
  tpl=['cykel', 'bil', 'vaskeri', 'kaffe'],
  faq=[('Hvad koster det at blive synlig på Google?', 'Pakken Synlig koster 1.795 kr. om måneden ekskl. moms. Den dækker Google-profil, svar på anmeldelser og et NFC-skilt.'),
       ('Er vi for små til en hjemmeside?', 'Nej. Til en lille virksomhed laver vi hellere én god side end ti tomme. Den vigtigste knap er "Ring" eller "Book".'),
       ('Kan I hjælpe med at starte virksomheden?', 'Ja. CVR, moms og MitID Erhverv klarer vi sammen med jer fra 2.395 kr.')]),
 dict(slug='holte', by='Holte og Rudersdal', kort='Holte',
  h1='Hjemmeside og sociale medier til virksomheder i <em>Holte.</em>',
  lead='Holte har mange familier og mange små, lokale virksomheder. Vi hjælper jer med at blive set af dem, der bor tæt på, på Google og på Facebook og Instagram.',
  why=[('Opslag, der bliver set lokalt', 'Vi laver faste opslag og stories til Facebook, Instagram og TikTok. I godkender alt, før det går ud.'),
       ('3D til ejendomsmæglere', 'Mæglere i Holte kan vise boligen i 3D på mobilen, før køberen booker fremvisning. Prøv demoen herunder.'),
       ('Én fast kontakt', 'Du ringer til Ali, ikke til en hotline. Han svarer selv inden for én hverdag.')],
  tpl=['sauna', 'kursus', 'husmodel', 'konditori'],
  faq=[('Hvad koster sociale medier?', 'Fra 795 kr. om måneden ekskl. moms for 3 opslag og 3 stories om ugen. Annoncer kan lægges oveni.'),
       ('Kan I lave 3D-fremvisning til vores boliger?', 'Ja. Se demoen på wasla.dk/cases/bolig.html. Vi bygger den på jeres egne sager.'),
       ('Er der binding?', 'Månedspakkerne har 12 måneders binding og derefter 1 måneds opsigelse. Enkelte ydelser som hjemmeside og sociale medier kan købes uden binding.')]),
]

fonts = fontlink(sorted({S[i][1] for p in P for i in p['tpl']}))
CSS = '''<style>
.top,.top .logo,.top .menu a{color:#0e1311}
.lhero{padding:150px 0 70px;background:var(--cream,#f2efe8)}
.lhero h1{font-size:clamp(38px,6vw,84px);line-height:1;letter-spacing:-.04em;margin:14px 0 22px;max-width:14em}
.lhero h1 em{font-family:'Instrument Serif',serif;font-weight:400;font-style:italic}
.lhero .lead{font-size:clamp(17px,1.6vw,21px);max-width:34em;color:#3c4440}
.lbtns{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.why{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.why div{background:#fbfaf6;border:1px solid #e3dfd5;border-radius:22px;padding:28px}
.why h3{margin:0 0 10px;font-size:21px}.why p{margin:0;color:#4a524e;line-height:1.55}
.ltpl{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.ltpl .tc{display:block;text-decoration:none}
.ltpl .tci{aspect-ratio:4/5;overflow:hidden;border-radius:18px}.ltpl .tci img{width:100%;height:100%;object-fit:cover}
.ltpl b{display:block;margin-top:10px;font-size:19px;color:inherit}.ltpl span{font-size:14px;opacity:.7}.ltpl i{font-style:normal;font-size:12px;text-transform:uppercase;letter-spacing:.08em;opacity:.6;display:block;margin-top:10px}
.lpris{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.lpris div{border:1px solid rgba(255,255,255,.15);border-radius:20px;padding:24px}.lpris b{display:block;font-size:26px;margin:8px 0}.lpris span{opacity:.75;font-size:15px}
.faq details{border-bottom:1px solid #ddd8cc;padding:18px 0}.faq summary{font-weight:700;font-size:19px;cursor:pointer}.faq p{color:#4a524e;line-height:1.6;max-width:44em}
.lother{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}.lother a{border:1px solid currentColor;border-radius:99px;padding:8px 16px;text-decoration:none;color:inherit;opacity:.8}
@media(max-width:900px){.why,.lpris{grid-template-columns:1fr}.ltpl{grid-template-columns:1fr 1fr}.lhero{padding-top:120px}}
</style>'''

def page(p):
    url = f"https://wasla.dk/webdesigner-{p['slug']}/"
    tpls = ''.join(
        f'<a class="tc" href="/skabeloner/{i}.html" style="color:inherit"><div class="tci"><img src="{img(by[i]["photos"][0],600)}" alt="{E(by[i]["kind"])}" loading="lazy" width="600" height="750"></div>'
        f'<i>{MODE[by[i]["mode"]]}</i><b style="font-family:\'{S[i][1]}\'">{E(by[i]["name"])}</b><span>{E(by[i]["kind"])}</span></a>' for i in p['tpl'])
    why = ''.join(f'<div><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in p['why'])
    faq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in p['faq'])
    other = ''.join(f'<a href="/webdesigner-{o["slug"]}/">Webdesigner i {E(o["kort"])}</a>' for o in P if o is not p)
    ld = [{"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Wasla", "url": url, "telephone": "+45 60 48 44 70",
           "areaServed": {"@type": "City", "name": p['by']}, "description": f"Hjemmesider, Google-profil og sociale medier til virksomheder i {p['by']}.",
           "image": "https://wasla.dk/og-wasla.jpg", "priceRange": "fra 795 kr./md."},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]}]
    title = f"Webdesigner i {p['kort']} – hjemmeside, Google og SoMe | Wasla"
    desc = f"Hjemmeside, Google-profil og sociale medier til virksomheder i {p['by']}. Faste priser, I ejer det hele, og Ali svarer selv. Ring 60 48 44 70."
    return f'''<!doctype html>
<html lang="da">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:image" content="https://wasla.dk/og-wasla.jpg"><meta property="og:locale" content="da_DK">
<meta name="theme-color" content="#0e1311">
<link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;700;800&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
{fonts}
<link rel="stylesheet" href="/w.css?v=10">
{CSS}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="logo" href="/" aria-label="Wasla forside"><svg width="34" height="22" viewBox="0 0 34 22" aria-hidden="true"><path d="M5 16 C 11 2, 23 2, 29 16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><circle cx="5" cy="16" r="4.5" fill="currentColor"/><circle cx="29" cy="16" r="4.5" fill="var(--mint)"/></svg>Wasla</a>
<nav class="menu" aria-label="Menu"><a href="/skabeloner.html">Eksempler</a><a href="/#cases">Cases</a><a href="/#priser">Priser</a><a href="#kontakt">Kontakt</a></nav>
<a class="pill" href="#kontakt">Book en snak</a>
</div></header>
<main>
<section class="lhero"><div class="wrap">
<p class="kick">Webdesigner i {E(p['by'])}</p>
<h1>{p['h1']}</h1>
<p class="lead">{E(p['lead'])}</p>
<div class="lbtns"><a class="btn" href="tel:+4560484470">Ring 60 48 44 70</a><a class="btn ghost" href="#eksempler">Se eksempler</a></div>
</div></section>

<section class="sec"><div class="wrap shead"><p class="kick">Hvorfor Wasla</p><h2>Lokalt, personligt<br><em>og med faste priser.</em></h2></div>
<div class="wrap why">{why}</div></section>

<section class="sec" id="eksempler"><div class="wrap shead"><p class="kick">Eksempler</p><h2>Skabeloner, der passer<br><em>til {E(p['kort'])}.</em></h2><p class="mut">Klik og prøv dem på mobilen. Alle 32 skabeloner ligger på <a href="/skabeloner.html">wasla.dk/skabeloner</a>.</p></div>
<div class="wrap ltpl">{tpls}</div></section>

<section class="sec dark"><div class="wrap shead"><p class="kick">Priser</p><h2>Prisen står her.<br><em>Ekskl. moms.</em></h2></div>
<div class="wrap lpris">
<div><span>Hjemmeside</span><b>fra 9.495 kr.</b><span>engang · drift fra 245 kr./md.</span></div>
<div><span>Synlig på Google</span><b>1.795 kr./md.</b><span>profil, anmeldelser og NFC-skilt</span></div>
<div><span>Alt-i-én</span><b>3.495 kr./md.</b><span>ny side, fotodag og 1 opslag om ugen</span></div>
<div><span>Sociale medier</span><b>fra 795 kr./md.</b><span>3 opslag og 3 stories om ugen</span></div>
</div>
<div class="wrap"><p class="mut" style="margin-top:20px">Månedspakkerne har 12 måneders binding og derefter 1 måneds opsigelse. Se alle pakker på <a href="/#priser">forsiden</a>.</p></div></section>

<section class="sec"><div class="wrap shead"><p class="kick">Spørgsmål</p><h2>Det bliver vi<br><em>tit spurgt om.</em></h2></div>
<div class="wrap faq">{faq}</div></section>

<section class="sec dark" id="kontakt">
<div class="wrap action">
<div><p class="kick">Kontakt</p><h2 class="huge">Lad os tage<br><em>en snak.</em></h2><p class="mut">Skriv, hvad du gerne vil have hjælp til. Ali svarer inden for én hverdag.</p>
<div class="clinks"><a href="tel:+4560484470">Ring 60 48 44 70</a><a href="https://wa.me/4560484470" target="_blank" rel="noopener">Skriv på WhatsApp</a></div></div>
<div class="card"><form id="cf"><label for="n">Navn</label><input id="n" required autocomplete="name"><label for="t">Telefon</label><input id="t" type="tel" required autocomplete="tel"><label for="b">Hvad vil du have hjælp til?</label><textarea id="b" rows="4"></textarea><button class="btn" type="submit">Send</button></form>
<div class="done" id="ok" role="status"></div><p class="sm mut">Jeg bruger kun dine oplysninger til at kontakte dig. Læs <a href="/privatliv.html">privatlivspolitikken</a>.</p></div>
</div>
</section>
</main>
<footer class="foot dark"><div class="wrap">
<div class="fcols"><div><b>Wasla</b><span class="mut">Wasla er arabisk og betyder forbindelse.</span></div><div><b>Kontakt</b><a href="tel:+4560484470">60 48 44 70</a><a href="https://wa.me/4560484470" target="_blank" rel="noopener">WhatsApp</a></div><div><b>Mere</b><a href="/">Forsiden</a><a href="/skabeloner.html">Alle skabeloner</a><a href="/privatliv.html">Privatlivspolitik</a></div></div>
<div class="lother">{other}</div>
<p class="fine">© 2026 Wasla · wasla.dk · Fotos i eksemplerne er fra Pexels.</p>
</div></footer>
<script>
document.getElementById('cf').addEventListener('submit',async function(e){{e.preventDefault();var v=function(i){{return document.getElementById(i).value.trim()}};
var msg='Hej Ali, jeg hedder '+v('n')+' ('+v('t')+'). '+v('b');var fd=new URLSearchParams();fd.append('entry.1793443643','navn: '+v('n')+'\\ntelefon: '+v('t')+'\\nbesked: '+v('b')+'\\nside: '+location.href);
try{{await fetch('https://docs.google.com/forms/d/e/1FAIpQLScw_bkQncbWB_L1-tOPuCHmiWe8b0I_RMz8Nk7XDziTE82Jlw/formResponse',{{method:'POST',mode:'no-cors',body:fd}})}}catch(x){{}}
var ok=document.getElementById('ok');ok.innerHTML='Tak! Ali ringer dig op inden for én hverdag. Vil du have svar hurtigere, så <a href="https://wa.me/4560484470?text='+encodeURIComponent(msg)+'" target="_blank" rel="noopener">send beskeden på WhatsApp</a>.';ok.classList.add('on');e.target.reset()}});
</script>
<script src="/wchat.js" defer></script>
</body>
</html>
'''

for p in P:
    d = os.path.join(ROOT, f"webdesigner-{p['slug']}")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page(p))
print('ok', len(P))
