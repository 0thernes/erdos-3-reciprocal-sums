"""Offline source-map and companion integrity check; no external proof replay."""
from pathlib import Path
from hashlib import sha256
import json
P=Path(__file__).resolve().parent
def h(q):return sha256(q.read_bytes()).hexdigest()
def require(ok,msg):
    if not ok:raise ValueError(msg)
def load(n):return json.loads((P/n).read_text(encoding='utf8'))
def main():
    paths=sorted(q for q in P.rglob('*') if q.is_file() and q.name!='SHA256SUMS')
    expect=''.join(f'{h(q)}  {q.relative_to(P).as_posix()}\n' for q in paths).encode()
    require(expect==(P/'SHA256SUMS').read_bytes(),'stale companion manifest')
    prov=load('SOURCE-PROVENANCE.json')
    require(len(prov['members'])==9,'original member count')
    for r in prov['members']:require(h(P/r['path'])==r['public_sha256'],r['path'])
    a=load('source-contracts.json');b=load('INDEPENDENT-SOURCE-REPLAY.json')
    require(a['commit']=='3344da59991ed94f9ba711217b29c1d760badfa6'==b['source_commit'],'source pin')
    require(a['source_count']==b['source_objects']==35 and a['declaration_anchors']==b['declaration_anchors']==112,'source contract counts')
    for v,w in zip(a['files'],b['sources']):
        require(v['path']==w['path'] and v['git_blob']==w['git_blob'] and v['sha256']==w['sha256'] and len(v['declarations'])==w['anchors'],'source object mismatch')
    require(b['all_git_sha1_and_sha256_equal'] is True,'source verification')
    require('No Lean replay' in b['scope'],'invalid verification scope')
    q=load('PDF-QA.json')
    require(q['pdf_pages']==q['rendered_pages']==16 and q['page_bounds_violations']==[] and q['overfull_hboxes']==q['underfull_hboxes']==q['embedded_files']==0 and q['pdf_sha256']==h(P/'Full-Quantitative-Synthesis.pdf'),'PDF QA')
    print(f'PASS {len(paths)} companion artifact hashes, source/paper receipts, scoped source reconstruction only')
if __name__=='__main__':main()