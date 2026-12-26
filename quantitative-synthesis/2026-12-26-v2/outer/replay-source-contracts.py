from pathlib import Path
import subprocess,hashlib,json,re,argparse
ap=argparse.ArgumentParser();ap.add_argument('--upstream',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
if not __debug__:raise RuntimeError('Assertions required')
P=Path(__file__).resolve().parent
receipt=json.loads((P/'source-contracts.json').read_bytes());rows=[]
for v in receipt['files']:
    path=v['path']
    raw=subprocess.check_output(['git','-C',str(a.upstream),'show',receipt['commit']+':'+path])
    blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    assert blob==v['git_blob'] and hashlib.sha256(raw).hexdigest()==v['sha256']
    lines=raw.decode('utf8').splitlines()
    for name,n in v['declarations'].items():
        assert re.search(r'\b'+re.escape(name)+r'\b',lines[n-1]),(path,name,n)
    rows.append({'path':path,'git_blob':blob,'sha256':v['sha256'],'anchors':len(v['declarations'])})
out={'status':'PASS','source_commit':receipt['commit'],'source_objects':len(rows),'declaration_anchors':sum(x['anchors'] for x in rows),'all_git_sha1_and_sha256_equal':True,'sources':rows,'scope':'Pinned immutable object bytes and declaration locators. No Lean replay.'}
assert out==json.loads((P/'INDEPENDENT-SOURCE-REPLAY.json').read_bytes())
with a.output.open('xb') as f:f.write((json.dumps(out,indent=2)+'\n').encode())
print('PASS',len(rows),out['declaration_anchors'])
