#!/usr/bin/env python3
"""Small, offline helpers. No agent execution, network, or Git writes."""
import argparse
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
GATES = [(10, 'Regras e requisitos'), (25, 'Estratégia e fallback'), (40, 'Contratos e base'), (80, 'Primeiro fluxo'), (120, 'Baseline obrigatória'), (160, 'Diferenciais'), (195, 'Freeze de opcionais'), (220, 'Candidato final'), (240, 'Entrega')]


def frontmatter(path):
    text = path.read_text(encoding='utf-8')
    if not text.startswith('---\n') or '\n---\n' not in text[4:]:
        raise ValueError(f'Frontmatter ausente: {path}')
    header, body = text[4:].split('\n---\n', 1)
    fields = dict(line.split(': ', 1) for line in header.splitlines() if ': ' in line)
    return fields, body.strip()


def doctor(root=ROOT):
    errors = []
    required = ['README.md', 'AGENTS.md', 'CLAUDE.md', 'BRIEF.md', 'docs/TEAM.md', 'docs/PROMPTS.md', 'docs/TOOLS.md', 'docs/PLAYBOOK-ADJACENTE.md', 'docs/GATES.md', 'docs/WORKSPACE.md', 'docs/CARD-240.md', 'docs/STACK.md']
    required += [f'.engineering/{n}.md' for n in ('RUN','CHALLENGE','RUBRIC','STRATEGY','SPEC','ARCHITECTURE','CONTRACTS','DESIGN','DECISIONS','EVALS','TASKS','EXECUTION','RESULTS','DEMO','DELIVERY','RISKS','SECURITY')]
    required += [f'.engineering/progress/dev-{i}.md' for i in range(1,5)]
    required += [f'.claude/skills/competition-{n}/SKILL.md' for n in ('start','research','plan','loop','sync','optimize','delivery')]
    for name in required:
        if not (root/name).is_file(): errors.append(f'Falta {name}')
    skills = list((root/'.claude/skills').glob('*/SKILL.md'))
    agents = list((root/'.claude/agents').glob('*.md'))
    for p in skills+agents:
        try:
            f, body = frontmatter(p)
            expected = p.parent.name if p.name == 'SKILL.md' else p.stem
            if f.get('name') != expected or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', expected) or len(expected)>64:
                errors.append(f'Nome inválido: {p.relative_to(root)}')
            if not f.get('description') or len(f['description'])>1024 or not body:
                errors.append(f'Descrição/corpo inválido: {p.relative_to(root)}')
            if p.name=='SKILL.md':
                manual = expected.startswith('competition-') or expected == 'ce-drill'
                if (f.get('disable-model-invocation')=='true') != manual:
                    errors.append(f'Política de invocação incorreta: {expected}')
        except (ValueError,OSError) as e: errors.append(str(e))
    for name in ('ce-algorithm','ce-data-ai','ce-security','ce-reliability','ce-ux-eval','ce-release'):
        if not (root/'.claude/skills'/name/'SKILL.md').is_file(): errors.append(f'Falta skill {name}')
    if len(skills)<31 or len(agents)<17: errors.append('Catálogo incompleto')
    for p in (root/'config/mcp.example.json',root/'.engineering/checks.example.json',root/'.claude/settings.json'):
        try: json.loads(p.read_text(encoding='utf-8'))
        except (OSError,ValueError) as e: errors.append(str(e))
    print(f'Kit: {len(skills)} skills, {len(agents)} agentes, Python {sys.version.split()[0]}')
    for binary in ('git','claude','gh','node','npm'):
        print(f'{binary}: {"encontrado" if shutil.which(binary) else "não encontrado (ver SETUP)"}')
    for e in errors: print('ERRO:',e)
    print('Estrutura:', 'FAIL' if errors else 'PASS (não valida login ou execução das CLIs)')
    return 1 if errors else 0


def clock_info(start, minutes=240, now=None):
    t0 = datetime.fromisoformat(start.replace('Z','+00:00'))
    if t0.tzinfo is None: raise ValueError('T0 deve incluir fuso horário, ex.: -03:00')
    if minutes <= 0: raise ValueError('Duração positiva obrigatória')
    now = now or datetime.now(timezone.utc)
    elapsed=(now-t0).total_seconds()/60
    scaled=[(round(x*minutes/240),label) for x,label in GATES]
    pending=next(((x,label) for x,label in scaled if x>elapsed),None)
    return {'elapsed_minutes':round(elapsed,2),'remaining_minutes':round(min(minutes,max(0,minutes-elapsed)),2),'duration_minutes':minutes,'next_gate':pending,'state':'NOT_STARTED' if elapsed<0 else 'ENDED' if elapsed>=minutes else 'RUNNING'}


def git_state(root):
    def read(args):
        try:
            p=subprocess.run(['git','-C',str(root),*args],capture_output=True,text=True,timeout=5)
            return p.stdout.strip() if p.returncode==0 else None
        except (OSError,subprocess.TimeoutExpired): return None
    return {'sha':read(['rev-parse','HEAD']),'branch':read(['branch','--show-current']),'dirty':(lambda s: None if s is None else bool(s))(read(['status','--porcelain','--untracked-files=all','--ignore-submodules=none']))}


