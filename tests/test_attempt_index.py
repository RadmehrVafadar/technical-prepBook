import re
import unittest
from pathlib import Path


class AttemptIndexTest(unittest.TestCase):
    def test_each_problem_folder_is_listed_once(self):
        archive = Path(__file__).resolve().parents[1] / "leetcode"
        folders = {
            record.parent.relative_to(archive).as_posix()
            for record in (archive / "questions").glob("*/*/*.md")
        }
        index = (archive / "README.md").read_text(encoding="utf-8")
        links = re.findall(r"\]\((?:\./)?(questions/[^)\n]+)\)", index)
        self.assertCountEqual(folders, [link.rstrip("/") for link in links])


if __name__ == "__main__":
    unittest.main()
