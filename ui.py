"""واجهة سطح المكتب (PySide6) — تصميم بسيط: تيل وأبيض، RTL، كروت."""

from pathlib import Path

from PySide6.QtCore import QEasingCurve, QPropertyAnimation, Qt
from PySide6.QtGui import QColor, QFont, QFontDatabase, QPalette
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QFrame, QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QMainWindow, QProgressBar, QPushButton, QScrollArea, QSizePolicy, QSpinBox,
    QVBoxLayout, QWidget,
)

from . import i18n as T
from .data import SYMPTOMS, SYMPTOM_GROUPS
from .demo import DEMO
from .engine import Profile, red_flags, score_conditions

PRIMARY = "#4B4ACF"
PRIMARY_DARK = "#37368F"
PRIMARY_SOFT = "#DDDCFB"
ACCENT = "#F0885A"
INK = "#1E1E28"
TEXT = "#33333D"
MUTED = "#6E6E78"
FAINT = "#9A9AA3"
BORDER = "#E6E4DD"
BG = "#F7F6F3"
DANGER = "#B3261E"
DANGER_BG = "#FDECEA"
DANGER_BORDER = "#F3C6C0"

ASSETS = Path(__file__).resolve().parent.parent / "assets"


def _asset(name):
    return (ASSETS / name).as_posix()


QSS = f"""
QWidget {{ color: {TEXT}; font-size: 12px; font-family: "Cairo"; }}
QWidget#root {{ background: {BG}; }}
QFrame#header {{ background: {PRIMARY}; }}
QLabel#brand {{ color: white; font-size: 27px; font-weight: 800; }}
QLabel#tagline {{ color: #E7E6FD; font-size: 11px; }}
QLabel#version {{ color: #E7E6FD; font-size: 11px; }}
QFrame#card {{ background: white; border: 1px solid {BORDER}; border-radius: 14px; }}
QFrame#resultCard {{ background: #FBFAF8; border: 1px solid {BORDER}; border-radius: 10px; }}
QFrame#alert {{ background: #FDECEA; border: 1px solid #F3C6C0; border-radius: 10px; }}
QLabel#alertText {{ color: #B3261E; font-size: 11px; font-weight: 600; }}
QLabel#cardTitle {{ font-size: 15px; font-weight: 700; color: {INK}; }}
QLabel#sectionHead {{ color: {PRIMARY_DARK}; font-size: 11px; font-weight: 700; padding-top: 4px; }}
QLabel#hint {{ color: {MUTED}; font-size: 11px; }}
QLabel#tiny {{ color: {MUTED}; font-size: 10px; }}
QLabel#note {{ color: {MUTED}; font-size: 11px; }}
QLabel#condName {{ font-size: 14px; font-weight: 700; color: {INK}; }}
QLabel#condScore {{ font-size: 14px; font-weight: 800; color: {PRIMARY}; }}
QLabel#condMeta {{ color: {MUTED}; font-size: 11px; }}
QLabel#chip {{ color: {PRIMARY_DARK}; background: #F4F3FE; border: 1px solid {PRIMARY_SOFT};
               border-radius: 8px; padding: 3px 8px; font-size: 10px; }}
QLineEdit {{ background: #FBFAF8; border: 1px solid {BORDER}; border-radius: 9px;
             padding: 8px 12px; font-size: 12px; color: {TEXT};
             placeholder-text-color: {FAINT}; }}
QLineEdit:focus {{ border: 1px solid {PRIMARY}; background: white; }}
QComboBox, QSpinBox {{ background: #FBFAF8; border: 1px solid {BORDER}; border-radius: 9px;
                       padding: 6px 10px; min-height: 24px; font-size: 12px; }}
QComboBox:focus, QSpinBox:focus {{ border: 1px solid {PRIMARY}; }}
QComboBox::drop-down {{ border: none; width: 22px; }}
QComboBox::down-arrow {{ image: url({_asset("chevron.svg")}); width: 11px; height: 7px; }}
QPushButton#primary {{ background: {PRIMARY}; color: white; border: none; border-radius: 10px;
                       padding: 12px 20px; font-size: 13px; font-weight: 700; }}
QPushButton#primary:hover {{ background: {PRIMARY_DARK}; }}
QPushButton#primary:disabled {{ background: #9A9AA3; }}
QPushButton#ghost {{ background: white; color: {PRIMARY_DARK}; border: 1px solid {PRIMARY_SOFT};
                     border-radius: 10px; padding: 12px 14px; font-size: 12px; }}
QPushButton#ghost:hover {{ background: #F4F3FE; }}
QPushButton#lang {{ background: transparent; color: #D9D8FB; border: 1px solid #6E6DDA;
                    border-radius: 8px; padding: 5px 10px; font-size: 11px; font-weight: 700; }}
QPushButton#lang:hover {{ background: #5A59D6; color: white; }}
QPushButton#langOn {{ background: white; color: {PRIMARY_DARK}; border: 1px solid white;
                      border-radius: 8px; padding: 5px 10px; font-size: 11px; font-weight: 800; }}
QCheckBox {{ font-size: 13px; color: {TEXT}; spacing: 9px; padding: 4px 2px; }}
QCheckBox:checked {{ color: {PRIMARY_DARK}; font-weight: 700; }}
QCheckBox::indicator {{ width: 17px; height: 17px; border: 1.5px solid #D6D3C9;
                        border-radius: 5px; background: white; }}
QCheckBox::indicator:hover {{ border-color: {PRIMARY}; }}
QCheckBox::indicator:checked {{ background: {PRIMARY}; border-color: {PRIMARY};
                                image: url({_asset("check.svg")}); }}
QScrollArea {{ border: none; background: transparent; }}
QScrollBar:vertical {{ width: 8px; background: transparent; }}
QScrollBar::handle:vertical {{ background: #D6D3C9; border-radius: 4px; min-height: 30px; }}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}
QProgressBar {{ background: {BORDER}; border: none; border-radius: 4px; }}
QProgressBar::chunk {{ background: {PRIMARY}; border-radius: 4px; }}
"""


