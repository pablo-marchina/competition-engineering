#!/usr/bin/env python3
"""Checagem offline do repositório de skills.

Confere o formato de cada skill e agente, os manifestos do plugin e se o
README lista exatamente as skills e os agentes que existem. Sem rede e sem
dependências fora da biblioteca padrão.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
# Comandos nativos do Claude Code que uma skill não deve sombrear.
RESERVED = {"review", "init", "security-review", "code-review", "simplify", "loop", "schedule",
            "run", "compact", "clear", "help", "config", "memory", "agents", "skills", "plugin"}
MODELS = {"haiku", "sonnet", "opus"}
EFFORTS = {"low", "medium", "high"}


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        raise ValueError(f"frontmatter ausente: {path.relative_to(ROOT)}")
    header, body = text[4:].split("\n---\n", 1)
    fields = dict(line.split(": ", 1) for line in header.splitlines() if ": " in line)
    return fields, body.strip()


def skills(root=ROOT):
    return sorted(p.parent.name for p in (root / "skills").glob("*/SKILL.md"))


def agents(root=ROOT):
    return sorted(p.stem for p in (root / "agents").glob("*.md"))


def check(root=ROOT):
    errors = []
    readme = (root / "README.md").read_text(encoding="utf-8")

    for name in skills(root):
        path = root / "skills" / name / "SKILL.md"
        try:
            fields, body = frontmatter(path)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        if fields.get("name") != name:
            errors.append(f"skill {name}: o campo name deve ser igual ao nome da pasta")
        if not NAME.fullmatch(name) or len(name) > 64:
            errors.append(f"skill {name}: nome fora do padrão kebab-case")
        if name in RESERVED:
            errors.append(f"skill {name}: nome colide com comando nativo do Claude Code")
        description = fields.get("description", "")
        if not description or len(description) > 1024:
            errors.append(f"skill {name}: description vazia ou maior que 1024 caracteres")
        if not body:
            errors.append(f"skill {name}: corpo vazio")
        if fields.get("model") and fields["model"] not in MODELS:
            errors.append(f"skill {name}: model inválido")
        if fields.get("effort") and fields["effort"] not in EFFORTS:
            errors.append(f"skill {name}: effort inválido")
        for ref in re.findall(r"`(templates/[^`]+)`", body):
            if not (path.parent / ref).is_file():
                errors.append(f"skill {name}: arquivo citado não existe: {ref}")
        if f"(skills/{name}/SKILL.md)" not in readme:
            errors.append(f"README não lista a skill {name}")

    for name in agents(root):
        path = root / "agents" / f"{name}.md"
        try:
            fields, body = frontmatter(path)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        if fields.get("name") != name or not NAME.fullmatch(name):
            errors.append(f"agente {name}: name inválido ou diferente do arquivo")
        if not fields.get("description") or not body:
            errors.append(f"agente {name}: description ou corpo vazio")
        if fields.get("model") not in MODELS or fields.get("effort") not in EFFORTS:
            errors.append(f"agente {name}: model ou effort inválido")
        tools = {t.strip() for t in fields.get("tools", "").split(",")}
        if tools & {"Edit", "Write", "Bash", "NotebookEdit"}:
            errors.append(f"agente {name}: agentes deste repositório são somente leitura")
        if f"(agents/{name}.md)" not in readme:
            errors.append(f"README não lista o agente {name}")

    for listed in re.findall(r"\(skills/([^/)]+)/SKILL\.md\)", readme):
        if listed not in skills(root):
            errors.append(f"README lista a skill {listed}, que não existe")
    for listed in re.findall(r"\(agents/([^/)]+)\.md\)", readme):
        if listed not in agents(root):
            errors.append(f"README lista o agente {listed}, que não existe")

    try:
        plugin = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        market = json.loads((root / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        if plugin.get("name") not in {p.get("name") for p in market.get("plugins", [])}:
            errors.append("marketplace.json não lista o plugin de plugin.json")
    except (OSError, ValueError) as exc:
        errors.append(f"manifesto do plugin inválido: {exc}")

    return errors


def main():
    errors = check()
    print(f"{len(skills())} skills, {len(agents())} agentes")
    for error in errors:
        print("ERRO:", error)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
