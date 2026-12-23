import json
import unittest
from pathlib import Path

class TestCourseRepo(unittest.TestCase):
    def test_card_json_contract(self):
        card = json.loads(Path("model/card.json").read_text(encoding="utf-8"))
        self.assertEqual(card["target_service"], "pet-service")
        self.assertEqual(card["next_course"], "devops-for-ai-ml-systems")
        self.assertTrue(card["offline_default"])

    def test_core_files_exist(self):
        for p in [
            "README.md", "START-HERE.md", "LEARN-TOGETHER.md",
            "COURSE_MAP.md", "PROGRESS.md", "GLOSSARY.md",
            "CHANGELOG.md", "LICENSE", "SECURITY.md",
        ]:
            self.assertTrue(Path(p).exists(), f"Missing {p}")

if __name__ == "__main__":
    unittest.main()