def load_checks(root, config, raw=None):
    data=json.loads(Path(config).read_bytes() if raw is None else raw)
    checks=data.get('checks') if isinstance(data,dict) else None
    if not isinstance(checks,list) or not checks: raise ValueError('Configuração precisa de checks não vazios; configure os testes reais do produto.')
    names=set(); result=[]
    for c in checks:
        if not isinstance(c,dict): raise ValueError('Check deve ser objeto')
        name=c.get('name'); argv=c.get('argv'); timeout=c.get('timeout_seconds',60)
        if isinstance(name,str) and name.startswith('EXEMPLO-'): raise ValueError('Substitua checks EXEMPLO pelos comandos reais do produto.')
        if not isinstance(name,str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,80}',name) or name in names: raise ValueError('Nome de check inválido ou duplicado')
        if not isinstance(argv,list) or not argv or not all(isinstance(a,str) and a for a in argv): raise ValueError(f'{name}: argv deve ser lista de strings, sem shell implícito')
        if not isinstance(timeout,(int,float)) or isinstance(timeout,bool) or not math.isfinite(timeout) or not 0<timeout<=3600: raise ValueError(f'{name}: timeout inválido')
        directory=c.get('cwd','.')
        if not isinstance(directory,str) or not directory: raise ValueError(f'{name}: cwd inválido')
        cwd=(root/directory).resolve()
        if not cwd.is_relative_to(root.resolve()) or not cwd.is_dir(): raise ValueError(f'{name}: cwd deve existir dentro do projeto')
        names.add(name); result.append((name,argv,cwd,timeout))
    return result


def repository_root(path):
    root=Path(path).resolve()
    try:
        actual=Path(subprocess.check_output(['git','-C',str(root),'rev-parse','--show-toplevel'],text=True,stderr=subprocess.DEVNULL,timeout=5).strip()).resolve()
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError) as exc:
        raise ValueError('Informe a raiz de um checkout Git válido') from exc
    if actual!=root: raise ValueError('Informe a raiz Git exata, não um subdiretório')
    return root


def verify(root, config, task, budget, output_root=None):
    root=Path(root).resolve()
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,80}',task): raise ValueError('ID inválido')
    if not math.isfinite(budget) or budget<=0: raise ValueError('Budget deve ser finito e positivo em segundos')
    checks=load_checks(root,Path(config).resolve())
    before=git_state(root)
    # Logs ficam no kit quando o produto é um checkout separado.
    output_root=Path(output_root or root).resolve()
    run=output_root/'.engineering/local/verification'/f'{task}-{datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")}'
    run.mkdir(parents=True,exist_ok=False)
    deadline=time.monotonic()+budget; results=[]
    for name,argv,cwd,timeout in checks:
        remain=deadline-time.monotonic(); log=run/f'{name}.log'; started=time.monotonic()
        item={'name':name,'argv':argv,'cwd':str(cwd.relative_to(root)),'log':log.name,'exit_code':None}
        if remain<=0: item['status']='NOT_RUN_BUDGET'; item['log']=None
        else:
            try:
                with log.open('wb') as stream:
                    p=subprocess.run(argv,cwd=cwd,stdout=stream,stderr=subprocess.STDOUT,timeout=min(timeout,remain),shell=False)
                item['exit_code']=p.returncode; item['status']='PASS' if p.returncode==0 else 'FAIL'
            except subprocess.TimeoutExpired: item['status']='TIMEOUT'
            except OSError as e:
                item['status']='ERROR'; log.write_text(str(e),encoding='utf-8')
        item['elapsed_seconds']=round(time.monotonic()-started,3); results.append(item)
        print(f'{name}: {item["status"]}')
    success=all(c['status']=='PASS' for c in results)
    report={'task':task,'timestamp_utc':datetime.now(timezone.utc).isoformat(),'git_before':before,'git_after':git_state(root),'checks':results,'command_status':'PASS' if success else 'FAIL','note':'Timeout limita o processo direto, não todos os filhos. PASS de comandos não prova requisitos. Logs locais podem conter segredos; não publicar.'}
    (run/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'Relatório local: {run.relative_to(output_root)} / report.json')
    return (0 if success else 1), report


def round_info(start, requested, minutes=240, now=None):
    if not math.isfinite(requested) or requested <= 0:
        raise ValueError('Rodada precisa de minutos finitos e positivos')
    info=clock_info(start,minutes,now)
    elapsed=info['elapsed_minutes']; gate=info['next_gate']
    freeze=round(195*minutes/240); delivery=round(220*minutes/240)
    if info['state']!='RUNNING':
        mode=info['state']; effective=0
    else:
        mode='DELIVERY' if elapsed>=delivery else 'STABILIZE' if elapsed>=freeze else 'BUILD'
        effective=max(0,min(requested,info['remaining_minutes'],(gate[0]-elapsed-3) if gate else 0))
    return {**info,'requested_minutes':requested,'effective_minutes':math.floor(effective*100)/100,
            'mode':mode,'note':'Janela até o próximo gate menos 3 min de handoff. Humano supervisiona; não controla sessão.'}


def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('doctor')
    c=sub.add_parser('clock'); c.add_argument('--start',required=True); c.add_argument('--minutes',type=int,default=240)
    t=sub.add_parser('round'); t.add_argument('--start',required=True); t.add_argument('--requested',type=float,required=True); t.add_argument('--minutes',type=int,default=240)
    v=sub.add_parser('verify'); v.add_argument('--config',required=True,type=Path); v.add_argument('--task',required=True); v.add_argument('--budget',type=float,default=120); v.add_argument('--repo',type=Path,help='Raiz Git do produto, se separado do kit')
    a=p.parse_args()
    try:
        if a.cmd=='doctor': return doctor()
        if a.cmd=='clock': print(json.dumps(clock_info(a.start,a.minutes),ensure_ascii=False,indent=2)); return 0
        if a.cmd=='round': print(json.dumps(round_info(a.start,a.requested,a.minutes),ensure_ascii=False,indent=2)); return 0
        return verify(repository_root(a.repo) if a.repo else ROOT,a.config.resolve(),a.task,a.budget,output_root=ROOT)[0]
    except (ValueError,OSError,TypeError) as e:
        print(f'ERRO: {e}',file=sys.stderr); return 2

if __name__=='__main__': sys.exit(main())
