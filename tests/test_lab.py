import unittest,tempfile,json,subprocess
from pathlib import Path
from unittest.mock import patch
import lab
class LabTests(unittest.TestCase):
    def setUp(self):self.t=tempfile.TemporaryDirectory();self.db=str(Path(self.t.name)/"journal.db")
    def tearDown(self):self.t.cleanup()
    def test_mock_review(self):
        r=lab.run(self.db,"bd","Fictional","mock","portfolio-ops");self.assertEqual(r["status"],"review");self.assertIn("SIMULATION",r["result"]);self.assertEqual(lab.review(self.db,r["id"],"approved")["status"],"approved")
        with self.assertRaises(ValueError):lab.review(self.db,r["id"],"rejected")
    def test_mock_all_tasks(self):
        for task in lab.TASKS:self.assertEqual(lab.run(self.db,task,"Synthetic","mock","ops")["status"],"review")
    def test_missing_cli(self):
        with patch("lab.shutil.which",return_value=None):self.assertEqual(lab.run(self.db,"seo","Context","live","ops")["status"],"failed")
    def test_live_boundary(self):
        with patch("lab.shutil.which",return_value="/usr/bin/openclaw"),patch("lab.subprocess.run",return_value=subprocess.CompletedProcess([],0,'{"status":"ok","text":"draft"}','')) as r:
            result=lab.invoke("reporting","Synthetic numbers","live","ops");self.assertIn("draft",result)
            command=r.call_args.args[0];self.assertIn("--json",command);self.assertIn("--session-key",command);self.assertNotIn("--deliver",command);self.assertFalse(r.call_args.kwargs.get("shell",False))
    def test_live_failure(self):
        with patch("lab.shutil.which",return_value="/usr/bin/openclaw"),patch("lab.subprocess.run",side_effect=subprocess.TimeoutExpired("openclaw",1)):
            self.assertEqual(lab.run(self.db,"bd","Context","live","ops")["status"],"failed")
    def test_invalid_agent(self):
        with self.assertRaises(ValueError):lab.invoke("bd","Text","live","ops;bad")
if __name__=="__main__":unittest.main()
