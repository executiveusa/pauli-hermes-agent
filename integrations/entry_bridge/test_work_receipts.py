import pathlib, tempfile, os, unittest
from unittest.mock import patch
import herm_bridge as h

class WorkReceipts(unittest.TestCase):
    def setUp(self):
        self.directory=tempfile.TemporaryDirectory()
        self.patch=patch.object(h,'AUDIT',pathlib.Path(self.directory.name)/'audit.jsonl')
        self.patch.start()
        self.env=patch.dict(os.environ,{"HERM_TARGET_STARNET":"http://127.0.0.1:8787","HERM_TARGET_STARNET_AUTH":"Bearer fixture-only"})
        self.env.start()
        self.enabled=patch.object(h,"DISPATCH_ENABLED",True)
        self.enabled.start()
        self.job={"id":"fixture-job","from":"dots","lane":"work","risk":"GREEN","idempotency_key":"fixture-mission","text":"research a synthetic topic","state":"accepted","envelope":{}}
        h.JOBS[self.job["id"]]=self.job
        self.task="heis-"+"a"*24
    def tearDown(self):
        h.JOBS.pop(self.job["id"],None)
        self.enabled.stop();self.env.stop();self.patch.stop();self.directory.cleanup()
    def test_terminal_result(self):
        with patch.object(h,"_target_request",side_effect=[(202,{"task_id":self.task,"status":"running"}),(200,{"task_id":self.task,"status":"completed","result":"verified synthetic result"})]) as m:
            h.dispatch(self.job)
        self.assertEqual(self.job["state"],"done")
        self.assertEqual(self.job["upstream_task_id"],self.task)
        self.assertEqual(m.call_count,2)
        self.assertEqual(m.call_args_list[1].args[1],"/v1/heisenberg/tasks/"+self.task)
        self.assertNotIn("verified synthetic result",h.AUDIT.read_text())
        self.assertNotIn("fixture-only",h.AUDIT.read_text())
    def test_failed_task(self):
        with patch.object(h,"_target_request",side_effect=[(202,{"task_id":self.task}),(200,{"task_id":self.task,"status":"failed"})]):
            h.dispatch(self.job)
        self.assertEqual(self.job["state"],"error")
    def test_mismatched_task(self):
        with patch.object(h,"_target_request",side_effect=[(202,{"task_id":self.task}),(200,{"task_id":"heis-"+"b"*24,"status":"completed"})]):
            h.dispatch(self.job)
        self.assertEqual(self.job["state"],"reconcile")
    def test_uncertain_post_no_retry(self):
        with patch.object(h,"_target_request",side_effect=TimeoutError) as m:
            h.dispatch(self.job)
        self.assertEqual(self.job["state"],"reconcile")
        self.assertEqual(m.call_count,1)
    def test_missing_key_parks(self):
        self.job["idempotency_key"]=""
        with patch.object(h,"_target_request") as m:h.dispatch(self.job)
        self.assertEqual(self.job["state"],"queued"); m.assert_not_called()
    def test_write_parks(self):
        self.job["lane"]="social"
        with patch.object(h,"_target_request") as m:h.dispatch(self.job)
        self.assertEqual(self.job["state"],"queued"); m.assert_not_called()
    def test_untrusted_target_rejected_before_http(self):
        with patch.object(h.OPENER,"open") as m:
            with self.assertRaises(ValueError):h._target_request("http://example.invalid:8787","/v1/x","fixture","job","GET")
            m.assert_not_called()
    def test_redirect_rejected(self):
        self.assertIsNone(h.NoRedirect().redirect_request(None,None,302,"",{}, "http://example.invalid"))
if __name__ == "__main__":
    unittest.main(verbosity=2)
