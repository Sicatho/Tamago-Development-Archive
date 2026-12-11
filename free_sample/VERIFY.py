from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent
m=json.loads((P/'MANIFEST.json').read_text(encoding='utf8'))
seen={}
for f in m['packet_files']:
 b=(P/f['path']).read_bytes()
 assert len(b)==f['size_bytes'] and hashlib.sha256(b).hexdigest()==f['sha256'],f['path']
 d=json.loads(b)
 for r in d['records']:
  raw=r['payload_text'].encode('utf8');h=hashlib.sha256(raw).hexdigest()
  assert len(raw)==r['payload_utf8_bytes'] and h==r['delivered_payload_sha256'],r['source_id']
  seen[r['source_id']]=h
assert seen==m['source_payloads'] and len(seen)==m['distinct_source_records']
print('PASS: '+str(len(m['packet_files']))+' packets; '+str(len(seen))+' distinct complete selected records.')
