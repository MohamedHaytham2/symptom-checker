"""محرك التقدير: تقييم بسيط قابل للشرح، مش نموذج مدرَّب.

لكل حالة: مجموع أوزان الأعراض اللي موجودة، ناقص عقوبة على الأعراض المميزة
اللي غايبة، مضروب في شيوع الحالة وفي مدى ملاءمتها للسن والجنس ومدة الشكوى.
النتيجة بتتحوّل لنسبة من أعلى حالة، فالأرقام للمقارنة بين الاحتمالات مش
احتمال طبي حقيقي.
"""

from dataclasses import dataclass, field

from .data import CONDITIONS, RED_FLAGS, SYMPTOMS

# تعديلات حسب الجنس، من فرق الانتشار المعروف في المصادر العامة.
SEX_FIT = {
    "migraine": {"female": 1.25, "male": 0.85},
    "uti": {"female": 1.30, "male": 0.70},
    "kidney_stone": {"male": 1.25, "female": 0.90},
    "hypothyroid": {"female": 1.30, "male": 0.75},
    "heart_attack": {"male": 1.15, "female": 0.95},
}

DURATION_ALIASES = {"acute": "acute", "subacute": "subacute", "chronic": "chronic"}

URGENT_BOOST = 2.0


@dataclass(frozen=True)
class Profile:
    """بيانات المريض اللي بتعدّل الترجيح."""

    age: int = 30
    sex: str = "any"        # male | female | any
    duration: str = "any"   # acute | subacute | chronic | any


@dataclass
class Result:
    condition_id: str
    name_ar: str
    name_en: str
    score: float          # 0-100 نسبة لأعلى حالة
    raw: float
    matched: list = field(default_factory=list)
    missing: list = field(default_factory=list)
    matched_ids: list = field(default_factory=list)
    missing_ids: list = field(default_factory=list)
    specialty: str = ""
    advice: str = ""
    urgent: bool = False


def _age_fit(condition, age):
    low, high = condition.get("age", (0, 120))
    if low <= age <= high:
        return 1.0
    if age < low:
        gap = low - age
    else:
        gap = age - high
    return 0.80 if gap <= 15 else 0.65


def _sex_fit(condition, sex):
    if sex not in ("male", "female"):
        return 1.0
    return SEX_FIT.get(condition["id"], {}).get(sex, 1.0)


def _duration_fit(condition, duration):
    wanted = condition.get("duration", "any")
    if duration not in DURATION_ALIASES or wanted == "any":
        return 1.0
    return 1.0 if wanted == duration else 0.85


def rank(selected, profile=None):
    """كل الحالات المرشحة مرتبة، من غير قطع. مفيدة للاختبارات والتقييم."""
    profile = profile or Profile()
    chosen = {s for s in selected if s in SYMPTOMS}
    results = []
    for cond in CONDITIONS:
        weights = {s: w for s, w in cond["symptoms"].items() if w > 0}
        if not weights:
            continue
        matched_w = sum(w for s, w in weights.items() if s in chosen)
        if matched_w == 0:
            continue
        total_w = sum(weights.values())
        missing_w = total_w - matched_w
        base = matched_w - 0.45 * missing_w
        if base <= 0:
            continue
        fit = (cond.get("prior", 1.0)
               * _age_fit(cond, profile.age)
               * _sex_fit(cond, profile.sex)
               * _duration_fit(cond, profile.duration))
        # الحالات الخطيرة بتترفع شوية عن شيوعها الحقيقي، عشان ما تختفيش تحت
        # حالة شائعة harmless. الزيادة ثابتة ومكتوبة، مش مضبوطة على بيانات.
        if cond.get("urgent"):
            fit *= URGENT_BOOST
        results.append(Result(
            condition_id=cond["id"],
            name_ar=cond["ar"],
            name_en=cond["en"],
            score=0.0,
            raw=base * fit,
            matched=[SYMPTOMS[s]["ar"] for s in weights if s in chosen],
            missing=[SYMPTOMS[s]["ar"] for s, w in weights.items() if s not in chosen and w >= 3],
            matched_ids=[s for s in weights if s in chosen],
            missing_ids=[s for s, w in weights.items() if s not in chosen and w >= 3],
            specialty=cond.get("specialty", ""),
            advice=cond.get("advice", ""),
            urgent=bool(cond.get("urgent")),
        ))
    results.sort(key=lambda r: r.raw, reverse=True)
    if results:
        best = results[0].raw
        for r in results:
            r.score = round(100.0 * r.raw / best, 1)
    return results


def score_conditions(selected, profile=None, limit=6):
    """أعلى الحالات، مع استبعاد التطابقات الضعيفة جدًا."""
    results = rank(selected, profile)
    kept = [r for r in results if r.score >= 20.0] or results[:3]
    return kept[:limit]


def red_flags(selected):
    """علامات خطر مستقلة عن ترتيب الحالات."""
    chosen = set(selected)
    return [f for f in RED_FLAGS if set(f["requires"]).issubset(chosen)]


def confidence_label(results):
    """نص مستوى الثقة في اللغة الحالية (إنجليزي افتراضيًا، عربي عند التبديل)."""
    from .i18n import confidence
    return confidence(results)
