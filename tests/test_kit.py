import contextlib
from datetime import datetime,timezone
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from scripts import kit

class TestKit(unittest.TestCase):
    def test_structure(self):
        with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(kit.doctor(),0)
    def test_clock(self):
        t0='2026-12-12T09:00:00-03:00'
        info=kit.clock_info(t0,240,datetime(2026,12,12,14,0,tzinfo=timezone.utc))
        self.assertEqual(info['remaining_minutes'],120)
        self.assertEqual(info['next_gate'][0],160)
        self.assertEqual(kit.clock_info(t0,240,datetime(2026,12,12,16,0,tzinfo=timezone.utc))['state'],'ENDED')
        with self.assertRaises(ValueError): kit.clock_info('2026-12-12T09:00:00')
    def test_verify_pass_fail_timeout(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); p=root/'checks.json'; p.write_text(json.dumps({'checks':[
                {'name':'success','argv':[sys.executable,'-c','print(123)'],'timeout_seconds':2},
                {'name':'failure','argv':[sys.executable,'-c','raise SystemExit(3)'],'timeout_seconds':2},
                {'name':'slow','argv':[sys.executable,'-c','import time;time.sleep(2)'],'timeout_seconds':0.1}]}))
            with contextlib.redirect_stdout(io.StringIO()): code, report=kit.verify(root,p,'T01',5)
            self.assertEqual(code,1); self.assertEqual([x['status'] for x in report['checks']],['PASS','FAIL','TIMEOUT'])
            self.assertEqual(report['checks'][1]['exit_code'],3)
            self.assertEqual(len(list(root.glob('.engineering/local/verification/*/report.json'))),1)
    def test_reject_empty_and_outside(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); p=root/'checks.json'; p.write_text('{"checks": []}')
            with self.assertRaises(ValueError): kit.load_checks(root,p)
            p.write_text(json.dumps({'checks':[{'name':'bad','argv':['test'],'cwd':'..'}]}))
            with self.assertRaises(ValueError): kit.load_checks(root,p)
    def test_export(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); s=root/'.claude/skills/example/SKILL.md'; s.parent.mkdir(parents=True)
            s.write_text('---\nname: example\ndescription: example\ndisable-model-invocation: true\n---\n\n$ARGUMENTS',encoding='utf-8')
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(kit.export_codex(root),0)
            out=(root/'.agents/skills/example/SKILL.md').read_text(encoding='utf-8')
            self.assertNotIn('disable-model-invocation',out); self.assertNotIn('$ARGUMENTS',out)
            with self.assertRaises(ValueError): kit.export_codex(root)

if __name__=='__main__': unittest.main()
