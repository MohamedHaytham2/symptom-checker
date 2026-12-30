"""Language layer: English by default, Arabic as a real toggle.

Every string the app shows comes from here, so switching language changes the
whole window and nothing is left in the other language. Arabic is not a stub:
same content, same layout, right-to-left when it is on.
"""

from .data import CONDITIONS, RED_FLAGS, SYMPTOMS, SYMPTOM_GROUPS

LANGS = ("en", "ar")
DEFAULT_LANG = "en"

_lang = DEFAULT_LANG


def set_lang(lang):
    global _lang
    if lang not in LANGS:
        raise ValueError(f"unknown language: {lang}")
    _lang = lang
    return _lang


def get_lang():
    return _lang


def is_rtl():
    return _lang == "ar"


STRINGS = {
    "en": {
        "app_title": "Diagnose — symptom probability estimate",
        "brand": "Diagnose",
        "tagline": "Symptom probability estimate · an educational tool for personal use",
        "version": "v1.1",
        "patient_title": "Patient details",
        "label_age": "Age",
        "label_sex": "Sex",
        "label_duration": "Duration",
        "age_suffix": " yr",
        "sex_any": "Not specified",
        "sex_male": "Male",
        "sex_female": "Female",
        "duration_any": "Not specified",
        "duration_acute": "Under 3 days",
        "duration_subacute": "4 to 14 days",
        "duration_chronic": "Over 2 weeks",
        "symptom_title": "Select the symptoms you have",
        "symptom_search": "Search a symptom… (fever, cough)",
        "counter_tip": "Selected symptoms: {n}",
        "btn_diagnose": "Diagnose",
        "btn_clear": "Clear",
        "btn_demo": "Sample case",
        "result_title": "Result",
        "no_result": "No result yet",
        "note": ("This tool is educational: it compares your symptoms with a hand-written table. "
                 "It is not a medical diagnosis and not a substitute for a doctor. "
                 "If a red flag appears, act on it straight away."),
        "matched": "Matched",
        "missing": "Missing",
        "specialty": "Specialty",
        "footer": "Diagnose · MH©2027",
        "empty_no_symptoms": "No symptoms selected",
        "empty_pick": "Pick at least one symptom from the list, then press Diagnose.",
        "empty_no_match": "No close match for the selected symptoms. Try adding more symptoms.",
        "conf_strong": "Strong match between the symptoms and the top condition",
        "conf_medium": "Moderate match, other possibilities are close",
        "conf_weak": "Weak match, the symptoms are not enough",
        "conf_none": "Not enough to match",
        "lang_en": "EN",
        "lang_ar": "العربية",
        "sep": ", ",
    },
    "ar": {
        "app_title": "شخّص — تقدير احتمالات من الأعراض",
        "brand": "شخّص",
        "tagline": "تقدير احتمالات من الأعراض · أداة تعليمية للاستخدام الشخصي",
        "version": "v1.1",
        "patient_title": "بيانات المريض",
        "label_age": "السن",
        "label_sex": "الجنس",
        "label_duration": "مدة الشكوى",
        "age_suffix": " سنة",
        "sex_any": "مش محدد",
        "sex_male": "ذكر",
        "sex_female": "أنثى",
        "duration_any": "مش محدد",
        "duration_acute": "أقل من ٣ أيام",
        "duration_subacute": "٤ إلى ١٤ يوم",
        "duration_chronic": "أكتر من أسبوعين",
        "symptom_title": "اختار الأعراض اللي عندك",
        "symptom_search": "دوّر على عرض… (مثال: حرارة، كحة، صداع)",
        "counter_tip": "عدد الأعراض المختارة: {n}",
        "btn_diagnose": "شخّص",
        "btn_clear": "مسح",
        "btn_demo": "حالة تجريبية",
        "result_title": "النتيجة",
        "no_result": "لسه مفيش نتيجة",
        "note": ("الأداة دي تعليمية: بتقارن الأعراض بجدول مكتوب يدوي، مش تشخيص طبي ومش بديل عن دكتور. "
                 "لو ظهرت علامة خطر، تعامل معاها فورًا."),
        "matched": "متوافق مع",
        "missing": "ناقص",
        "specialty": "التخصص",
        "footer": "شخّص · MH©2027",
        "empty_no_symptoms": "مفيش أعراض مختارة",
        "empty_pick": "اختار عرض واحد على الأقل من القائمة، وبعدها دوس «شخّص».",
        "empty_no_match": "مفيش تطابق كافي مع الأعراض المختارة. جرّب تضيف أعراض تانية.",
        "conf_strong": "تطابق قوي بين الأعراض والحالة الأولى",
        "conf_medium": "تطابق متوسط، في احتمالات تانية قريبة",
        "conf_weak": "تطابق ضعيف، الأعراض مش كفاية",
        "conf_none": "مفيش تطابق كافي",
        "lang_en": "EN",
        "lang_ar": "العربية",
        "sep": "، ",
    },
}

# English copy for the table in data.py, kept next to the language layer so the
# table stays one source of truth for the clinical content.
GROUP_EN = {
    "general": "General",
    "resp": "Respiratory",
    "ent": "Nose, throat and ear",
    "neuro": "Head and nerves",
    "gi": "Digestive",
    "urinary": "Urinary",
    "cardio": "Chest and heart",
    "skin": "Skin",
    "msk": "Muscles and joints",
}

