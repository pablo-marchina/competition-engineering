"""Testes do próprio kit com fixtures sintéticas; sem Claude, rede ou código real da prova."""
import contextlib
from datetime import datetime, timezone, timedelta
import io
import json
from pathlib import Path
import re
import subprocess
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
        before=kit.clock_info(t0,240,datetime(2026,12,12,11,0,tzinfo=timezone.utc))
        self.assertEqual((before['remaining_minutes'],before['state']),(240,'NOT_STARTED'))
        with self.assertRaises(ValueError): kit.clock_info('2026-12-12T09:00:00')

    def test_round_limits(self):
        start='2026-12-12T09:00:00-03:00'; t0=datetime.fromisoformat(start)
        for elapsed, expected, mode in [(-1,0,'NOT_STARTED'),(0,7,'BUILD'),(8,0,'BUILD'),(40,25,'BUILD'),(193,0,'BUILD'),(195,22,'STABILIZE'),(220,17,'DELIVERY'),(240,0,'ENDED')]:
            with self.subTest(elapsed=elapsed):
                v=kit.round_info(start,25,240,t0+timedelta(minutes=elapsed))
                self.assertEqual((v['effective_minutes'],v['mode']),(expected,mode))
        for bad in (float('nan'),0):
            with self.assertRaises(ValueError): kit.round_info(start,bad)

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

    def test_verify_separate_product_keeps_logs_in_kit(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            root,out=Path(a),Path(b)
            def git(*args): return subprocess.check_output(['git','-C',str(root),*args],text=True,stderr=subprocess.DEVNULL).strip()
            git('init'); git('config','user.name','Fixture'); git('config','user.email','fixture@example.invalid')
            cfg=root/'checks.json'; cfg.write_text(json.dumps({'checks':[{'name':'smoke','argv':[sys.executable,'-c','print(1)']}]}))
            git('add','.'); git('commit','-m','base')
            self.assertEqual(kit.repository_root(root),root.resolve())
            with self.assertRaises(ValueError): (root/'child').mkdir() or kit.repository_root(root/'child')
            with contextlib.redirect_stdout(io.StringIO()): code,_=kit.verify(root,cfg,'final',15,output_root=out)
            self.assertEqual(code,0); self.assertFalse((root/'.engineering').exists())
            self.assertEqual(len(list(out.glob('.engineering/local/verification/*/report.json'))),1)

    def test_reject_invalid_checks(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); p=root/'checks.json'
            for bad in ({'checks':[]},{'checks':[{'name':'bad','argv':['test'],'cwd':'..'}]},{'checks':[{'name':'x','argv':['echo'],'cwd':None}]}):
                p.write_text(json.dumps(bad))
                with self.assertRaises(ValueError): kit.load_checks(root,p)
        with self.assertRaises(ValueError): kit.load_checks(kit.ROOT,kit.ROOT/'.engineering/checks.example.json')
        with self.assertRaises(ValueError): kit.verify(kit.ROOT,kit.ROOT/'.engineering/checks.example.json','T01',float('nan'))

    def test_skill_policy_and_agent_tools(self):
        root=kit.ROOT
        skills={p.parent.name:p for p in (root/'.claude/skills').glob('*/SKILL.md')}
        manual={n for n,p in skills.items() if kit.frontmatter(p)[0].get('disable-model-invocation')=='true'}
        self.assertEqual(manual,{n for n in skills if n.startswith('competition-')}|{'ce-drill'})
        researchers={'ce-domain-researcher','ce-benchmark-researcher','ce-method-researcher'}
        for p in (root/'.claude/agents').glob('*.md'):
            expected='Read, Grep, Glob, WebSearch, WebFetch' if p.stem in researchers else 'Read, Grep, Glob'
            self.assertEqual(kit.frontmatter(p)[0]['tools'],expected)

    def test_local_links(self):
        root=kit.ROOT
        for p in [root/'README.md',root/'AGENTS.md',*(root/'docs').glob('*.md')]:
            for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
                local=link.split('#')[0]
                if not local or re.match(r'^(https?://|mailto:)',link): continue
                self.assertTrue((p.parent/local).exists(),f'{p.name}: {link}')


if __name__=='__main__': unittest.main()
