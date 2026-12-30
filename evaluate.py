"""تقييم المحرك على حالات مكتوبة يدويًا (vignettes).

كل حالة: أعراض + سن + جنس + مدة + الحالة المتوقعة. السكربت بيطبع ترتيب
الحالة المتوقعة في كل حالة، ونسبة اللي طلع الأول ونسبة اللي طلع في أول ٣.

    python evaluate.py
"""

from tashkhees.engine import Profile, rank

CASES = [
    ("covid", 28, "male", "acute", ["fever", "dry_cough", "loss_smell", "fatigue", "headache"]),
    ("flu", 30, "male", "acute", ["fever", "body_ache", "chills", "fatigue"]),
    ("cold", 22, "female", "acute", ["runny_nose", "sneezing", "sore_throat", "blocked_nose"]),
    ("sinusitis", 35, "male", "subacute", ["facial_pain", "blocked_nose", "headache", "runny_nose"]),
    ("allergic_rhinitis", 24, "female", "chronic", ["sneezing", "runny_nose", "itching", "blocked_nose"]),
    ("strep_throat", 12, "female", "acute", ["sore_throat", "fever", "white_patches", "swollen_tonsils", "swollen_glands"]),
    ("bronchitis", 45, "male", "subacute", ["productive_cough", "cough", "fatigue", "wheezing"]),
    ("pneumonia", 62, "male", "acute", ["fever", "productive_cough", "shortness_breath", "chest_pain", "chills"]),
    ("asthma", 21, "female", "acute", ["wheezing", "shortness_breath", "cough"]),
    ("migraine", 26, "female", "any", ["headache", "photophobia", "nausea", "aura"]),
    ("tension_headache", 33, "male", "chronic", ["headache", "fatigue", "neck_stiffness"]),
    ("gastroenteritis", 19, "male", "acute", ["diarrhea", "vomiting", "abdominal_pain", "nausea"]),
    ("food_poisoning", 27, "female", "acute", ["vomiting", "diarrhea", "abdominal_pain", "nausea"]),
    ("gerd", 41, "male", "chronic", ["heartburn", "bloating", "nausea"]),
    ("uti", 29, "female", "acute", ["burning_urine", "frequent_urine"]),
    ("kidney_stone", 38, "male", "acute", ["flank_pain", "blood_urine", "nausea", "vomiting"]),
    ("anemia", 31, "female", "chronic", ["fatigue", "pallor", "dizziness", "palpitations"]),
    ("hypothyroid", 48, "female", "chronic", ["fatigue", "constipation", "pallor", "joint_pain"]),
    ("diabetes", 52, "male", "chronic", ["excessive_thirst", "frequent_urine", "weight_loss", "fatigue"]),
    ("hepatitis_a", 23, "male", "subacute", ["fever", "fatigue", "nausea", "loss_appetite", "abdominal_pain"]),
    ("heart_attack", 58, "male", "acute", ["chest_pain", "shortness_breath", "nausea", "palpitations"]),
    ("meningitis", 19, "female", "acute", ["neck_stiffness", "fever", "photophobia", "headache"]),
]


def main():
    top1 = top3 = 0
    rows = []
    for expected, age, sex, duration, symptoms in CASES:
        ranked = rank(symptoms, Profile(age=age, sex=sex, duration=duration))
        ids = [r.condition_id for r in ranked]
        position = ids.index(expected) + 1 if expected in ids else None
        top1 += position == 1
        top3 += position is not None and position <= 3
        rows.append((expected, position, ids[0] if ids else "-", len(symptoms)))

    print(f"{'الحالة المتوقعة':<20}{'ترتيبها':>10}{'الأول في القائمة':>22}")
    for expected, position, first, _ in rows:
        print(f"{expected:<20}{(position or 'خارج القائمة'):>10}{first:>22}")
    total = len(CASES)
    print()
    print(f"طلع الأول: {top1}/{total} = {100 * top1 / total:.1f}%")
    print(f"طلع في أول ٣: {top3}/{total} = {100 * top3 / total:.1f}%")


if __name__ == "__main__":
    main()
