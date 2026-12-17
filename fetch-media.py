from pathlib import Path
from urllib.request import urlopen,Request
import json,posixpath
r=Path(__file__).parent
s=json.loads((r/'sources.json').read_text())
for a in s['assets']:
 p=r/'assets'/a['file'];p.parent.mkdir(exist_ok=True)
 if not p.exists():
  try:
   with urlopen(Request(a['url'],headers={'User-Agent':'Mozilla/5.0'}),timeout=30) as f:p.write_bytes(f.read())
  except Exception as e:print('Kunde inte hämta',a['file'],e);continue
 for html in r.rglob('*.html'):
  rel=posixpath.relpath('assets/'+a['file'],html.parent.relative_to(r).as_posix())
  t=html.read_text().replace(a['url'].replace('&','&amp;'),rel).replace(a['url'],rel);html.write_text(t)
print('Mediahantering klar. Kontrollera eventuella fel ovan.')
