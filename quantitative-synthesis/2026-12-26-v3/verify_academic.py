"""Verify academic edition bytes and exact original Lean statement signatures."""
from pathlib import Path
from hashlib import sha256
import argparse,json,re
P=Path(__file__).resolve().parent
def h(q):return sha256(q.read_bytes()).hexdigest()
def require(b,m):
    if not b:raise ValueError(m)
def main():
    a=argparse.ArgumentParser();a.add_argument('--repo',type=Path,default=P.parents[1]);args=a.parse_args()
    r=args.repo.resolve()
    members=sorted(x for x in P.iterdir() if x.is_file() and x.name!='SHA256SUMS')
    require(''.join(h(q)+'  '+q.name+'\n' for q in members).encode()==(P/'SHA256SUMS').read_bytes(),'academic manifest')
    records=json.loads((P/'LEAN-STATEMENTS.json').read_text('utf8'))
    require(records['release']=='5f501ff6617bc4317d2870ebed52b79dec5cc902','release pin')
    require(records['original_fresh_exit']==0 and 'conditional' in records['scope'],'scope')
    entries=records['declarations'];require(len(entries)==12 and sum(e['separately_audited'] for e in entries)==11,'statement counts')
    for e in entries:
        q=(r/e['source']).resolve()
        require(q.is_relative_to(r),'path')
        t=q.read_text('utf8');require(h(q)==e['source_sha256'],e['source'])
        m=re.search(r'^theorem '+re.escape(e['name'])+r'\b.*?(?=\s*:=\s*by)',t,re.M|re.S)
        require(m is not None and m.group(0)==e['statement'] and t[:m.start()].count('\n')+1==e['line'],e['name'])
        require((f"#print axioms {e['name']}" in t)==e['separately_audited'],'axiom report')
    v=r/'quantitative-synthesis/2026-12-26-v2';p=json.loads((P/'PROVENANCE.json').read_text('utf8'))
    require(h(v/'outer/SHA256SUMS')==p['v2_outer_manifest_sha256'] and h(v/'inner/SHA256SUMS')==p['v2_inner_manifest_sha256'],'preserved v2 manifests')
    require(h(v/'outer/Full-Quantitative-Synthesis.tex')==p['old_tex_sha256'] and h(v/'outer/Full-Quantitative-Synthesis.pdf')==p['old_pdf_sha256'],'preserved v2 outer')
    require(h(P/'Academic-Quantitative-Synthesis.tex')==p['new_tex_sha256'] and h(P/'Academic-Quantitative-Synthesis.pdf')==p['new_pdf_sha256'],'v3 paper')
    qa=json.loads((P/'PDF-QA.json').read_text('utf8'))
    require(qa['pages']==qa['rendered_pages'] and not qa['out_of_bounds_spans'] and qa['embedded_files']==0 and qa['pdf_sha256']==p['new_pdf_sha256'],'paper QA')
    print(f'PASS {len(members)} academic evidence hashes, 12 exact Lean statement signatures (11 named prior axiom reports), preserved v2; no new kernel replay.')
if __name__=='__main__':main()
