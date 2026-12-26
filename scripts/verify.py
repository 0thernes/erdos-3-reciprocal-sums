"""Standard-library replay of all preserved byte manifests and finite controls."""
from pathlib import Path
import hashlib, json, subprocess, sys
ROOT = Path(__file__).resolve().parents[1]

def verify_manifest(path):
    seen = set()
    for line in path.read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        file = (path.parent / name).resolve(strict=True)
        if not file.is_relative_to(path.parent.resolve()) or file in seen:
            raise ValueError(f"invalid manifest path: {name}")
        seen.add(file)
        if hashlib.sha256(file.read_bytes()).hexdigest() != digest:
            raise ValueError(f"digest mismatch: {name}")
    return len(seen)

def main():
    total = 0
    for path in (ROOT/"lean/SHA256SUMS",ROOT/"evidence/harmonic/SHA256SUMS",
                 ROOT/"CHECKSUMS.sha256"):
        total += verify_manifest(path)
    p = ROOT / "evidence/harmonic"
    result = subprocess.check_output([sys.executable, "-B", str(p/"verify.py")],
                                     cwd=p, text=True)
    assert json.loads(result) == json.loads((p/"result.json").read_text())
    subprocess.run([sys.executable, "-B", str(ROOT/"source-adapter/2026-12-26-v1/verify.py")], check=True)
    subprocess.run([sys.executable, "-B", str(ROOT/"quantitative-harmonic-tail/2026-12-26-v1/verify.py")], check=True)
    print(f"PASS: {total} byte-manifest entries and exact finite replay")
if __name__ == "__main__":
    main()
