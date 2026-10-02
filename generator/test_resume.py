"""Crash recovery must preserve completed answers and finished chapter guards."""
import json,tempfile,unittest
from pathlib import Path
import common
class ResumeTests(unittest.TestCase):
    def test_restart_preserves_checkpoint_and_only_publishes_remaining_batch(self):
        with tempfile.TemporaryDirectory() as d:
            original=common.ROOT;common.ROOT=Path(d);(common.ROOT/'reports').mkdir()
            seen=[];original_write=common.write
            def observe(p,value):
                if Path(p).name=='solutions.json':seen.append(sum(len(s['questions']) for s in value['sections']))
                original_write(p,value)
            common.write=observe
            try:
                def records(n):return [{'qid':f'ch06_test_{i}','number':str(i),'question_text':f'Source prompt {i}','question_images':[],'solution_steps':['Source answer'],'final_answer':'Source answer','solution_images':[],'flags':[],'source_pages':[1],'_source':{'start':i,'end':i+1,'figures':[],'numerical_or_graph':False}} for i in range(1,n+1)]
                common.publish_batches(6,[{'section_id':'test','title':'Test','questions':records(5)}],[])
                seen.clear();common.publish_batches(6,[{'section_id':'test','title':'Test','questions':records(8)}],[])
                self.assertEqual(seen,[8]);self.assertEqual(common.state(6)['completed_questions'],8)
                saved=(common.ROOT/'output/ch06/solutions.json').read_bytes()
                st=common.state(6);st['status']='passed';original_write(common.ROOT/'output/ch06/status.json',st)
                with self.assertRaises(RuntimeError):common.publish_batches(6,[],[])
                self.assertEqual(saved,(common.ROOT/'output/ch06/solutions.json').read_bytes())
            finally:common.ROOT=original;common.write=original_write
if __name__=='__main__':unittest.main()
