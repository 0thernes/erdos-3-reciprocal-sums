from pathlib import Path
import hashlib,json,subprocess,sys
P=Path(__file__).resolve().parent
h=lambda q:hashlib.sha256(q.read_bytes()).hexdigest()
expected={x.name for x in P.iterdir() if x.is_file() and x.name!="SHA256SUMS"}
seen=set()
for l in (P/"SHA256SUMS").read_text().splitlines():
 a,b=l.split("  ",1);assert b in expected and b not in seen and h(P/b)==a,b;seen.add(b)
assert seen==expected
for stem in ("primary","independent"):
 got=json.loads(subprocess.check_output([sys.executable,"-B",str(P/("verify-"+stem+"-math.py"))]))
 assert got==json.loads((P/(stem.upper()+"-MATH.json")).read_text())
q=json.loads((P/"PDF-QA.json").read_text());assert q["tectonic_exit"]==q["overfull"]==q["undefined"]==0
assert q["source_sha256"]==h(P/"paper.tex") and q["pdf_sha256"]==h(P/"paper.pdf")
assert "UNCOMPILED" in (P/"SourceAdapter.lean.draft").read_text(encoding="utf-8")
assert not list(P.glob("*.lean"))
print("PASS: exact adapter manifests and portable primary/independent finite mathematics; joined source draft uncompiled.")
