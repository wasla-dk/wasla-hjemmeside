# Køres efter generatorerne. Tilføjer favicon, config.js, site.js og leads.js på Waslas egne sider.
# Idempotent: kan køres igen og igen.
import os, re, glob
ROOT = os.path.join(os.path.dirname(__file__), '..')
os.chdir(ROOT)
SKIP = re.compile(r'^(skabeloner/|nour/|_includes/|node_modules/)')
V = {"site": 4, 'leads': 2, 'config': 3, 'wchat': 3, 'w.js': 7, 'w.css': 11}
FAV = '<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
CFG = f'<script src="/config.js?v={V["config"]}"></script>'
pages = sorted(set(glob.glob('*.html') + glob.glob('*/*.html') + glob.glob('*/index.html')))
pages = [f for f in pages if not re.match(r'google[0-9a-f]+\.html$', os.path.basename(f))]
changed = []
for f in pages:
    if SKIP.match(f): continue
    s = o = open(f).read()
    head_file = f
    if f == 'alt.html':  # Jekyll: <head> ligger i _includes/p1.html
        hs = open('_includes/p1.html').read(); h0 = hs
        if 'favicon.svg' not in hs: hs = hs.replace('</head>', FAV + '\n</head>', 1)
        if '/config.js' not in hs: hs = hs.replace('</head>', CFG + '\n</head>', 1)
        if hs != h0: open('_includes/p1.html', 'w').write(hs); changed.append('_includes/p1.html')
    elif '</head>' in s:
        if 'favicon.svg' not in s: s = s.replace('</head>', FAV + '\n</head>', 1)
        if '/config.js' not in s: s = s.replace('</head>', CFG + '\n</head>', 1)
    # versioner
    s = re.sub(r'(["\'/])w\.js(\?v=\d+)?(["\'])', lambda m: f'{m.group(1)}w.js?v={V["w.js"]}{m.group(3)}', s)
    s = re.sub(r'(["\'/])w\.css(\?v=\d+)?(["\'])', lambda m: f'{m.group(1)}w.css?v={V["w.css"]}{m.group(3)}', s)
    s = re.sub(r'(["\'/])wchat\.js(\?v=\d+)?(["\'])', lambda m: f'{m.group(1)}wchat.js?v={V["wchat"]}{m.group(3)}', s)
    s = re.sub(r'/config\.js\?v=\d+', f'/config.js?v={V["config"]}', s)
    s = re.sub(r'<script src="/site\.js\?v=\d+" defer></script>\n?', '', s)
    s = re.sub(r'<script src="/leads\.js\?v=\d+" defer></script>\n?', '', s)
    tail = ''
    if 'id="cf"' in s or 'wchat.js' in s: tail += f'<script src="/leads.js?v={V["leads"]}" defer></script>\n'
    tail += f'<script src="/site.js?v={V["site"]}" defer></script>\n'
    if '</body>' in s: s = s.replace('</body>', tail + '</body>', 1)
    else: s = s.rstrip('\n') + '\n' + tail
    if s != o: open(f, 'w').write(s); changed.append(f)
print(len(changed), 'filer opdateret')

# Egne billeder (media/px) i stedet for Pexels, hvis de er hentet
import subprocess, sys as _s
subprocess.run([_s.executable, os.path.join("tools", "px.py"), "rewrite"])
