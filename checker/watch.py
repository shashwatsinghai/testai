"""Own-process watcher, limited to chapters explicitly passed on its command line."""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path
from validate import InProgress, ROOT, load_stable

def main():
    p=argparse.ArgumentParser(description='Watch only explicitly assigned chapters with their independent source inventories.'); p.add_argument('--chapter',type=int,action='append',required=True); p.add_argument('--root',type=Path,default=ROOT); p.add_argument('--interval',type=float,default=3); p.add_argument('--once',action='store_true'); args=p.parse_args()
    assigned=sorted(set(args.chapter)); last={}
    print(json.dumps({'watching_assigned_chapters':assigned,'independent_checker':True}),flush=True)
    while True:
        for chapter in assigned:
            manifest=args.root/f'checker/ch{chapter:02d}_coverage_manifest.json'
            if not manifest.is_file(): continue
            path=args.root/f'output/ch{chapter:02d}/status.json'
            try: status=load_stable(path)
            except (InProgress,OSError): continue
            if status.get('status')!='ready_for_check': continue
            output=args.root/f'output/ch{chapter:02d}/solutions.json'
            fingerprint=(output.stat().st_size,output.stat().st_mtime_ns) if output.exists() else None
            semantic=args.root/f'reports/ch{chapter:02d}_semantic_review.json'
            semantic_stamp=semantic.stat().st_mtime_ns if semantic.exists() else None
            key=(fingerprint,semantic_stamp,manifest.stat().st_mtime_ns)
            if last.get(chapter)==key: continue
            proc=subprocess.run([sys.executable,str(Path(__file__).with_name('validate.py')),'--root',str(args.root),'--chapter',str(chapter),'--write-status'],text=True,capture_output=True)
            print(proc.stdout.strip(),flush=True)
            if proc.stderr: print(proc.stderr.strip(),file=sys.stderr,flush=True)
            if proc.returncode!=3: last[chapter]=key
        if args.once: break
        time.sleep(max(.5,args.interval))

if __name__=='__main__': main()
