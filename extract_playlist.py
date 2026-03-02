from youtube_transcript_api import YouTubeTranscriptApi
import json, os, urllib.request

ids = '''I3BdPaIzykQ
QImpZPahE2A
0A-1XMF7s_k
9f2iKe2sD4c
68rIRKXO3us
voHS8R0AVpQ
dMX4NnPjiDU
1rzLZ-0bauE
s6G2Yru8SAg
UJ14iCLbGL4
GF7jY1RSp1E
2UuI7f6FJgI
MFtHbpNFTJ0
XaLP6J5Vcs4
wdheet8RlTw
wAEIMzbTlAs
8ogvWrMuMLk
KL6PwVNpFYU
HcE5Z0gDX0I
UoIBKqSvd-M
Ua6kHrMa5sM
Gn0YX8XbgFk
m-qLpLpxAJA
svlFz0zJit8
LOWnhtrawC8
YCDYYAHzm80
IyUNU7D4-0Y
86VlwyVGekk
COXPITZzakY
ACW7-saEVeM
Vmmz7RCEPWA
5fJh3jwUr0M
bFz3ix-Qsus
QwwTwbs9CHs
OnNYo6awUT8
YZyZJ7D9J6U
JDBPCZV3PsQ
dBNPHSwTEf8
WHDa0dG8SnU
0jTw-R6vw0g
bkFplGYwIv4
cTdKOSVRhAE
Jo2M3S_oTEM
MOQj7OJvikY
H_00sBprHzU
ZKXUZNkgoyY
h_UaLqZV43o'''.split()

os.makedirs('data/playlist', exist_ok=True)
api = YouTubeTranscriptApi()
meta = []
for vid in ids:
    title = vid
    try:
        url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json"
        d = json.loads(urllib.request.urlopen(url, timeout=20).read().decode('utf-8','ignore'))
        title = d.get('title', vid)
    except Exception:
        pass
    item = {'id': vid, 'title': title, 'ok': False}
    for langs in (['en'], ['de'], ['en','de'], ['de','en']):
        try:
            t = api.fetch(vid, languages=langs)
            text = '\n'.join(x.text for x in t)
            with open(f'data/playlist/{vid}.txt', 'w', encoding='utf-8') as f:
                f.write(text)
            item['ok'] = True
            item['chars'] = len(text)
            break
        except Exception:
            continue
    meta.append(item)
    print(vid, 'OK' if item['ok'] else 'ERR', item.get('chars',''))

with open('data/playlist/meta.json','w',encoding='utf-8') as f:
    json.dump(meta,f,ensure_ascii=False,indent=2)
