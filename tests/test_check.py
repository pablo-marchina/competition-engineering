"""Testes da checagem do repositório. Rodar com: python3 -m unittest discover -s tests -v"""
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts import check


class TestRepositorio(unittest.TestCase):
    def test_repositorio_atual_passa(self):
        self.assertEqual(check.check(), [])

    def test_manuais_declaram_invocacao_manual(self):
        for name in ("kickoff", "plan-work", "task-cycle", "team-sync", "improve", "deliver"):
            fields, _ = check.frontmatter(check.ROOT / "skills" / name / "SKILL.md")
            self.assertEqual(fields.get("disable-model-invocation"), "true", name)


class TestDeteccao(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        for item in ("skills", "agents", ".claude-plugin", "README.md"):
            src = check.ROOT / item
            (shutil.copytree if src.is_dir() else shutil.copy)(src, self.tmp / item)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_skill_fora_do_readme(self):
        nova = self.tmp / "skills" / "exemplo-novo"
        nova.mkdir()
        (nova / "SKILL.md").write_text("---\nname: exemplo-novo\ndescription: teste\n---\n\ncorpo\n")
        self.assertIn("README não lista a skill exemplo-novo", check.check(self.tmp))

    def test_readme_com_skill_inexistente(self):
        shutil.rmtree(self.tmp / "skills" / "demo")
        self.assertIn("README lista a skill demo, que não existe", check.check(self.tmp))

    def test_nome_diferente_da_pasta(self):
        path = self.tmp / "skills" / "demo" / "SKILL.md"
        path.write_text(path.read_text().replace("name: demo", "name: outra", 1))
        self.assertTrue(any("igual ao nome da pasta" in e for e in check.check(self.tmp)))

    def test_agente_com_escrita(self):
        path = self.tmp / "agents" / "explorer.md"
        path.write_text(path.read_text().replace("tools: Read, Grep, Glob", "tools: Read, Edit", 1))
        self.assertTrue(any("somente leitura" in e for e in check.check(self.tmp)))


if __name__ == "__main__":
    unittest.main()