SPECIALTY_EN = {
    "باطنة عامة": "General medicine",
    "أنف وأذن وحنجرة": "ENT",
    "حساسية ومناعة": "Allergy and immunology",
    "صدر": "Respiratory",
    "أعصاب": "Neurology",
    "باطنة وجهاز هضمي": "Gastroenterology",
    "مسالك بولية": "Urology",
    "غدد صماء": "Endocrinology",
    "باطنة وغدد": "Internal medicine and endocrine",
    "جهاز هضمي وكبد": "Gastroenterology and liver",
    "قلب وطوارئ": "Cardiology and emergency",
    "طوارئ وأعصاب": "Emergency and neurology",
}

ADVICE_EN = {
    "cold": "Rest and fluids; symptoms usually ease in 7 to 10 days. Antibiotics do not help a cold.",
    "flu": "Rest at home and drink fluids, and take a fever reducer if the fever is uncomfortable. Severe illness or shortness of breath needs a doctor.",
    "covid": "Isolate and test, and keep an eye on your breathing. Shortness of breath or low oxygen needs a hospital.",
    "sinusitis": "Saline nasal rinse and fluids. If it lasts more than 10 days or the fever is high, you need a doctor's review.",
    "allergic_rhinitis": "Stay away from the trigger (dust, perfume, pollen) and use an antihistamine as your pharmacist advises.",
    "strep_throat": "Needs a swab and a doctor's review, because this bacteria takes antibiotics. There is usually no cough.",
    "bronchitis": "Fluids and rest, and the cough can last for weeks. Blood in the phlegm or a high fever means see a doctor.",
    "pneumonia": "Needs an exam, a chest X-ray and treatment quickly. This is not something to treat at home.",
    "asthma": "Use the inhaler you were prescribed. If there is no improvement within minutes or speaking is hard, call an ambulance.",
    "migraine": "A quiet, dark room and a painkiller at the start of the attack. Tracking attacks helps your doctor choose the treatment.",
    "tension_headache": "Regular sleep, and less screen time and caffeine. A recurring headache, or one that wakes you from sleep, deserves a check.",
    "gastroenteritis": "Replacing fluids and salts is the main thing. Blood in the stool or severe dehydration means hospital.",
    "food_poisoning": "Fluids and oral rehydration solution. It usually passes in 1 to 3 days.",
    "gerd": "Smaller meals, and do not lie down within 3 hours of eating. Constant heartburn needs review.",
    "uti": "Needs a urine test, and antibiotics depending on the result. Fever with flank pain means urgent review.",
    "kidney_stone": "Severe one-sided pain needs the emergency department for pain relief and imaging. Drink plenty of water after you are assessed.",
    "anemia": "Needs a full blood count, which shows the cause (iron, B12 or another).",
    "hypothyroid": "A simple TSH test shows what is going on. Treatment is hormone replacement under a doctor.",
    "diabetes": "A fasting and an HbA1c sugar test. Thirst and frequent urination with weight loss deserve a test soon.",
    "hepatitis_a": "Liver enzyme and liver function tests, and full rest. It usually passes on its own.",
    "heart_attack": "Crushing chest pain with sweating or nausea means call an ambulance now. Do not drive yourself.",
    "meningitis": "Neck stiffness with fever and a severe headache is an emergency now, not a wait.",
}

FLAG_EN = {
    "cardiac": "Chest pain or pressure with shortness of breath. This needs a heart assessment now. Call an ambulance (123) and do not drive yourself.",
    "meningitis": "Neck stiffness with fever. This is an emergency, especially with a severe headache or light sensitivity.",
    "confusion": "Sudden confusion needs urgent assessment, especially with fever or shortness of breath.",
    "gi_bleed": "Blood in the stool needs a doctor within a day or two, and straight away if there is a lot of it or you feel dizzy.",
    "pyelo": "Fever with flank pain can be a kidney infection. You need to be seen the same day.",
    "hematuria": "Blood in the urine needs a urology review even if the pain is mild.",
}


def t(key, **kwargs):
    """One UI string in the current language."""
    text = STRINGS[_lang].get(key) or STRINGS[DEFAULT_LANG].get(key, key)
    return text.format(**kwargs) if kwargs else text


def sep():
    return STRINGS[_lang]["sep"]


def join(items):
    return sep().join(items)


def group_label(key):
    return GROUP_EN.get(key, key) if _lang == "en" else dict(SYMPTOM_GROUPS)[key]


def symptom_label(sid):
    item = SYMPTOMS[sid]
    return item.get(_lang) or item["en"]


def condition_name(condition):
    return condition.get(_lang) or condition["en"]


def result_name(result):
    return result.name_en if _lang == "en" else result.name_ar


def specialty(condition):
    if _lang == "en":
        return SPECIALTY_EN.get(condition.get("specialty", ""), condition.get("specialty", ""))
    return condition.get("specialty", "")


def advice(condition):
    if _lang == "en":
        return ADVICE_EN.get(condition["id"], condition.get("advice", ""))
    return condition.get("advice", "")


def flag_text(flag):
    if _lang == "en":
        return FLAG_EN.get(flag["id"], flag.get("text", ""))
    return flag.get("text", "")


def confidence(results):
    if not results:
        return t("conf_none")
    top = results[0].score
    gap = top - results[1].score if len(results) > 1 else top
    if top >= 55 and gap >= 15:
        return t("conf_strong")
    if top >= 35:
        return t("conf_medium")
    return t("conf_weak")


CONDITION_BY_ID = {c["id"]: c for c in CONDITIONS}
