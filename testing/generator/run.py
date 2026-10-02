"""Resume at the first unfinished chapter; submit one chapter at a time."""
from common import ROOT,state,write,now,log
import argparse,json,subprocess,sys,time

def unfinished():
    return [ch for ch in (5,6,7,8) if state(ch).get('status') not in ('passed','human_review')]
def main():
    p=argparse.ArgumentParser();p.add_argument('--chapter',type=int,choices=[5,6,7,8]);p.add_argument('--wait',action='store_true');a=p.parse_args()
    remaining=unfinished()
    if not remaining:print('All four chapters are complete.');return
    ch=a.chapter or remaining[0]
    if ch!=remaining[0]:raise SystemExit(f'First unfinished chapter is {remaining[0]}; chapter order is protected.')
    st=state(ch)
    if st.get('status') in ('ready_for_check','checking'):
        print(f'Chapter {ch} is awaiting its independent checker; no answers overwritten.')
    elif st.get('status')=='failed':
        print(f'Chapter {ch} failed; review reports/ch{ch:02d}_report.json and fix only listed qids before re-submitting.');return
    else:
        script=ROOT/f'generator/ch{ch:02d}.py'
        if not script.exists():raise SystemExit(f'Chapter {ch} source authoring is not yet available.')
        subprocess.run([sys.executable,str(script)],cwd=ROOT,check=True)
        st=state(ch);st.update(status='ready_for_check',updated_at=now());write(ROOT/f'output/ch{ch:02d}/status.json',st);log(ch,'complete','Submitted complete checkpoint to checker.')
    if a.wait:
        while state(ch).get('status') in ('ready_for_check','checking'):time.sleep(2)
        print(json.dumps(state(ch),ensure_ascii=False))
    else:print(f'Start a separate session: python checker/watch.py --chapter {ch}')
if __name__=='__main__':main()
