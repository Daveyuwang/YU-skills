from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


def guide(path):
    text = (ROOT / path).read_text(encoding="utf-8").replace("**", "")
    return " ".join(text.lower().split())


class ResearchGuidance(unittest.TestCase):
    def test_ablation_scope_across_independent_installs(self):
        for path in (
            "docs/personal-defaults.md",
            "skills/efficiency-pareto/SKILL.md",
            "skills/research-ideas/SKILL.md",
            "skills/research-ideas/references/implementation-planning.md",
            "skills/research-loop/SKILL.md",
            "skills/research-loop/references/novelty.md",
            "skills/research-integrity/references/experimental-evidence.md",
            "skills/research-writing/references/experiments-writing.md",
        ):
            with self.subTest(path=path):
                text = guide(path)
                self.assertIn("each remaining method component", text)
                self.assertIn("heuristics", text)
                self.assertIn("benchmark-specific rules", text)
                self.assertNotIn("each claimed component", text)

    def test_full_study_coverage(self):
        for path in (
            "skills/efficiency-pareto/SKILL.md",
            "skills/research-ideas/SKILL.md",
            "skills/research-loop/references/start.md",
            "skills/research-integrity/references/experimental-evidence.md",
            "skills/research-writing/references/experiments-writing.md",
        ):
            with self.subTest(path=path):
                text = guide(path)
                self.assertRegex(text, r"two distinct,? (established )?benchmarks")
                self.assertIn("4–5", text)
                self.assertRegex(text, r"two (model sizes|parameter scales)")
                self.assertRegex(text, r"training-free llm.{0,100}two (different model )?providers")

    def test_core_idea_in_examples_and_guides(self):
        for name in ("introduction-examples", "method-examples", "pipeline-introduction", "method-writing"):
            with self.subTest(name=name):
                text = guide(f"skills/research-writing/references/{name}.md")
                self.assertRegex(text, r"(key idea|core idea|core contribution|central idea) in one (natural )?sentence")
                self.assertNotRegex(text, r"(key idea|core idea|core contribution).{0,15}one or two sentences")
