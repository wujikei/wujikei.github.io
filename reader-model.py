"""Mirror Qwen's optional browser model for the long-form reader."""
import hashlib
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root = Path(__file__).resolve().parent
lock = json.loads((root / 'reader-model.json').read_bytes())
url = f"https://huggingface.co/{lock['source']}/resolve/{lock['ref']}/"
step = 16 * 1024 * 1024

def mirror(item):
    name, (size, digest) = item
    if name.startswith('/') or '..' in name:
        raise ValueError(name)
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / name).read_bytes()
    else:
        data = subprocess.check_output(['curl', '-fLsS', '--retry', '4', '--retry-all-errors',
                                        '--max-time', '240', url + name])
    if len(digest) == 64:
        actual = hashlib.sha256(data).hexdigest()
    else:
        actual = hashlib.sha1(f'blob {size}\0'.encode() + data).hexdigest()
    if len(data) != size or actual != digest:
        raise ValueError('Checksum mismatch: ' + name)
    target = root / 'static' / name
    target.parent.mkdir(exist_ok=True, parents=True)
    if name.startswith('parts/'):
        for n, start in enumerate(range(0, size, step)):
            target.with_name(target.name + f'.{n}').write_bytes(data[start:start+step])
    else:
        target.write_bytes(data)
    print('Verified', name, size, flush=True)

if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(mirror, lock['files'].items()))
    actual = sum(p.stat().st_size for p in (root / 'static').rglob('*') if p.is_file())
    expected = sum(item[0] for item in lock['files'].values())
    if actual != expected:
        raise ValueError(f'{actual} != {expected}')
    print('Total bytes:', actual)
