import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from helpers import write_sample_library, write_skill
from skills_library.cli import main


class CliTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.skills = write_sample_library(Path(self.tmp.name) / "skills")

    def run_cli(self, *argv):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = main(["--skills-dir", str(self.skills), *argv])
        return code, stdout.getvalue(), stderr.getvalue()


class TestListAndShow(CliTestCase):
    def test_list_all(self):
        code, out, _ = self.run_cli("list")
        self.assertEqual(code, 0)
        self.assertIn("unit-test-generation", out)
        self.assertIn("flutter-screen-design", out)
        self.assertIn("3 total", out)

    def test_list_by_category(self):
        code, out, _ = self.run_cli("list", "--category", "testing")
        self.assertEqual(code, 0)
        self.assertIn("unit-test-generation", out)
        self.assertNotIn("flutter-screen-design", out)

    def test_list_unknown_category_is_not_found(self):
        code, _, err = self.run_cli("list", "--category", "security")
        self.assertEqual(code, 1)
        self.assertIn("security", err)

    def test_skills_dir_after_subcommand(self):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            code = main(["list", "--skills-dir", str(self.skills)])
        self.assertEqual(code, 0)
        self.assertIn("unit-test-generation", stdout.getvalue())

    def test_show_skill(self):
        code, out, _ = self.run_cli("show", "unit-test-generation")
        self.assertEqual(code, 0)
        self.assertIn("## Workflow", out)
        self.assertIn("pytest", out)

    def test_show_missing_skill(self):
        code, _, err = self.run_cli("show", "no-such-skill")
        self.assertEqual(code, 1)
        self.assertIn("not found", err)


class TestSearchAndRecommend(CliTestCase):
    def test_search_hit(self):
        code, out, _ = self.run_cli("search", "flutter")
        self.assertEqual(code, 0)
        self.assertIn("flutter-screen-design", out)

    def test_search_multiword(self):
        code, out, _ = self.run_cli("search", "mobile", "layout")
        self.assertEqual(code, 0)
        self.assertIn("flutter-screen-design", out)

    def test_search_no_match(self):
        code, _, _ = self.run_cli("search", "kubernetes")
        self.assertEqual(code, 1)

    def test_recommend(self):
        code, out, _ = self.run_cli(
            "recommend", "write unit tests and add test coverage"
        )
        self.assertEqual(code, 0)
        self.assertIn("unit-test-generation", out)
        self.assertIn("score=", out)

    def test_recommend_no_match(self):
        code, _, _ = self.run_cli("recommend", "cook a lentil soup")
        self.assertEqual(code, 1)

    def test_recommend_bad_limit_is_bad_input(self):
        code, _, _ = self.run_cli("recommend", "write tests", "--limit", "0")
        self.assertEqual(code, 2)


class TestValidateAndBuild(CliTestCase):
    def test_validate_valid_library(self):
        code, out, _ = self.run_cli("validate")
        self.assertEqual(code, 0)
        self.assertIn("Validation passed", out)

    def test_validate_broken_library(self):
        write_skill(
            self.skills,
            "testing",
            "broken-skill",
            omit_fields=("triggers",),
        )
        code, out, _ = self.run_cli("validate")
        self.assertEqual(code, 1)
        self.assertIn("triggers", out)
        self.assertIn("Validation failed", out)

    def test_build_catalog_default_location(self):
        code, out, _ = self.run_cli("build-catalog")
        self.assertEqual(code, 0)
        target = Path(self.tmp.name) / "catalog.json"
        self.assertTrue(target.is_file())
        data = json.loads(target.read_text(encoding="utf-8"))
        self.assertEqual(data["total_skills"], 3)
        self.assertIn("catalog.json", out)

    def test_build_catalog_custom_output(self):
        target = Path(self.tmp.name) / "custom.json"
        code, _, _ = self.run_cli("build-catalog", "--output", str(target))
        self.assertEqual(code, 0)
        self.assertTrue(target.is_file())


class TestBadInput(CliTestCase):
    def test_no_command_is_bad_input(self):
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            code = main([])
        self.assertEqual(code, 2)

    def test_missing_skills_dir(self):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = main(
                ["--skills-dir", str(Path(self.tmp.name) / "nope"), "list"]
            )
        self.assertEqual(code, 1)
        self.assertIn("No skills found", stderr.getvalue())


if __name__ == "__main__":
    unittest.main()
