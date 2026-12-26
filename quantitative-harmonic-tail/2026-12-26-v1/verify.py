from pathlib import Path
import hashlib,json,subprocess,sys
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
expected={x.name for x in P.iterdir()if x.is_file()and x.name!='SHA256SUMS'};seen=set()
for line in (P/'SHA256SUMS').read_text().splitlines():
 h,n=line.split('  ',1);assert n in expected and n not in seen and H((P/n).read_bytes())==h;seen.add(n)
assert seen==expected
prov=json.loads((P/'source-provenance.json').read_bytes())
for n,h in prov['public_sha256'].items():assert H((P/n).read_bytes())==h
a=json.loads((P/'primary-receipt.json').read_bytes());b=json.loads((P/'independent-receipt.json').read_bytes())
assert json.loads(subprocess.check_output([sys.executable,'-B',str(P/'verify-primary.py')]))==a
assert json.loads(subprocess.check_output([sys.executable,'-B',str(P/'verify-independent.py')]))==b
assert b['every_maximal_packing_controls']==5007 and b['alternate_abel']==46080 and b['upstream_source_blobs']==2
print('PASS exact conditional harmonic tail and all-maximal packing controls, byte manifests; no fresh upstream/Lean or numeric source constants.')
