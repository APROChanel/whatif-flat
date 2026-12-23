"""Build the single-folder Claude skill ZIP and verify its unpacked contents."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'plugin/skills/whatif-flat'
OUT = ROOT / 'dist/whatif-flat.zip'
EXTENSIONS = {'.md', '.mjs', '.js', '.html', '.woff2', '.py', '.json', '.txt', '.png', '.sh'}


def run(*args, cwd):
    subprocess.run(args, cwd=cwd, check=True)


def build():
    if not shutil.which('node'):
        raise SystemExit('Node 20+ is required for the source checks.')
    manifest = json.loads((ROOT / 'plugin/.claude-plugin/plugin.json').read_text('utf8'))
    market = json.loads((ROOT / '.claude-plugin/marketplace.json').read_text('utf8'))
    entry = market['plugins'][0]
    if (entry['version'], entry['name']) != (manifest['version'], manifest['name']):
        raise ValueError('Marketplace and plugin versions or names differ')
    OUT.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='WhatIf test ') as tmp:
        stage = Path(tmp)
        temp = stage / OUT.name
        with zipfile.ZipFile(temp, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(SKILL.rglob('*')):
                relative = path.relative_to(SKILL)
                if any(part.startswith('.') or part in ('__pycache__','build','out','node_modules') for part in relative.parts):
                    continue
                if path.is_symlink():
                    raise ValueError(f'Unexpected symlink: {relative}')
                if not path.is_file():
                    continue
                if path.name != 'LICENSE' and path.suffix not in EXTENSIONS:
                    raise ValueError(f'Unexpected file type: {relative}')
                data = path.read_bytes()
                if path.suffix not in ('.png','.woff2'):
                    data = data.replace(b'\r\n',b'\n')
                info = zipfile.ZipInfo('whatif-flat/' + relative.as_posix())
                info.external_attr = 0o100644 << 16
                info.create_system = 3
                archive.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED)
        with zipfile.ZipFile(temp) as archive:
            names = archive.namelist()
            if archive.testzip() or 'whatif-flat/SKILL.md' not in names:
                raise ValueError('Invalid skill archive')
            archive.extractall(stage)
        installed = stage / 'whatif-flat'
        if not (installed / 'SKILL.md').read_text('utf8').startswith('---\nname: whatif-flat\n'):
            raise ValueError('Skill name must match the directory')
        run(sys.executable, 'scripts/whatif.py', 'doctor', cwd=installed)
        run(sys.executable, 'scripts/whatif.py', 'check', 'demo', cwd=installed)
        run('node','--experimental-vm-modules', ROOT / 'tools/verify.mjs', cwd=installed)
        project = stage / 'Blank project'
        run(sys.executable, 'scripts/whatif.py', 'init', project, cwd=installed)
        if not (project / 'rig.js').read_bytes() == (installed / 'demo/detail/rig_cast3.js').read_bytes():
            raise ValueError('Incorrect project rig')
        if (project / 'film.js').exists():
            raise ValueError('Starter must not contain an old story')
        print(len(names), 'files verified after extraction')
        shutil.copyfile(temp, OUT)
    digest = hashlib.sha256(OUT.read_bytes()).hexdigest()
    (OUT.parent / 'SHA256SUMS.txt').write_text(f'{digest}  {OUT.name}\n',encoding='utf8')
    print(digest, OUT.name)


if __name__ == '__main__':
    build()
