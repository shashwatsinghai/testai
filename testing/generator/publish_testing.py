"""Mirror the authoritative testing folder into the existing Git repository, preserving its files."""
from pathlib import Path
import hashlib, json, shutil, subprocess
from common import ROOT

REPO=ROOT.parent/'bachelorpulsedata'
BASELINE='b2b49fb79b813a4a12fd2b0e0f2a2edea4e6b43f'
URL='https://github.com/shashwatsinghai/bachelorpulsedata.git'

def git(*args):
    return subprocess.run(['git',*args],cwd=REPO,check=True,capture_output=True,text=True).stdout.strip()

def files():
    for path in ROOT.rglob('*'):
        if not path.is_file():continue
        rel=path.relative_to(ROOT)
        if any(part in ['.git','__pycache__','.venv'] for part in rel.parts):continue
        if path.suffix in ['.pyc','.tmp'] or path.name.endswith(('-wal','-shm')) or path.name=='checker_watch.pid':continue
        yield path,rel

def mirror():
    summary=json.loads((ROOT/'reports/final_summary.json').read_text(encoding='utf8'))
    assert all(ch['status']=='passed' and ch['checker_errors']==0 for ch in summary['chapters'])
    assert git('branch','--show-current')=='main'
    target=(REPO/'testing').resolve();assert target.parent==REPO.resolve() and target!=ROOT.resolve()
    changed=git('status','--porcelain','--untracked-files=all')
    assert not changed or all(line[3:].replace('\\','/').strip('"').startswith('testing/') for line in changed.splitlines()),'Unrelated repository changes must be preserved and excluded.'
    target.mkdir(exist_ok=True)
    count=0;total=0
    for source,rel in files():
        dest=target/rel;assert dest.resolve().is_relative_to(target)
        dest.parent.mkdir(parents=True,exist_ok=True)
        if not dest.exists() or dest.read_bytes()!=source.read_bytes():shutil.copy2(source,dest)
        assert dest.read_bytes()==source.read_bytes();count+=1;total+=source.stat().st_size
    print(json.dumps({'mirrored_files':count,'bytes':total,'authoritative_folder':str(ROOT),'git_folder':str(target),'original_repository_files_preserved':True}))

def audit_staged():
    paths=git('diff','--cached','--name-only').splitlines()
    assert paths and all(p.startswith('testing/') for p in paths)
    git('diff','--cached','--check')
    for p in paths:
        source=ROOT/Path(p).relative_to('testing')
        recorded=subprocess.run(['git','show',':'+p],cwd=REPO,check=True,capture_output=True).stdout
        assert recorded==source.read_bytes(),'Git-stored bytes differ for '+p
    print(json.dumps({'staged_paths':len(paths),'only_testing_staged':True,'all_staged_bytes_exact':True}))

if __name__=='__main__':
    import sys
    if sys.argv[1:] == ['audit-staged']:audit_staged()
    else:mirror()
