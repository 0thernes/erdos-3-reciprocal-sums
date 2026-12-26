"""Replay the independent three-module Lean proof against a pinned project."""
from pathlib import Path
import argparse, json, os, subprocess, tempfile
ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/"lean"
PIN = json.loads((SOURCE/"dependency-pins.json").read_text())
TOOLCHAIN = (SOURCE/"lean-toolchain").read_text().strip()

def run(*cmd, **kw):
    subprocess.run(cmd, check=True, **kw)

def replay(project, fresh):
    packages = project.resolve()/".lake/packages"
    libpaths=[]
    for pkg in PIN["packages"]:
        target=packages/pkg["package"]
        rev=subprocess.check_output(["git","-C",str(target),"rev-parse","HEAD"],text=True).strip()
        dirty=subprocess.check_output(["git","-C",str(target),"status","--porcelain","--untracked-files=no"])
        if rev!=pkg["revision"] or dirty:
            raise RuntimeError(f"Dependency pin/cleanliness mismatch: {pkg['package']}")
        libpath=target/".lake/build/lib/lean"
        if libpath.is_dir():
            libpaths.append(str(libpath))
    with tempfile.TemporaryDirectory(prefix="erdos3-lean-") as tmp:
        work=Path(tmp)
        (work/"lean-toolchain").write_text(TOOLCHAIN+"\n")
        env=dict(os.environ, LEAN_PATH=os.pathsep.join([str(work),*libpaths]))
        version=subprocess.check_output(["lean","+"+TOOLCHAIN,"--version"],cwd=work,text=True,env=env)
        if PIN["lean_commit"][:12] not in version:
            raise RuntimeError(f"Lean compiler pin mismatch: {version}")
        print(version,end="")
        for module in ("Bridge","LogDecay","Progression"):
            target=work/(module+".lean")
            target.write_bytes((SOURCE/(module+".lean")).read_bytes())
            run("lean","+"+TOOLCHAIN,"-o",module+".olean",module+".lean",cwd=work,env=env)
        if fresh:
            leanexe=Path(subprocess.check_output(["elan","which","lean"],cwd=work,text=True).strip())
            checker=leanexe.with_name("leanchecker"+leanexe.suffix)
            run(str(checker),"--fresh","Progression",cwd=work,env=env)
        print("PASS: independent Lean module replay" + (" and recursive fresh check" if fresh else ""))

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("project",type=Path)
    p.add_argument("--fresh",action="store_true")
    args=p.parse_args()
    replay(args.project,args.fresh)
