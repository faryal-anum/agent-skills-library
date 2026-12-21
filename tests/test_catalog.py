import json
import tempfile
import unittest
from pathlib import Path

from helpers import write_sample_library, write_skill
from skills_library.catalog import Catalog, load_catalog, tokenize


class CatalogTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.skills = write_sample_library(Path(self.tmp.name) / "skills")
        self.catalog = load_catalog(self.skills)


class TestLoading(CatalogTestCase):
    def test_loads_all_skills_sorted_by_category_then_name(self):
        names = [s.name for s in self.catalog.all()]
        self.assertEqual(
            names,
            ["flutter-screen-design", "flaky-test-triage", "unit-test-generation"],
        )
        self.assertEqual(len(self.catalog), 3)

    def test_missing_directory_loads_empty(self):
        self.assertEqual(len(load_catalog(Path(self.tmp.name) / "nope")), 0)

    def test_categories_counts(self):
        self.assertEqual(
            self.catalog.categories(), {"mobile-ui": 1, "testing": 2}
        )

    def test_get_by_name_case_insensitive(self):
        self.assertEqual(
            self.catalog.get("UNIT-TEST-GENERATION").name, "unit-test-generation"
        )
        self.assertIsNone(self.catalog.get("does-not-exist"))


class TestFiltering(CatalogTestCase):
    def test_by_category(self):
        result = self.catalog.by_category("testing")
        self.assertEqual(len(result), 2)
        self.assertTrue(all(s.category == "testing" for s in result))

    def test_by_category_unknown_is_empty(self):
        self.assertEqual(self.catalog.by_category("security"), [])

    def test_by_tag(self):
        self.assertEqual(
            [s.name for s in self.catalog.by_tag("flutter")],
            ["flutter-screen-design"],
        )
        self.assertEqual(len(self.catalog.by_tag("TESTING")), 2)


class TestSearch(CatalogTestCase):
    def test_search_matches_name(self):
        results = self.catalog.search("flaky")
        self.assertEqual([s.name for s in results], ["flaky-test-triage"])

    def test_search_matches_tag_and_trigger(self):
        self.assertEqual(
            [s.name for s in self.catalog.search("pytest")],
            ["unit-test-generation"],
        )
        self.assertEqual(
            [s.name for s in self.catalog.search("mobile layout")],
            ["flutter-screen-design"],
        )

    def test_search_requires_all_terms(self):
        self.assertEqual(self.catalog.search("flaky flutter"), [])

    def test_search_empty_query(self):
        self.assertEqual(self.catalog.search(""), [])
        self.assertEqual(self.catalog.search("   "), [])

    def test_search_no_match(self):
        self.assertEqual(self.catalog.search("kubernetes"), [])

    def test_search_ranks_name_hit_above_description_hit(self):
        write_skill(
            self.skills,
            "research",
            "notes-organiser",
            description="Organise notes about flutter widgets and screens.",
            tags=("notes",),
            triggers=("organise notes",),
        )
        catalog = load_catalog(self.skills)
        results = catalog.search("flutter")
        self.assertEqual(results[0].name, "flutter-screen-design")


class TestRecommend(CatalogTestCase):
    def test_recommends_relevant_skill_first(self):
        results = self.catalog.recommend(
            "I want to write unit tests and add test coverage for my module"
        )
        self.assertTrue(results)
        self.assertEqual(results[0].skill.name, "unit-test-generation")
        self.assertGreater(results[0].score, 0)
        self.assertIn("test", results[0].matched_terms)

    def test_trigger_phrase_boosts_ranking(self):
        results = self.catalog.recommend("help me design a flutter screen")
        self.assertEqual(results[0].skill.name, "flutter-screen-design")

    def test_limit_is_respected(self):
        results = self.catalog.recommend("testing test flutter screen", limit=2)
        self.assertLessEqual(len(results), 2)

    def test_irrelevant_task_returns_nothing(self):
        self.assertEqual(self.catalog.recommend("cook a lentil soup"), [])

    def test_empty_task_returns_nothing(self):
        self.assertEqual(self.catalog.recommend(""), [])
        self.assertEqual(self.catalog.recommend("please write the"), [])

    def test_scores_are_sorted_descending(self):
        results = self.catalog.recommend("test testing flaky flutter screen")
        scores = [r.score for r in results]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_name_and_tag_hits_outweigh_description_hits(self):
        # "flutter" is a name+tag hit for one skill and only a
        # description word for the other.
        write_skill(
            self.skills,
            "research",
            "notes-organiser",
            description="Organise notes about flutter widgets.",
            tags=("notes",),
            triggers=("organise notes",),
        )
        catalog = load_catalog(self.skills)
        results = catalog.recommend("flutter")
        by_name = {r.skill.name: r.score for r in results}
        self.assertGreater(
            by_name["flutter-screen-design"], by_name["notes-organiser"]
        )


class TestCatalogDict(CatalogTestCase):
    def test_build_catalog_dict_shape(self):
        data = self.catalog.build_catalog_dict()
        self.assertEqual(data["total_skills"], 3)
        self.assertEqual(data["categories"], {"mobile-ui": 1, "testing": 2})
        entry = next(s for s in data["skills"] if s["name"] == "unit-test-generation")
        self.assertEqual(entry["tags"], ["testing", "pytest"])
        self.assertTrue(entry["path"].endswith("SKILL.md"))
        self.assertIn("Workflow", entry["sections"])

    def test_write_catalog_json_round_trips(self):
        target = Path(self.tmp.name) / "out" / "catalog.json"
        written = self.catalog.write_catalog_json(target)
        self.assertEqual(written, target)
        data = json.loads(target.read_text(encoding="utf-8"))
        self.assertEqual(data["total_skills"], 3)


class TestTokenize(unittest.TestCase):
    def test_tokenize_lowercases_and_drops_stopwords(self):
        self.assertEqual(
            tokenize("Write Unit-Tests for the Module!"),
            ["unit", "tests", "module"],
        )

    def test_empty_catalog_behaviour(self):
        catalog = Catalog([])
        self.assertEqual(catalog.all(), [])
        self.assertEqual(catalog.search("test"), [])
        self.assertEqual(catalog.recommend("write tests"), [])


if __name__ == "__main__":
    unittest.main()
