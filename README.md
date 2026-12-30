# Diagnose · Symptom Checker

**A desktop app that ranks likely conditions from the symptoms you pick, using a scoring rule you can read line by line.**
PySide6 desktop app, English by default with an Arabic toggle (full RTL) inside the app. Educational only, not a diagnosis.

![The app on screen](screenshots/app.png)

[A short video of the app running (18 seconds)](demo.mp4)

---

## What it actually does

You pick symptoms from a list grouped by body system, enter age, sex and how long the complaint has lasted, and press **Diagnose**. The app ranks the likely conditions with a score out of 100, shows which symptoms matched each one, which distinctive symptom is missing, and puts a red banner above the results when a red-flag combination is present.

No trained model, no API. All the ranking comes from a hand-written table: 49 symptoms, 22 conditions, 6 red flags.

## Languages

English is the default. The **EN / العربية** switch in the header rebuilds the whole window in the other language and keeps everything you had selected, including the results. Arabic is a real translation of the same content, with the layout mirrored right-to-left, not a stub. The language layer lives in `tashkhees/i18n.py`; the clinical table stays in `tashkhees/data.py`.

## Run it

Python 3.10 or newer.

**Windows:** double-click `run_windows.bat` (it runs `pip install` once, then opens the app).

**macOS or Linux:**

```bash
pip install -r requirements.txt
python app.py
```

Or step by step on Windows from CMD:

```bat
python -m pip install -r requirements.txt
python app.py
```

In the app, **Sample case** fills a ready case if you just want to see a result.

## How the ranking works

Each condition has weights: every symptom counts from 1 (possible) to 5 (very distinctive). The score is four steps, all in `tashkhees/engine.py`:

1. **Matched:** the sum of the weights of the selected symptoms that the condition contains.
2. **Penalty:** minus 0.45 × the weights of the distinctive symptoms that are missing, so a condition that explains half your symptoms is compared fairly.
3. **Fit:** the result is multiplied by how common the condition is (`prior`), by an age factor when the age is outside the usual range, by a sex factor (urinary infection is higher in women, kidney stones in men), and by a duration factor (acute / subacute / chronic).
4. **Share:** the top condition becomes 100%, the rest are relative to it. The number is for comparing possibilities, not a medical probability.

Serious conditions (heart attack, meningitis) get a fixed ×2 boost above their real prevalence so they do not disappear under a common harmless condition. The boost is a literal in the code (`URGENT_BOOST`) and is not fitted to any data.

Red flags in `RED_FLAGS` work on their own: the condition does not have to rank first for the warning to appear.

## The measured result

The engine was evaluated on **22 hand-written clinical vignettes** in `evaluate.py` (symptoms + age + sex + duration, and the expected condition). These numbers come from a real run on the code in this repo, not estimates:

```
top-1:        20/22 = 90.9%
top-3:        22/22 = 100%
```

Tests: `python -m unittest discover -s tests` → **25 tests passing**, covering the ranking, the effect of age, sex and duration, the red flags, the language layer, and the integrity of the table itself.

The two that did not come first:

| Vignette | Ranked | What came first |
|---|---|---|
| Food poisoning | 2 | Viral gastroenteritis |
| Hepatitis A | 2 | Viral gastroenteritis |

The reason is real and expected: the symptoms (vomiting, diarrhea, abdominal pain, nausea) are nearly identical across all three, and the difference comes from history and shared food, which the table does not have. I left it that way instead of tuning weights until it passed.

Run the evaluation yourself:

```bash
python evaluate.py
```

## What it does not do (important)

- **It is not a diagnosis.** It ranks possibilities for teaching. A real diagnosis needs an examination, tests and history.
- **The numbers are not probabilities.** They are relative to the top condition, not a statistical probability.
- **The table is small and hand-written.** 22 conditions, no rare diseases, no specialist pediatric cases.
- **No free text.** You pick from the list, so it will not understand "I feel a tightness in the middle of my chest".
- **No images or lab results.** It does not read scans or reports.
- **Not medically reviewed.** No clinician reviewed it; the weights are estimates from public symptom pages.
- **It stores nothing.** No file, no database; everything is in memory and goes when the app closes.

## How to explain it in an interview

- **The problem:** many symptoms are shared by many conditions, so you need a way to rank possibilities instead of collecting them.
- **The solution:** **rule-based scoring** over a hand-written weight table instead of **machine learning**, because there is no clinical data and nobody could validate a model trained on 22 cases.
- **The key decision:** the missing-symptom penalty. Without it, any condition with many symptoms always wins. With it, a condition has to explain all of them.
- **Confidence:** the score is relative to the top condition, and the gap to the second one decides the confidence label: a large gap means a strong match, a small one means other possibilities are close.
- **Quality:** 25 unit tests plus a 22-case evaluation, with the numbers committed in the repo and reproducible with one command.
- **The interface:** PySide6, an EN/AR switch with full RTL mirroring when Arabic is on, an indigo and warm-white theme, the **Cairo** family embedded in the project (no reliance on system fonts), and animation on the result bars.

English one-liner: *A rule-based symptom ranking desktop app in PySide6 with a fully transparent scoring layer, an English-first UI with an Arabic RTL toggle, 25 unit tests and a 22-case evaluation set — 90.9% top-1, 100% top-3.*

## Project layout

```
app.py                 entry point
tashkhees/data.py      the symptom, condition and red-flag table
tashkhees/engine.py    ranking, filtering and red flags
tashkhees/i18n.py      the English/Arabic language layer
tashkhees/ui.py        the PySide6 window
tashkhees/demo.py      the sample case
evaluate.py            22 evaluation vignettes + printed results
tests/test_engine.py   25 tests
assets/                UI icons (SVG) and the Cairo font with its licence
screenshots/           screenshots of the running app
demo.mp4               short video of the running app
```

## Data and sources

No external dataset and no code taken from another project.

The interface font is **Cairo** from Google Fonts, under the SIL Open Font License 1.1, with the static Regular and Bold files in `assets/fonts` together with the licence. The symptom table and weights are written here from scratch and checked against public symptom pages (WHO and NHS) for the usual symptoms of each condition. No patient data anywhere.

---

**Mohamed Haytham · MH©2027**
