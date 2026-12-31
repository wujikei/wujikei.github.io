from pathlib import Path
import hashlib, io, json, zipfile, sys, subprocess
from concurrent.futures import ThreadPoolExecutor

catalog=json.loads(Path("media-lock.json").read_bytes())
def fetch(pack):
    name=pack['name']
    data=subprocess.check_output(['curl','-sfL','--retry','4','--retry-all-errors','--max-time','120',
        'https://github.com/wujikei/kotonoha-shoin/releases/download/media-v1/'+name])
    assert hashlib.sha256(data).hexdigest()==pack['sha256'],name
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for rel,size,digest in pack['files']:
            assert not rel.startswith('/') and '..' not in rel
            buf=z.read(rel)
            assert len(buf)==size and hashlib.sha256(buf).hexdigest()==digest
            dst=Path('public' if core else '../static')/rel
            dst.parent.mkdir(parents=True,exist_ok=True)
            dst.write_bytes(buf)
    print('Checked',name,flush=True)
core=sys.argv[1]=='pages'
groups=['exhibits','relief','voice'] if core else sys.argv[1:]
with ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(fetch,[p for k in groups for p in catalog[k]]))
