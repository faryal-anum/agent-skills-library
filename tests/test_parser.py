import tempfile
import unittest
from pathlib import Path

from helpers import SECTIONS, skill_text, write_skill
from skills_library.parser import (
    extract_sections,
    parse_frontmatter,
    parse_skill_file,
    parse_skill_text,
)


class TestParseSkillFile(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.skills = Path(self.tmp.name) / "skills"

    def test_parses_all_frontmatter_fields(self):
        path = write_skill(self.skills, "testing", "unit-test-generation")
        skill = parse_skill_file(path)
        self.assertEqual(skill.name, "unit-test-generation")
        self.assertEqual(skill.category, "testing")
        self.assertEqual(skill.version, "1.0.0")
        self.assertEqual(skill.tags, ["testing", "pytest"])
        self.assertEqual(
            skill.triggers, ["write unit tests", "add test coverage"]
        )
        self.assertIn("unit tests", skill.description)
        self.assertEqual(skill.path, path)

    def test_extracts_all_six_sections(self):
        path = write_skill(self.skills, "testing", "unit-test-generation")
        skill = parse_skill_file(path)
        self.assertEqual(list(skill.sections), list(SECTIONS))
        self.assertIn("workflow", skill.section("Workflow").lower())

    def test_section_lookup_is_case_insensitive(self):
        skill = parse_skill_text(skill_text())
        self.assertEqual(skill.section("when TO use"), skill.section("When to use"))
        self.assertEqual(skill.section("No such heading"), "")

    def test_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            parse_skill_file(self.skills / "nope" / "SKILL.md")


class TestFrontmatterEdgeCases(unittest.TestCase):
    def test_quoted_scalars_and_quoted_list_items(self):
        text = (
            "---\n"
            'name: "quoted-name"\n'
            "description: 'A quoted description here.'\n"
            "category: testing\n"
            "version: 0.2.1\n"
            'tags: ["unit tests", pytest]\n'
            "triggers: []\n"
            "---\n\n## Workflow\nDo it.\n"
        )
        skill = parse_skill_text(text)
        self.assertEqual(skill.name, "quoted-name")
        self.assertEqual(skill.description, "A quoted description here.")
        self.assertEqual(skill.tags, ["unit tests", "pytest"])
        self.assertEqual(skill.triggers, [])

    def test_block_list_frontmatter(self):
        text = (
            "---\nname: blocky\ndescription: Block list example skill.\n"
            "category: research\nversion: 1.0.0\n"
            "tags:\n  - research\n  - papers\n"
            "triggers:\n  - summarise a paper\n"
            "---\n\n## Workflow\nRead.\n"
        )
        skill = parse_skill_text(text)
        self.assertEqual(skill.tags, ["research", "papers"])
        self.assertEqual(skill.triggers, ["summarise a paper"])

    def test_description_with_colon_survives(self):
        text = skill_text(description="Note: this description has a colon in it.")
        skill = parse_skill_text(text)
        self.assertEqual(
            skill.description, "Note: this description has a colon in it."
        )

    def test_no_frontmatter_gives_empty_fields_but_keeps_sections(self):
        skill = parse_skill_text("## Workflow\nJust do the thing.\n")
        self.assertEqual(skill.name, "")
        self.assertEqual(skill.tags, [])
        self.assertIn("Just do the thing.", skill.section("Workflow"))

    def test_unclosed_frontmatter_is_not_treated_as_frontmatter(self):
        data, body = parse_frontmatter("---\nname: broken\nno closing fence\n")
        self.assertEqual(data, {})
        self.assertIn("name: broken", body)

    def test_single_value_tag_becomes_one_item_list(self):
        text = skill_text().replace("tags: [testing, pytest]", "tags: testing")
        self.assertEqual(parse_skill_text(text).tags, ["testing"])

    def test_extra_frontmatter_keys_are_preserved(self):
        text = skill_text().replace(
            "version: 1.0.0", "version: 1.0.0\nauthor: someone"
        )
        skill = parse_skill_text(text)
        self.assertEqual(skill.frontmatter["author"], "someone")
        self.assertEqual(skill.version, "1.0.0")


class TestExtractSections(unittest.TestCase):
    def test_level_three_headings_stay_inside_section(self):
        body = "## Workflow\nStep one.\n\n### Detail\nMore.\n\n## Pitfalls\nCareful.\n"
        sections = extract_sections(body)
        self.assertIn("### Detail", sections["Workflow"])
        self.assertEqual(sections["Pitfalls"], "Careful.")

    def test_text_before_first_heading_is_ignored(self):
        sections = extract_sections("Intro paragraph.\n\n## Inputs\nA file.\n")
        self.assertEqual(list(sections), ["Inputs"])

    def test_empty_body(self):
        self.assertEqual(extract_sections(""), {})


if __name__ == "__main__":
    unittest.main()
