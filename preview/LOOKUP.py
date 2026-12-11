"""Find a selected record using only the adjacent delivery manifest."""
from pathlib import Path
import json,sys
root=Path(__file__).resolve().parent
rows=json.loads((root/'MANIFEST.json').read_text(encoding='utf-8'))['records']
query=' '.join(sys.argv[1:]).casefold()
if not query:raise SystemExit('Usage: python LOOKUP.py <key, source ID, or unique substring>')
hits=[r for r in rows if any(query in str(r[k]).casefold() for k in ('key','source_id','source_alias'))]
if not hits:raise SystemExit('No selected record found. Full sessions and private index are outside this package.')
for r in hits:
 print(r['source_id']+'\n  '+r['key']+'\n  '+r['viewer_file']+'\n  '+r['delivered_file'])
