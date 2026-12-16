#!/usr/bin/env python3
"""Bygger Waslas skabeloner i den rolige stil fra data.py. Kør fra repo-roden: python3 tools/ro/build.py"""
import json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import T

E = html.escape
def img(i, w=1400):
    return f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w={w}'
def kr(n):
    return f'{n:,}'.replace(',', '.') + ' kr.'
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;700&display=swap" rel="stylesheet">'

def page(d):
    m = d['mode']
    ph = d['photos']
    pid = d['id']
    url = f'https://wasla.dk/skabeloner/{pid}.html'
    title = f"{d['name']} – {d['kind'].lower()} i {d['town']} · Skabelon fra Wasla"
    desc = d['lead']
    sec_title = {'order': 'Menu', 'shop': 'Udvalg', 'book': 'Priser', 'contact': 'Priser'}[m]
    if pid in ('husmodel',): sec_title = 'Boligen'
    if pid == 'bil': sec_title = 'Biler på lager'
    if pid == 'nybyggeri': sec_title = 'Grunde og huse'
    act_id = {'order': 'bestil', 'shop': 'bestil', 'book': 'book', 'contact': 'kontakt'}[m]
    tel = d['phone'].replace(' ', '')
    # price list
    rows = []
    for g, items in d['groups']:
        rows.append(f'<div class="grp">{E(g)}</div>')
        for n, desc_, p in items:
            price = '' if p == 0 else (kr(p))
            add = '<button class="add" type="button">Tilføj</button>' if m in ('order', 'shop') else ''
            rows.append(f'<div class="row" data-n="{E(n)}" data-p="{p}"><b>{E(n)}</b><span class="p">{price}</span><span class="d">{E(desc_)}</span>{add}</div>')
    # action
    if m in ('order', 'shop'):
        pick = '<label for="otime">Hvornår?</label><select id="otime"></select>' if m == 'order' else '<label for="oaddr">Leveringsadresse</label><input id="oaddr" required autocomplete="street-address">'
        fee = d.get('fee')
        feeline = (f'Levering {kr(fee)}' + (f', gratis over {kr(d["freeFrom"])}' if d.get('freeFrom') else '') + '.') if fee else ('Fri fragt.' if m == 'shop' else 'Hent selv i butikken.')
        intro = 'Læg det i kurven, vælg tidspunkt, og betal, når du henter.' if m == 'order' else 'Læg varerne i kurven, og skriv, hvor de skal sendes hen.'
        action = f'''<div><h2>{'Bestil' if m=='order' else 'Din kurv'}</h2><p class="mut mt">{intro} {feeline}</p><p class="mut">Spørgsmål? Ring på <a href="tel:+45{tel}">{E(d['phone'])}</a>.</p></div>
<div class="card"><ul class="basket" id="basket"></ul><div class="total" id="total"></div>
<form id="orderform"><label for="oname">Navn</label><input id="oname" required autocomplete="name"><label for="ophone">Telefon</label><input id="ophone" type="tel" required autocomplete="tel">{pick}<button class="btn mt" type="submit" style="width:100%">{'Send bestilling' if m=='order' else 'Gå til betaling'}</button></form><div class="done" id="odone" role="status"></div></div>'''
    elif m == 'book':
        opts = ''.join(f'<option>{E(s)}</option>' for s in d.get('services', []))
        action = f'''<div><h2>{E(d['cta'])}</h2><p class="mut mt">Vælg dag og tid. Du får en sms med bekræftelsen, og du kan altid flytte tiden.</p><p class="mut">Hellere ringe? <a href="tel:+45{tel}">{E(d['phone'])}</a></p></div>
<div class="card"><form id="bookform"><label for="bserv">Hvad vil du booke?</label><select id="bserv">{opts}</select><label>Dag</label><div class="chips" id="bdays"></div><label>Tid</label><div class="chips" id="btimes"></div><label for="bname">Navn</label><input id="bname" required autocomplete="name"><label for="bphone">Telefon</label><input id="bphone" type="tel" required autocomplete="tel"><button class="btn mt" type="submit" style="width:100%">{E(d['cta'])}</button></form><div class="done" id="bdone" role="status"></div></div>'''
    else:
        action = f'''<div><h2>{E(d['cta'])}</h2><p class="mut mt">Skriv et par linjer, så ringer vi dig op inden for én hverdag.</p><p class="mut">Eller ring direkte på <a href="tel:+45{tel}">{E(d['phone'])}</a>.</p></div>
<div class="card"><form id="contactform"><label for="cname">Navn</label><input id="cname" required autocomplete="name"><label for="cphone">Telefon</label><input id="cphone" type="tel" required autocomplete="tel"><label for="cmsg">{E(d.get('ctype','Hvad drejer det sig om?'))}</label><textarea id="cmsg" rows="4"></textarea><button class="btn mt" type="submit" style="width:100%">Send</button></form><div class="done" id="cdone" role="status"></div></div>'''
    facts = ''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in d['facts'])
    hours = ''.join(f'<dt>{E(a)}</dt><dd>{E(b)}</dd>' for a, b in d['hours'])
    p2 = ph[2] if ph[2] not in (ph[0], ph[1]) else None
    pair = f'<div class="photo"><img src="{img(ph[1],1400)}" alt="" loading="lazy" width="1400" height="933"></div>' + (f'<div class="photo"><img src="{img(p2,900)}" alt="" loading="lazy" width="900" height="1125"></div>' if p2 else '')
    pairstyle = '' if p2 else ' style="grid-template-columns:1fr"'
    data = {k: d[k] for k in ('open',) if k in d}
    for k in ('closed', 'step', 'fee', 'freeFrom'):
        if k in d: data[k] = d[k]
    mini = f'<div class="minibar" id="minibar"><a class="btn" href="#{act_id}">Kurv · <span id="minicount"></span></a></div>' if m in ('order', 'shop') else ''
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": d['name'], "description": desc, "telephone": "+45 " + d['phone'], "address": d['addr'], "image": img(ph[0], 1200)}
    return f'''<!doctype html>
<html lang="da">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{E(d['name'])} – {E(d['h1'])}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{img(ph[0],1200)}"><meta property="og:url" content="{url}">
<meta name="theme-color" content="#f6f3ee">
{FONT}
<link rel="stylesheet" href="../ro.css">
<style>:root{{--ac:{d['ac']}}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="#">{E(d['name'])}</a><nav class="menu" aria-label="Menu"><a href="#priser">{sec_title}</a><a href="#om">Om os</a><a href="#{act_id}">{E(d['cta'])}</a></nav><a class="tel" href="tel:+45{tel}">{E(d['phone'])}</a></div></header>
<main>
<section class="hero"><div class="wrap">
<div><div class="kick">{E(d['kind'])} · {E(d['town'])}</div><h1>{E(d['h1'])}</h1><p class="lead">{E(d['lead'])}</p>
<div class="act"><a class="btn" href="#{act_id}">{E(d['cta'])}</a><a class="link" href="#priser">Se {sec_title.lower()}</a></div></div>
<div class="photo"><img src="{img(ph[0],1200)}" alt="{E(d['kind'])} hos {E(d['name'])}" width="1200" height="1500" fetchpriority="high"></div>
</div><div class="wrap"><div class="facts">{facts}</div></div></section>

<section class="sec" id="priser"><div class="wrap">
<div class="head fade"><h2>{sec_title}</h2><p>{'Priserne er inkl. moms.' if pid not in ('husmodel',) else 'Plantegning og salgsopstilling sendes på mail efter fremvisningen.'}</p></div>
<div class="list fade">{''.join(rows)}</div>
</div></section>

<section class="sec" style="padding-top:0;border:0"><div class="wrap fade"><div class="pair"{pairstyle}>{pair}</div><p class="cap">{E(d['cap'])}</p></div></section>

<section class="sec" id="om"><div class="wrap about fade">
<div><h2 style="margin-bottom:22px">Om os</h2><p class="note">{E(d['note'])}</p><p class="sig">– {E(d['owner'])}</p></div>
<div class="info"><h3 style="margin-bottom:14px">Åbningstider</h3><dl>{hours}</dl><h3 style="margin:28px 0 10px">Find os</h3><p class="mut">{E(d['addr'])}<br><a href="tel:+45{tel}">{E(d['phone'])}</a></p></div>
</div></section>

<section class="sec" id="{act_id}"><div class="wrap action fade">{action}</div></section>
</main>
<footer class="foot"><div class="wrap"><div><b>{E(d['name'])}</b><span class="mut">{E(d['kind'])}<br>{E(d['addr'])}</span></div><div><b>Kontakt</b><a href="tel:+45{tel}">{E(d['phone'])}</a></div><div><b>Åbent</b><span class="mut">{E(d['hours'][0][0])} {E(d['hours'][0][1])}</span></div>
<p class="fine">{E(d['name'])} er en fiktiv virksomhed og en skabelon lavet af Wasla. Navne, priser og tider er eksempler. Fotos fra Pexels. <a href="https://wasla.dk/skabeloner.html">Se alle skabeloner</a></p></div></footer>
{mini}
<a class="wtag" href="https://wasla.dk/#kontakt"><b>Eksempel fra Wasla</b> <span>· få din egen side →</span></a>
<script>window.D={json.dumps(data)}</script>
<script src="../ro.js" defer></script>
</body>
</html>
'''

