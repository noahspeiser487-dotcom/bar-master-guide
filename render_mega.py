import pathlib, html, re
md = pathlib.Path('mega-guide.md').read_text(encoding='utf-8')
lines = md.splitlines()
parts = ['<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BAR Mega Guide</title><link rel="stylesheet" href="./styles.css"></head><body><main class="layout" style="grid-template-columns:1fr;max-width:1000px"><section class="content">']
parts.append('<section class="panel"><a href="./index.html">← Zurück zur Startseite</a><h1>BAR Mega Guide – Playlist Extraktion</h1><p>Alle automatisiert extrahierten Tipps/Strategien aus der Playlist.</p></section>')
open_ul=False
for ln in lines:
    if ln.startswith('# '):
        continue
    if ln.startswith('## '):
        if open_ul:
            parts.append('</ul>');open_ul=False
        parts.append(f"<section class='panel'><h2>{html.escape(ln[3:])}</h2>")
    elif ln.startswith('Link: '):
        url=ln[6:].strip();parts.append(f"<p><a href='{html.escape(url)}' target='_blank' rel='noopener'>{html.escape(url)}</a></p><ul>");open_ul=True
    elif ln.startswith('- '):
        if not open_ul:
            parts.append('<ul>');open_ul=True
        parts.append(f"<li>{html.escape(ln[2:])}</li>")
    elif ln.strip()=='' and open_ul:
        pass

if open_ul: parts.append('</ul>')
parts.append('</section></section></main></body></html>')
pathlib.Path('mega-guide.html').write_text('\n'.join(parts),encoding='utf-8')
print('written mega-guide.html')
