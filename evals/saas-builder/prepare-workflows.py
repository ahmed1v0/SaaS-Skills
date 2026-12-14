"""Prepare an isolated synthetic workflow repository and pin its task manifest."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess

HERE = Path(__file__).resolve().parent


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--suite', choices=['original', 'cross-domain'], default='original')
    args = p.parse_args()
    folder = args.out.resolve()
    folder.mkdir(parents=True, exist_ok=False)
    fixture = 'workflow-fixture' if args.suite == 'original' else 'cross-domain-fixture'
    tasks_file = 'workflow-tasks.json' if args.suite == 'original' else 'cross-domain-tasks.json'
    shutil.copy2(HERE / fixture / 'workflows.py', folder / 'workflows.py')
    def git(*args):
        return subprocess.check_output(['git', '-C', str(folder), *args], text=True).strip()
    git('init', '-q', '--template=')
    git('add', 'workflows.py')
    git('-c', 'user.name=Eval', '-c', 'user.email=eval@example.invalid',
        '-c', 'commit.gpgsign=false', 'commit', '-qm', 'Synthetic workflow baseline')
    sha = git('rev-parse', 'HEAD')
    tasks = json.loads((HERE / tasks_file).read_text(encoding='utf8'))
    manifest = folder.with_name(folder.name + '-tasks.json')
    with manifest.open('x', encoding='utf8') as out:
        json.dump([dict(task, commit=sha) for task in tasks], out, indent=2)
    print(folder, manifest, sha)


if __name__ == '__main__':
    main()
