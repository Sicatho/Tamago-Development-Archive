"""Read-only offline checks for this selected record package. Never executes records."""
from pathlib import Path
import sys, json, hashlib, re, collections
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
ROOT=Path(__file__).resolve().parent

def sha(b): return hashlib.sha256(b).hexdigest()
def within(rel):
    p=(ROOT/rel).resolve()
    if not p.is_relative_to(ROOT):raise ValueError('Path escapes package: '+rel)
    if not p.is_file():raise ValueError('Missing package file: '+rel)
    return p

def validate(content_only=False):
    m=json.loads(within('MANIFEST.json').read_text(encoding='utf-8'))
    records=m['records'];ids=[r['source_id'] for r in records];keys=[r['key'] for r in records]
    assert len(records)==43 and len(set(ids))==43 and len(set(keys))==43,'Record count/ID collision'
    by={r['key']:r for r in records}
    for r in records:
        b=within(r['delivered_file']).read_bytes()
        assert len(b)==r['delivered_bytes'] and sha(b)==r['delivered_sha256'],'Delivered record hash: '+r['key']
        within(r['viewer_file'])
        if r['delivered_file'].endswith('.json'):json.loads(b)
        if r['delivered_file'].endswith('.xml'):ET.fromstring(b)
        assert not r['truncated']
    def obj(key):return json.loads(within(by[key]['delivered_file']).read_text(encoding='utf-8'))
    tests={}
    for key,n,f,s in [('focused-junit',30,0,0),('regression-junit',150,3,1)]:
        x=ET.fromstring(within(by[key]['delivered_file']).read_bytes());cases=x.findall('.//testcase')
        result={'cases':len(cases),'failures':sum(c.find('failure') is not None for c in cases),'errors':sum(c.find('error') is not None for c in cases),'skipped':sum(c.find('skipped') is not None for c in cases)}
        assert result=={'cases':n,'failures':f,'errors':0,'skipped':s},key
        tests[key]=result
    results=obj('rerun-results')['records'];assert len(results)==80
    arm_counts=dict(collections.Counter(r['arm'] for r in results))
    assert sorted(arm_counts.values())==[20,20,20,20]
    spans={}
    sig=lambda c:(c['name'],c['arguments_json'])
    for arm,expected in [('l',12),('v1',52)]:
        a=obj('f203-'+arm+'-response')['tool_calls'];b=obj('f203-'+arm+'-loop')['tool_calls']
        hits=[i for i in range(len(b)-len(a)+1) if [sig(t) for t in b[i:i+len(a)]]==[sig(t) for t in a]]
        assert len(a)==18 and hits==[expected],arm
        assert all(t['outcome']['ok'] is True for t in b[expected:expected+18]),arm
        spans[arm]=[expected+1,expected+18]
    uses={};receipts={};message_ids=[]
    for r in records:
        if r['kind']!='selected-message':continue
        x=obj(r['key']);assert r['source_id']=='claude:'+x['uuid'];message_ids.append(x['uuid'])
        c=x.get('message',{}).get('content',[])
        if isinstance(c,list):
            for block in c:
                if not isinstance(block,dict):continue
                assert block.get('type') not in ('thinking','reasoning')
                if block.get('type')=='tool_use':uses[block['id']]=r['source_id']
                elif block.get('type')=='tool_result':receipts[block['tool_use_id']]=r['source_id']
    assert len(message_ids)==8 and len(uses)==3 and set(uses)==set(receipts)
    user=obj('message-ee790033-6d85-4e3d-a383-05e3d2796b7b')['message']['content']
    assert isinstance(user,str) and len(user)==1617,'Full selected initial message length'
    content=obj('message-6be02d1b-e030-4888-a220-b6abdc99837c')['message']['content']
    receipt=next(b['content'] for b in content if b.get('type')=='tool_result')
    assert isinstance(receipt,str) and len(receipt)==477,'Formerly truncated receipt must be complete'
    assert '9cf700d' in json.dumps(obj('message-efe06e3a-49b0-464b-a616-cd5948949842'))
    links=json.loads(within('RELATIONSHIPS.json').read_text(encoding='utf-8'))['links']
    for link in links:
        assert link['from'] in ids and link['to'] in ids
        assert isinstance(link['inferred_from_timing_or_theme'],bool)
    class HrefParser(HTMLParser):
        def __init__(self):super().__init__();self.links=[]
        def handle_starttag(self,tag,attrs):
            for k,v in attrs:
                if k in ('href','src'):self.links.append(v)
            assert tag not in ('script','iframe','object','embed'),'Unexpected active content'
    link_count=0
    # Only authored navigation is parsed; historical records are escaped inert evidence.
    for p in ROOT.rglob('*'):
        if not p.is_file() or 'records' in p.relative_to(ROOT).parts:continue
        if p.suffix=='.html':
            parser=HrefParser();parser.feed(p.read_text(encoding='utf-8'));targets=parser.links
        elif p.suffix=='.md':targets=re.findall(r'\[[^\]]+\]\(([^)]+)\)',p.read_text(encoding='utf-8'))
        else:continue
        for target in targets:
            u=urlsplit(target)
            assert not u.scheme and not u.netloc and not u.path.startswith('/'),'Nonportable authored reference: '+target
            q=(p.parent/unquote(u.path)).resolve()
            assert q.is_relative_to(ROOT) and q.is_file(),'Broken authored reference: '+str(p.relative_to(ROOT))+' -> '+target
            link_count+=1
    checksum_count=None
    if not content_only:
        checked=set()
        for line in within('CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
            digest,rel=line.split('  ',1);assert rel not in checked;checked.add(rel)
            assert re.fullmatch('[0-9a-f]{64}',digest) and sha(within(rel).read_bytes())==digest,'Checksum: '+rel
        actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256'}
        assert checked==actual,'Checksum coverage differs from extracted files'
        checksum_count=len(checked)
    return {'status':'PASS','selected_records':len(records),'record_hashes_verified':len(records),'selected_messages':8,'complete_tool_pairs':3,'result_rows':80,'result_rows_by_arm':arm_counts,'focused_and_regression_tests':tests,'matched_18_call_spans_one_based':spans,'receipt_original_characters_exporter_verified':468,'receipt_sanitized_characters':477,'relationship_count':len(links),'authored_local_links':link_count,'checksummed_files':checksum_count,'scope':'Checks delivered files and internal assertions only; does not authenticate withheld originals or re-execute historical tests.'}

if __name__=='__main__':
    try:print(json.dumps(validate('--content-only' in sys.argv),indent=2))
    except Exception as e:
        print('FAIL: '+str(e),file=sys.stderr);sys.exit(1)
