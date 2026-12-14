import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class CliTests(unittest.TestCase):
    def test_cli_writes_reports(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp); project=base/"sample"; project.mkdir()
            (project/"main.py").write_text("import json\n")
            output=base/"reports"
            result=subprocess.run([sys.executable,"-m","repomind",str(project),"--output",str(output)],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr)
            data=json.loads((output/"repomind-report.json").read_text())
            self.assertEqual(data["summary"]["files_scanned"],1)
            self.assertTrue((output/"repomind-report.md").is_file())
    def test_missing_path_returns_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            result=subprocess.run([sys.executable,"-m","repomind",str(Path(tmp)/"missing")],capture_output=True,text=True)
            self.assertEqual(result.returncode,2)
            self.assertIn("RepoMind error:",result.stderr)

if __name__=="__main__": unittest.main()
