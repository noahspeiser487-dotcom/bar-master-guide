import json, re, pathlib

meta = json.loads(pathlib.Path('data/playlist/meta.json').read_text(encoding='utf-8'))
out = []
out.append('# BAR Mega Guide (Playlist Extraction)\n')
out.append('Automatisch aus Playlist-Transkripten extrahiert. Fokus auf Tipps, Regeln und Strategien.\n')

kw = re.compile(r"\b(should|always|never|dont|don't|important|tip|you want to|make sure|priority|best|avoid|focus|build|reclaim|expand|scout|front|air|navy|eco|energy|metal|commander|factory|radar|jammer|dgun|t2|transition)\b", re.I)

for m in meta:
    vid = m['id']
    out.append(f"\n## {m['title']}\n")
    out.append(f"Link: https://www.youtube.com/watch?v={vid}\n")
    p = pathlib.Path(f'data/playlist/{vid}.txt')
    if not p.exists():
        out.append('- Kein Transcript verfügbar (Auto-Untertitel evtl. deaktiviert/gesperrt).\n')
        continue
    text = p.read_text(encoding='utf-8', errors='ignore')
    text = text.replace('\r',' ')
    # rough sentence split
    sents = re.split(r'(?<=[.!?])\s+|\n+', text)
    tips = []
    for s in sents:
        ss = ' '.join(s.split())
        if len(ss) < 55 or len(ss) > 240:
            continue
        if kw.search(ss):
            tips.append(ss)
    # dedupe
    uniq = []
    seen = set()
    for t in tips:
        k = re.sub(r'[^a-z0-9 ]','',t.lower())[:140]
        if k in seen:
            continue
        seen.add(k)
        uniq.append(t)
    if not uniq:
        out.append('- Keine klaren Tipp-Sätze automatisch extrahiert.\n')
        continue
    for t in uniq[:18]:
        out.append(f'- {t}\n')

pathlib.Path('mega-guide.md').write_text('\n'.join(out), encoding='utf-8')
print('written mega-guide.md')