FONT_FILES = ("Cairo-Regular.ttf", "Cairo-Bold.ttf")


def load_fonts() -> str:
    """بيسجّل خط Cairo المدمج في المشروع ويرجّع اسم العائلة."""
    for name in FONT_FILES:
        path = ASSETS / "fonts" / name
        if path.exists():
            QFontDatabase.addApplicationFont(str(path))
    families = set(QFontDatabase.families())
    if "Cairo" in families:
        return "Cairo"
    for fallback in ("Segoe UI", "Tahoma", "Noto Sans Arabic", "DejaVu Sans"):
        if fallback in families:
            return fallback
    return "Sans Serif"


def _pick_font() -> QFont:
    return QFont(load_fonts(), 10)


def _card() -> QFrame:
    frame = QFrame()
    frame.setObjectName("card")
    return frame


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(T.t("app_title"))
        self.resize(1180, 820)
        self.setMinimumSize(1000, 700)
        self.setFont(_pick_font())
        self.checks = {}
        self.group_heads = {}
        self._has_results = False
        self.setLayoutDirection(Qt.RightToLeft if T.is_rtl() else Qt.LeftToRight)
        self._build()

    # ---------- بناء الواجهة ----------
    def _build(self):
        root = QWidget()
        root.setObjectName("root")
        outer = QVBoxLayout(root)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        outer.addWidget(self._header())

        body = QHBoxLayout()
        body.setContentsMargins(18, 16, 18, 8)
        body.setSpacing(16)
        body.addWidget(self._right_column(), 5)
        body.addWidget(self._left_column(), 6)
        outer.addLayout(body, 1)

        footer = QLabel(T.t("footer"))
        footer.setObjectName("tiny")
        footer.setAlignment(Qt.AlignCenter)
        footer.setLayoutDirection(Qt.RightToLeft if T.is_rtl() else Qt.LeftToRight)
        footer.setContentsMargins(0, 0, 0, 10)
        outer.addWidget(footer)

        self.setCentralWidget(root)
        self.setStyleSheet(QSS)

    def _header(self):
        bar = QFrame()
        bar.setObjectName("header")
        bar.setFixedHeight(86)
        lay = QHBoxLayout(bar)
        lay.setContentsMargins(24, 14, 24, 14)
        titles = QVBoxLayout()
        titles.setSpacing(2)
        brand = QLabel(T.t("brand"))
        brand.setObjectName("brand")
        tag = QLabel(T.t("tagline"))
        tag.setObjectName("tagline")
        titles.addWidget(brand)
        titles.addWidget(tag)
        lay.addLayout(titles)
        lay.addStretch(1)
        switch = QHBoxLayout()
        switch.setSpacing(6)
        self.lang_buttons = {}
        for code in ("en", "ar"):
            button = QPushButton(T.t("lang_en") if code == "en" else T.t("lang_ar"))
            button.setObjectName("langOn" if T.get_lang() == code else "lang")
            button.setCursor(Qt.PointingHandCursor)
            button.setFixedHeight(28)
            button.clicked.connect(lambda _=False, c=code: self.switch_language(c))
            switch.addWidget(button)
            self.lang_buttons[code] = button
        lay.addLayout(switch)
        lay.addSpacing(14)
        version = QLabel(T.t("version"))
        version.setObjectName("version")
        lay.addWidget(version, 0, Qt.AlignTop)
        return bar

    def _right_column(self):
        column = QWidget()
        lay = QVBoxLayout(column)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(12)
        lay.addWidget(self._patient_card())
        lay.addWidget(self._symptom_card(), 1)
        return column

    def _patient_card(self):
        card = _card()
        lay = QVBoxLayout(card)
        lay.setContentsMargins(16, 14, 16, 16)
        lay.setSpacing(10)
        title = QLabel(T.t("patient_title"))
        title.setObjectName("cardTitle")
        lay.addWidget(title)

        grid = QGridLayout()
        grid.setHorizontalSpacing(12)
        grid.setVerticalSpacing(4)
        for col, text in enumerate([T.t("label_age"), T.t("label_sex"), T.t("label_duration")]):
            label = QLabel(text)
            label.setObjectName("hint")
            grid.addWidget(label, 0, col)

        self.age = QSpinBox()
        self.age.setRange(1, 110)
        self.age.setValue(28)
        self.age.setSuffix(T.t("age_suffix"))
        self.age.setMinimumWidth(120)
        self.age.setButtonSymbols(QSpinBox.NoButtons)

        self.sex = QComboBox()
        self.sex.addItem(T.t("sex_any"), "any")
        self.sex.addItem(T.t("sex_male"), "male")
        self.sex.addItem(T.t("sex_female"), "female")
        self.sex.setMinimumWidth(120)

        self.duration = QComboBox()
        self.duration.addItem(T.t("duration_any"), "any")
        self.duration.addItem(T.t("duration_acute"), "acute")
        self.duration.addItem(T.t("duration_subacute"), "subacute")
        self.duration.addItem(T.t("duration_chronic"), "chronic")
        self.duration.setMinimumWidth(150)

        grid.addWidget(self.age, 1, 0)
        grid.addWidget(self.sex, 1, 1)
        grid.addWidget(self.duration, 1, 2)
        lay.addLayout(grid)
        return card

    def _symptom_card(self):
        card = _card()
        lay = QVBoxLayout(card)
        lay.setContentsMargins(16, 14, 16, 14)
        lay.setSpacing(10)

        head = QHBoxLayout()
        title = QLabel(T.t("symptom_title"))
        title.setObjectName("cardTitle")
        head.addWidget(title)
        head.addStretch(1)
        self.counter = QLabel("0")
        self.counter.setObjectName("chip")
        self.counter.setToolTip(T.t("counter_tip", n=0))
        head.addWidget(self.counter)
        lay.addLayout(head)

        self.search = QLineEdit()
        self.search.setPlaceholderText(T.t("symptom_search"))
        palette = self.search.palette()
        palette.setColor(QPalette.PlaceholderText, QColor(FAINT))
        self.search.setPalette(palette)
        self.search.textChanged.connect(self._filter)
        lay.addWidget(self.search)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        inner = QWidget()
        inner.setStyleSheet("background: transparent;")
        grid = QVBoxLayout(inner)
        grid.setContentsMargins(2, 2, 2, 2)
        grid.setSpacing(2)

        for key, _title_ar in SYMPTOM_GROUPS:
            ids = [sid for sid, s in SYMPTOMS.items() if s["group"] == key]
            if not ids:
                continue
            head_label = QLabel(T.group_label(key))
            head_label.setObjectName("sectionHead")
            head_label.setMinimumHeight(24)
            grid.addWidget(head_label)
            self.group_heads[key] = head_label
            rows = QGridLayout()
            rows.setHorizontalSpacing(10)
            rows.setVerticalSpacing(0)
            rows.setColumnStretch(0, 1)
            rows.setColumnStretch(1, 1)
            for index, sid in enumerate(ids):
                box = QCheckBox(T.symptom_label(sid))
                box.setProperty("sid", sid)
                box.setMinimumWidth(190)
                box.setMinimumHeight(26)
                box.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
                box.toggled.connect(self._on_toggle)
                rows.addWidget(box, index // 2, index % 2)
                self.checks[sid] = box
            grid.addLayout(rows)
        grid.addStretch(1)
        scroll.setWidget(inner)
        lay.addWidget(scroll, 1)

        buttons = QHBoxLayout()
        buttons.setSpacing(8)
        self.run_button = QPushButton(T.t("btn_diagnose"))
        self.run_button.setObjectName("primary")
        self.run_button.setCursor(Qt.PointingHandCursor)
        self.run_button.clicked.connect(self.diagnose)
        reset = QPushButton(T.t("btn_clear"))
        reset.setObjectName("ghost")
        reset.setCursor(Qt.PointingHandCursor)
        reset.clicked.connect(self.reset)
        demo = QPushButton(T.t("btn_demo"))
        demo.setObjectName("ghost")
        demo.setCursor(Qt.PointingHandCursor)
        demo.clicked.connect(self.load_demo)
        buttons.addWidget(self.run_button, 1)
        buttons.addWidget(reset)
        buttons.addWidget(demo)
        lay.addLayout(buttons)
        return card

    def _left_column(self):
        card = _card()
        lay = QVBoxLayout(card)
        lay.setContentsMargins(16, 14, 16, 14)
        lay.setSpacing(10)

        head = QHBoxLayout()
        title = QLabel(T.t("result_title"))
        title.setObjectName("cardTitle")
        head.addWidget(title)
        head.addStretch(1)
        self.confidence = QLabel(T.t("no_result"))
        self.confidence.setObjectName("hint")
        head.addWidget(self.confidence)
        lay.addLayout(head)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self.results_host = QWidget()
        self.results_host.setStyleSheet("background: transparent;")
        self.results = QVBoxLayout(self.results_host)
        self.results.setContentsMargins(0, 0, 6, 0)
        self.results.setSpacing(8)
        self.results.addStretch(1)
        scroll.setWidget(self.results_host)
        lay.addWidget(scroll, 1)

        note = QLabel(T.t("note"))
        note.setObjectName("note")
        note.setWordWrap(True)
        lay.addWidget(note)
        return card

    # ---------- اللغة ----------
    def _snapshot(self):
        return {
            "age": self.age.value(),
            "sex": self.sex.currentData(),
            "duration": self.duration.currentData(),
            "checked": self.selected(),
            "search": self.search.text(),
            "has_results": self._has_results,
        }

    def _restore(self, state):
        self.age.setValue(state["age"])
        for combo, key in ((self.sex, "sex"), (self.duration, "duration")):
            index = combo.findData(state[key])
            if index >= 0:
                combo.setCurrentIndex(index)
        for sid in state["checked"]:
            if sid in self.checks:
                self.checks[sid].setChecked(True)
        if state["search"]:
            self.search.setText(state["search"])
        self._on_toggle(False)
        if state["has_results"]:
            self.diagnose()

    def switch_language(self, lang):
        """EN/AR switch: rebuilds the window in the other language and keeps the state."""
        if lang == T.get_lang():
            return
        state = self._snapshot()
        T.set_lang(lang)
        self.setWindowTitle(T.t("app_title"))
        self.setLayoutDirection(Qt.RightToLeft if T.is_rtl() else Qt.LeftToRight)
        self.checks = {}
        self.group_heads = {}
        self._build()
        self._restore(state)

    # ---------- سلوك ----------
    def _on_toggle(self, _checked):
        count = len(self.selected())
        self.counter.setText(str(count))
        self.counter.setToolTip(T.t("counter_tip", n=count))

    def selected(self):
        return [sid for sid, box in self.checks.items() if box.isChecked()]

    def _filter(self, text):
        needle = text.strip()
        for key, head in self.group_heads.items():
            visible = False
            for sid, box in self.checks.items():
                if SYMPTOMS[sid]["group"] != key:
                    continue
                match = (not needle) or (needle.lower() in box.text().lower()) \
                    or (needle.lower() in SYMPTOMS[sid]["en"].lower()) \
                    or (needle in SYMPTOMS[sid]["ar"])
                box.setVisible(match)
                visible = visible or match
            head.setVisible(visible)

    def _clear_results(self):
        while self.results.count() > 1:
            item = self.results.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()

    def _alert(self, text):
        frame = QFrame()
        frame.setObjectName("alert")
        lay = QHBoxLayout(frame)
        lay.setContentsMargins(12, 10, 12, 10)
        label = QLabel(text)
        label.setObjectName("alertText")
        label.setWordWrap(True)
        lay.addWidget(label)
        self.results.insertWidget(self.results.count() - 1, frame)

    def _result_card(self, result, rank_index):
        frame = QFrame()
        frame.setObjectName("resultCard")
        lay = QVBoxLayout(frame)
        lay.setContentsMargins(12, 10, 12, 10)
        lay.setSpacing(6)

        top = QHBoxLayout()
        name = QLabel(f"{rank_index}. {T.result_name(result)}")
        name.setObjectName("condName")
        score = QLabel(f"{result.score:.0f}%")
        score.setObjectName("condScore")
        top.addWidget(name)
        top.addStretch(1)
        top.addWidget(score)
        lay.addLayout(top)

        bar = QProgressBar()
        bar.setRange(0, 100)
        bar.setValue(0)
        bar.setTextVisible(False)
        bar.setFixedHeight(8)
        lay.addWidget(bar)
        self._animate(bar, int(round(result.score)))

        matched = [T.symptom_label(sid) for sid in result.matched_ids]
        meta = QLabel(f"{T.t('matched')}: " + T.join(matched))
        meta.setObjectName("condMeta")
        meta.setWordWrap(True)
        lay.addWidget(meta)

        if result.missing:
            missing = QLabel(f"{T.t('missing')}: " + T.join([T.symptom_label(sid) for sid in result.missing_ids[:4]]))
            missing.setObjectName("condMeta")
            missing.setWordWrap(True)
            lay.addWidget(missing)

        condition = T.CONDITION_BY_ID[result.condition_id]
        advice = QLabel(T.advice(condition))
        advice.setObjectName("condMeta")
        advice.setWordWrap(True)
        lay.addWidget(advice)

        if result.specialty:
            chip = QLabel(f"{T.t('specialty')}: " + T.specialty(condition))
            chip.setObjectName("chip")
            chip.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Fixed)
            lay.addWidget(chip)
        return frame

    def _animate(self, bar, target):
        anim = QPropertyAnimation(bar, b"value", self)
        anim.setDuration(650)
        anim.setStartValue(0)
        anim.setEndValue(target)
        anim.setEasingCurve(QEasingCurve.OutCubic)
        anim.start()
        self._anims = getattr(self, "_anims", [])
        self._anims.append(anim)

    def diagnose(self):
        chosen = self.selected()
        self._clear_results()
        self._has_results = False
        if not chosen:
            self.confidence.setText(T.t("empty_no_symptoms"))
            empty = QLabel(T.t("empty_pick"))
            empty.setObjectName("hint")
            empty.setWordWrap(True)
            self.results.insertWidget(self.results.count() - 1, empty)
            return

        profile = Profile(
            age=self.age.value(),
            sex=self.sex.currentData(),
            duration=self.duration.currentData(),
        )
        flags = red_flags(chosen)
        for flag in flags:
            self._alert(T.flag_text(flag))

        results = score_conditions(chosen, profile)
        self.confidence.setText(T.confidence(results))
        self._has_results = bool(results)
        if not results:
            nothing = QLabel(T.t("empty_no_match"))
            nothing.setObjectName("hint")
            nothing.setWordWrap(True)
            self.results.insertWidget(self.results.count() - 1, nothing)
            return

        for index, result in enumerate(results, start=1):
            self.results.insertWidget(self.results.count() - 1, self._result_card(result, index))

    def reset(self):
        for box in self.checks.values():
            box.setChecked(False)
        self.search.clear()
        self.age.setValue(28)
        self.sex.setCurrentIndex(0)
        self.duration.setCurrentIndex(0)
        self.counter.setText("0")
        self.counter.setToolTip(T.t("counter_tip", n=0))
        self.confidence.setText(T.t("no_result"))
        self._has_results = False
        self._clear_results()

    def load_demo(self):
        self.reset()
        self.age.setValue(DEMO["age"])
        index = self.sex.findData(DEMO["sex"])
        if index >= 0:
            self.sex.setCurrentIndex(index)
        index = self.duration.findData(DEMO["duration"])
        if index >= 0:
            self.duration.setCurrentIndex(index)
        for sid in DEMO["symptoms"]:
            if sid in self.checks:
                self.checks[sid].setChecked(True)
        self.diagnose()
