import re
import urllib.request

u = "https://www.youtube.com/playlist?list=PLuMFASJQTPeKtdHXHjZoEbQd_RGnZJRbp"
html = urllib.request.urlopen(u, timeout=30).read().decode("utf-8", "ignore")
ids = []
for m in re.finditer(r'"videoId":"([a-zA-Z0-9_-]{11})"', html):
    v = m.group(1)
    if v not in ids:
        ids.append(v)
print("\n".join(ids))
print("COUNT", len(ids))
