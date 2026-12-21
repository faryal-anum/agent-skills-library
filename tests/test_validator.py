import tempfile
import unittest
from pathlib import Path

from helpers import SECTIONS, write_sample_library, write_skill
from skills_library.validator import validate_library


class ValidatorTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.skills = Path(self.tmp.name) / "skills"

    def errors(self, issues):
        return [i for i in issues if i.severity == "error"]

    def messages(self, issues):
        return " | ".join(i.message for i in issues)


class TestValidLibrary(ValidatorTestCase):
    def test_sample_library_is_valid(self):
        write_sample_library(self.skills)
        self.assertEqual(validate_library(self.skills), [])

    def test_valid_cross_references_pass(self):
        write_skill(
            self.skills,
            "testing",
            "unit-test-generation",
            extra_body="Pairs well with `skill:flaky-test-triage` and [[flaky-test-triage]].",
        )
        write_skill(self.skills, "testing", "flaky-test-triage")
        self.assertEqual(self.errors(validate_library(self.skills)), [])

    def test_plain_backtick_words_are_not_cross_references(self):
        write_skill(
            self.skills,
            "testing",
            "unit-test-generation",
            extra_body="Run `pytest` and check the `coverage` output.",
        )
        self.assertEqual(self.errors(validate_library(self.skills)), [])


class TestSeededErrors(ValidatorTestCase):
    def test_missing_directory(self):
        issues = validate_library(Path(self.tmp.name) / "nope")
        self.assertEqual(len(self.errors(issues)), 1)

    def test_empty_directory(self):
        self.skills.mkdir(parents=True)
        issues = validate_library(self.skills)
        self.assertIn("no skill files", self.messages(issues))

    def test_missing_frontmatter_field(self):
        write_skill(
            self.skills,
            "testing",
            "unit-test-generation",
            omit_fields=("description",),
        )
        issues = validate_library(self.skills)
        self.assertIn("description", self.messages(self.errors(issues)))

    def test_empty_tags_and_triggers(self):
        write_skill(
            self.skills, "testing", "unit-test-generation", tags=(), triggers=()
        )
        messages = self.messages(self.errors(validate_library(self.skills)))
        self.assertIn("tags", messages)
        self.assertIn("triggers", messages)

    def test_bad_name_not_kebab_case(self):
        write_skill(
            self.skills,
            "testing",
            "unit-test-generation",
            name="Unit_Test Generation",
        )
        messages = self.messages(self.errors(validate_library(self.skills)))
        self.assertIn("kebab-case", messages)

    def test_name_must_match_folder(self):
        write_skill(
            self.skills, "testing", "unit-test-generation", name="other-name"
        )
        messages = self.messages(self.errors(validate_library(self.skills)))
        self.assertIn("does not match folder", messages)

    def test_category_must_match_parent_folder(self):
        write_skill(
            self.skills,
            "testing",
            "unit-test-generation",
            category="security",
        )
        messages = self.messages(self.errors(validate_library(self.skills)))
        self.assertIn("does not match parent folder", messages)

    def test_bad_version(self):
        write_skill(
            self.skills, "testing", "unit-test-generation", version="v1"
        )
        messages = self.messages(self.errors(validate_library(self.skills)))
        self.assertIn("semver", messages)

    def test_missing_section(self):
        sections = {h: "Content." for h in SECTIONS if h != "Pitfalls"}
        write_skill(
            self.skills, "testing", "unit-test-generation", sections=sections
        )
        messages = self.messages(self.errors(validate_library(self.skills)))
        self.assertIn("Pitfalls", messages)

    def test_empty_section(self):
        sections = {h: "Content." for h in SECTIONS}
        sections["Workflow"] = ""
        write_skill(
            self.skills, "testing", "unit-test-generation", sections=sections
        )
        messages = self.messages(self.errors(validate_library(self.skills)))
        self.assertIn("Workflow", messages)

    def test_duplicate_skill_names(self):
        write_skill(self.skills, "testing", "unit-test-generation")
        write_skill(
            self.skills,
            "code-quality",
            "unit-test-generation",
            category="code-quality",
        )
        messages = self.messages(self.errors(validate_library(self.skills)))
        self.assertIn("duplicate", messages)

    def test_broken_skill_reference(self):
        write_skill(
            self.skills,
            "testing",
            "unit-test-generation",
            extra_body="See also `skill:no-such-skill`.",
        )
        messages = self.messages(self.errors(validate_library(self.skills)))
        self.assertIn("broken cross-reference", messages)
        self.assertIn("no-such-skill", messages)

    def test_broken_wiki_reference(self):
        write_skill(
            self.skills,
            "testing",
            "unit-test-generation",
            extra_body="See also [[ghost-skill]].",
        )
        messages = self.messages(self.errors(validate_library(self.skills)))
        self.assertIn("ghost-skill", messages)

    def test_unknown_category_is_a_warning_not_error(self):
        write_skill(self.skills, "cooking", "soup-making", category="cooking")
        issues = validate_library(self.skills)
        self.assertEqual(self.errors(issues), [])
        self.assertTrue(any(i.severity == "warning" for i in issues))


if __name__ == "__main__":
    unittest.main()
