"""اختبارات المحرك: قواعد الترجيح، علامات الخطر، وسلامة الجدول."""

import unittest

from tashkhees.data import CONDITIONS, RED_FLAGS, SYMPTOMS
from tashkhees.engine import Profile, confidence_label, rank, red_flags, score_conditions


class RankingTests(unittest.TestCase):
    def test_top_score_is_hundred(self):
        results = rank(["fever", "dry_cough", "loss_smell", "fatigue"])
        self.assertTrue(results)
        self.assertAlmostEqual(results[0].score, 100.0, places=1)

    def test_scores_descend(self):
        results = rank(["fever", "dry_cough", "sore_throat", "headache"])
        scores = [r.score for r in results]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_covid_case_ranks_first(self):
        top = score_conditions(
            ["fever", "dry_cough", "loss_smell", "fatigue", "headache"],
            Profile(age=28, sex="male", duration="acute"),
        )[0]
        self.assertEqual(top.condition_id, "covid")

    def test_flu_case_ranks_first(self):
        top = score_conditions(
            ["fever", "body_ache", "chills", "fatigue"],
            Profile(age=30, sex="male", duration="acute"),
        )[0]
        self.assertEqual(top.condition_id, "flu")

    def test_no_symptoms_gives_nothing(self):
        self.assertEqual(rank([]), [])
        self.assertEqual(score_conditions([], Profile()), [])

    def test_unknown_symptom_ids_are_ignored(self):
        self.assertEqual(rank(["not_a_symptom"]), [])

    def test_matching_symptom_raises_raw_score(self):
        base = {r.condition_id: r.raw for r in rank(["burning_urine"])}
        more = {r.condition_id: r.raw for r in rank(["burning_urine", "frequent_urine"])}
        self.assertGreater(more["uti"], base["uti"])

    def test_extra_symptoms_can_flip_the_ranking(self):
        uti_first = rank(["burning_urine", "frequent_urine"])
        stone_first = rank(["flank_pain", "blood_urine", "nausea", "vomiting"])
        self.assertEqual(uti_first[0].condition_id, "uti")
        self.assertEqual(stone_first[0].condition_id, "kidney_stone")

    def test_urgent_condition_is_not_buried(self):
        top = rank(["neck_stiffness", "fever", "photophobia", "headache"])
        self.assertEqual(top[0].condition_id, "meningitis")

    def test_sex_fit_moves_uti(self):
        female = {r.condition_id: r.raw for r in rank(["burning_urine", "frequent_urine"], Profile(sex="female"))}
        male = {r.condition_id: r.raw for r in rank(["burning_urine", "frequent_urine"], Profile(sex="male"))}
        self.assertGreater(female["uti"], male["uti"])

    def test_age_fit_penalises_out_of_range(self):
        adult = {r.condition_id: r.raw for r in rank(["heartburn", "bloating"], Profile(age=40))}
        child = {r.condition_id: r.raw for r in rank(["heartburn", "bloating"], Profile(age=6))}
        self.assertGreater(adult["gerd"], child["gerd"])

    def test_duration_fit_prefers_matching_pattern(self):
        chronic = {r.condition_id: r.raw for r in rank(["sneezing", "runny_nose"], Profile(duration="chronic"))}
        acute = {r.condition_id: r.raw for r in rank(["sneezing", "runny_nose"], Profile(duration="acute"))}
        self.assertGreater(chronic["allergic_rhinitis"], acute["allergic_rhinitis"])

    def test_confidence_labels(self):
        strong = score_conditions(["fever", "dry_cough", "loss_smell", "fatigue"])
        self.assertIn("قوي", confidence_label(strong))
        self.assertEqual(confidence_label([]), "مفيش تطابق كافي")


class RedFlagTests(unittest.TestCase):
    def test_cardiac_flag(self):
        flags = red_flags(["chest_pain", "shortness_breath"])
        self.assertEqual([f["id"] for f in flags], ["cardiac"])
        self.assertEqual(flags[0]["level"], "emergency")

    def test_no_flag_for_benign_pair(self):
        self.assertEqual(red_flags(["runny_nose", "sneezing"]), [])

    def test_meningitis_flag_needs_both(self):
        self.assertEqual(red_flags(["neck_stiffness"]), [])
        self.assertEqual([f["id"] for f in red_flags(["neck_stiffness", "fever"])], ["meningitis"])


class DataIntegrityTests(unittest.TestCase):
    def test_every_condition_symptom_exists(self):
        for cond in CONDITIONS:
            for symptom_id in cond["symptoms"]:
                self.assertIn(symptom_id, SYMPTOMS, f"{cond['id']} يشاور على عرض مش موجود")

    def test_condition_ids_unique(self):
        ids = [c["id"] for c in CONDITIONS]
        self.assertEqual(len(ids), len(set(ids)))

    def test_red_flag_symptoms_exist(self):
        for flag in RED_FLAGS:
            for symptom_id in flag["requires"]:
                self.assertIn(symptom_id, SYMPTOMS)

    def test_weights_are_positive(self):
        for cond in CONDITIONS:
            for symptom_id, weight in cond["symptoms"].items():
                self.assertGreaterEqual(weight, 0, f"{cond['id']}/{symptom_id}")


if __name__ == "__main__":
    unittest.main()
