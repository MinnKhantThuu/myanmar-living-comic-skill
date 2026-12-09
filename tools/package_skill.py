#!/usr/bin/env python3
"""Build a small deterministic, source-only installable skill ZIP."""
import argparse
import hashlib
import zipfile
from pathlib import Path

VERSION = '0.1.0'


def build(output):
    source = Path(__file__).resolve().parents[1] / 'skills/myanmar-living-comic'
    output = Path(output).expanduser().resolve()
    output.mkdir(parents=True, exist_ok=True)
    archive = output / ('myanmar-living-comic-v' + VERSION + '.zip')
    entries = []
    for path in sorted(source.rglob('*')):
        if '__pycache__' in path.parts or path.suffix == '.pyc':
            continue
        if path.is_symlink():
            raise ValueError('Do not package symbolic links')
        if not path.is_file():
            continue
        if path.name != 'LICENSE' and path.suffix not in {'.md', '.py', '.yaml'}:
            raise ValueError('Unexpected package file: ' + str(path.relative_to(source)))
        entries.append(path)
    if not entries or sum(p.stat().st_size for p in entries) >= 1024 * 1024:
        raise ValueError('Expected a source-only skill smaller than 1 MiB')
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in entries:
            name = 'myanmar-living-comic/' + path.relative_to(source).as_posix()
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 9, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, path.read_bytes())
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    (output / 'SHA256SUMS.txt').write_text(digest + '  ' + archive.name + '\n')
    return {'archive': str(archive), 'bytes': archive.stat().st_size, 'sha256': digest, 'files': len(entries)}


if __name__ == '__main__':
    import json
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', required=True)
    print(json.dumps(build(p.parse_args().output), indent=2))
