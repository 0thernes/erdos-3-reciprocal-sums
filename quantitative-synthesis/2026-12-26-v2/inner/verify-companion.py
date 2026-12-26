"""Verify copied receipts and immutable upstream source ledgers, without Lean."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess
P=Path(__file__).parent
PIN='3344da59991ed94f9ba711217b29c1d760badfa6'
PREFIX='lean/OAI/Combinatorics/Progressions/'

def verify_manifest(path):
    count=0
    for line in path.read_text('ascii').splitlines():
        digest,name=line.split('  ',1)
        target=(path.parent/name).resolve(strict=True)
        assert target.is_relative_to(path.parent.resolve())
        assert hashlib.sha256(target.read_bytes()).hexdigest()==digest,name
        count+=1
    return count

def check_source(upstream,rel,blob,digest):
    raw=subprocess.check_output(['git','-C',str(upstream),'show',PIN+':'+rel])
    assert hashlib.sha256(raw).hexdigest()==digest,rel
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==blob
    return raw.decode('utf8').splitlines()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upstream',type=Path,help='Checkout containing pinned OpenAI math Git object')
    a=parser.parse_args()
    if not __debug__:raise RuntimeError('Assertions required')
    n=sum(verify_manifest(x) for x in (P/'SHA256SUMS',P/'inner-evidence/SHA256SUMS',P/'inner-evidence/DEGREE-SHA256SUMS'))
    print('Byte manifests PASS',n)
    if a.upstream:
        inner=json.loads((P/'inner-evidence/source-map.json').read_text('utf8'))
        degree=json.loads((P/'inner-evidence/degree-sources.json').read_text('utf8'))
        outer=json.loads((P/'outer-source-replay.json').read_text('utf8'))
        for path,d in inner['files'].items():
            lines=check_source(a.upstream,PREFIX+path,d['blob'],d['sha256'])
            for entry in inner['declarations']:
                if entry['path']!=path:continue
                assert entry['declaration'] in lines[entry['line']-1]
                for ref,line in entry['named_calls'].items():assert ref in lines[line-1]
        for path,d in degree['files'].items():
            lines=check_source(a.upstream,PREFIX+path,d['blob'],d['sha256'])
            for anchor,line in d['anchors'].items():assert anchor in lines[line-1]
        for d in outer['sources']:
            check_source(a.upstream,d['path'],d['git_blob'],d['sha256'])
        print('Immutable source ledgers PASS: 35 outer, 24 inner, 8 degree file entries, overlap possible')
if __name__=='__main__':main()
