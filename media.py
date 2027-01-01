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
            centre=core and rel.startswith(('atlas/streets/3/', 'atlas/streets/2/'))
            if core and not (centre or local(rel)):continue
            buf=z.read(rel)
            assert len(buf)==size and hashlib.sha256(buf).hexdigest()==digest
            dst=Path('.work/street-source' if centre else 'public' if core else '../static')/rel
            dst.parent.mkdir(parents=True,exist_ok=True)
            dst.write_bytes(buf)
    print('Checked',name,flush=True)
core=sys.argv[1]=='pages'
groups=['exhibits','relief','voice','streets','books'] if core else sys.argv[1:]
if core or 'voice' in groups:
    def read(name):
        return json.loads(Path('src/data/'+name+'.json').read_bytes())
    voices=set(read('speech').values())
    for parts in read('lessonClips').values(): voices.update(parts)
    for title in ['lanternAudio','yamanashiAudio']:
        voices.update(track['voice']for track in read(title))
    if not core:
        Path('.work').mkdir(exist_ok=True)
        Path('.work/wave-mirror').write_text(''.join('static/voices/'+stem+'.wav\n' for stem in sorted(voices)))
    def local(path):
        if path.startswith('voices/'): return Path(path).stem in voices
        if path.startswith('atlas/people/'): return False
        if path.startswith('facsimile/bunsho/'): return path.endswith('/001.jpg')
        if path.startswith('facsimile/e-'): return path.endswith(('/001.jpg','/002.jpg'))
        if path.startswith('atlas/streets/'): return int(path.split('/')[2])<2
        return '/12/' not in path
    print('Local audio:', len(voices), flush=True)
with ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(fetch,[p for k in groups for p in catalog[k]]))
if core:
    subprocess.run([sys.executable, 'scripts/atlas/city-arrival.py', '--source', '.work/street-source/atlas/streets',
                    '--output', 'public/atlas/arrival'], check=True)
    subprocess.run([sys.executable, 'scripts/atlas/venue-cells.py', '--output', 'public/atlas/venue-cells'], check=True)