if __name__ == '__main__':
    root = os.path.join(os.path.dirname(__file__), '..', '..')
    for d in T:
        open(os.path.join(root, 'skabeloner', d['id'] + '.html'), 'w').write(page(d))
    json.dump([{k: d[k] for k in ('id', 'name', 'kind', 'town', 'h1', 'photos', 'ac', 'mode')} for d in T], open(os.path.join(root, 'tools', 'ro', 'index.json'), 'w'), ensure_ascii=False)
    print(len(T), 'sider bygget')

CATS = [('Mad og drikke', ['restaurant','pizza','burger','taco','konditori','kaffe','julelatte','jul','gourmet','sodavand']),
        ('Booking og service', ['frisor','skonhed','sauna','vaskeri','skraedder','smykker','ur','cykel','dyk','koreskole','kursus']),
        ('Butikker', ['hifi','mobler','mode','sneaker','parfume']),
        ('Bolig, biler og andet', ['husmodel','nybyggeri','bil','fodbold','studie','bureau'])]

def overview():
    by = {d['id']: d for d in T}
    sec = []
    for c, ids in CATS:
        cards = ''.join(f'<a href="skabeloner/{i}.html"><div class="photo"><img src="{img(by[i]["photos"][0],700)}" alt="" loading="lazy" width="700" height="525"></div><b>{E(by[i]["name"])}</b><span>{E(by[i]["kind"])}</span></a>' for i in ids)
        sec.append(f'<h2 class="cat fade">{c}</h2><div class="cards fade">{cards}</div>')
    return f'''<!doctype html>
<html lang="da">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Eksempler på hjemmesider til små virksomheder · Wasla</title>
<meta name="description" content="{len(T)} eksempler på hjemmesider til restauranter, frisører, butikker, håndværkere og mange flere. Med booking, bestilling og webshop.">
<link rel="canonical" href="https://wasla.dk/skabeloner.html">
<meta property="og:title" content="{len(T)} eksempler på hjemmesider · Wasla"><meta property="og:image" content="https://wasla.dk/og-wasla.jpg">
<meta name="theme-color" content="#f6f3ee">
{FONT}
<link rel="stylesheet" href="ro.css">
<style>:root{{--ac:#24574a}}.cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:28px 20px}}.cards a{{text-decoration:none}}.cards .photo{{aspect-ratio:4/3;margin-bottom:10px}}.cards b{{font-weight:500;display:block}}.cards span{{font-size:14px;color:var(--mut)}}.cards a:hover b{{text-decoration:underline}}
@media(max-width:960px){{.cards{{grid-template-columns:repeat(3,1fr)}}}}@media(max-width:640px){{.cards{{grid-template-columns:1fr 1fr;gap:20px 12px}}}}.cat{{font-size:24px;margin:64px 0 20px}}.cat:first-of-type{{margin-top:0}}</style>
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="index.html">Wasla</a><nav class="menu" aria-label="Menu"><a href="index.html#ydelser">Ydelser</a><a href="index.html#priser">Priser</a><a href="index.html#kontakt">Kontakt</a></nav><a class="tel" href="tel:+4560484470">60 48 44 70</a></div></header>
<main>
<section class="hero" style="padding-bottom:0"><div class="wrap" style="display:block;max-width:var(--max)">
<div class="kick">Eksempler</div><h1 style="max-width:16em">{len(T)} hjemmesider til forskellige brancher.</h1>
<p class="lead">Alle eksempler har en funktion, der passer til branchen: bordbooking, bestilling, webshop eller tidsbestilling. Vi tilpasser siden med jeres navn, billeder og priser.</p>
<div class="act"><a class="btn" href="index.html#kontakt">Få en side som denne</a><a class="link" href="index.html#priser">Se priser</a></div></div></section>
<section class="sec" style="border:0"><div class="wrap">{''.join(sec)}</div></section>
<section class="sec"><div class="wrap action fade"><div><h2>Klar på cirka 14 dage</h2><p class="mut mt">En hjemmeside som disse koster fra 9.495 kr. ekskl. moms. Du ejer den selv, og der er ingen binding.</p></div><div class="card"><p style="margin:0 0 14px">Ring eller skriv til Ali, så finder vi det eksempel, der passer til jer.</p><a class="btn" href="tel:+4560484470" style="width:100%">Ring 60 48 44 70</a><p class="mt" style="margin-bottom:0"><a class="link" href="https://wa.me/4560484470" target="_blank" rel="noopener">Skriv på WhatsApp</a></p></div></div></section>
</main>
<footer class="foot"><div class="wrap"><div><b>Wasla</b><span class="mut">Hjemmeside, Google og sociale medier til små virksomheder.</span></div><div><b>Kontakt</b><a href="tel:+4560484470">60 48 44 70</a></div><div><b>Mere</b><a href="index.html">Forside</a></div><p class="fine">Virksomhederne i eksemplerne er fiktive. Fotos fra Pexels.</p></div></footer>
<script src="ro.js" defer></script>
</body>
</html>
'''

if __name__ == '__main__':
    open(os.path.join(os.path.dirname(__file__), '..', '..', 'skabeloner.html'), 'w').write(overview())
    print('skabeloner.html bygget')
