"""Offline release checks for the copyable prompt and the stand-alone files."""

import re
import unittest
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")
PROMPT = README.split("```text\n", 1)[1].split("```", 1)[0]


class PublishedFiles(unittest.TestCase):
    def test_prompt_pins_both_inputs(self):
        pins = re.findall(r"^([0-9a-f]{64})  (\S+)$", PROMPT, re.MULTILINE)
        paths = ["UNIVERSAL_RULES.md", "skills/project-rules/SKILL.md"]
        self.assertCountEqual([path for _, path in pins], paths)
        for digest, name in pins:
            with self.subTest(name=name):
                content = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
                self.assertEqual(
                    digest,
                    sha256(content).hexdigest(),
                    f"Review {name} and refresh its SHA-256 in the setup prompt",
                )

    def test_standalone_skill(self):
        skill = ROOT / "skills/project-rules/SKILL.md"
        preamble, header, body = skill.read_text(encoding="utf-8").split("---\n", 2)
        self.assertEqual(preamble, "")
        self.assertIn(f"name: {skill.parent.name}", header.splitlines())
        self.assertRegex(header, r"(?m)^description: \S")
        for file in (body, (ROOT / "UNIVERSAL_RULES.md").read_text(encoding="utf-8")):
            self.assertNotRegex(file, r"\]\((?!https?://)")

    def test_document_links(self):
        for doc in list(ROOT.glob("*.md")) + list((ROOT / "tests").glob("*.md")):
            for target in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if target.startswith(("http://", "https://")):
                    continue
                with self.subTest(doc=doc.name, target=target):
                    name, _, anchor = target.partition("#")
                    path = doc.parent / name if name else doc
                    self.assertTrue(path.is_file())
                    if anchor:
                        headings = re.findall(
                            r"^#+ (.+)$", path.read_text(encoding="utf-8"), re.MULTILINE
                        )
                        self.assertIn(
                            anchor, [h.lower().replace(" ", "-") for h in headings]
                        )
