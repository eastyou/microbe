# -*- coding: utf-8 -*-
"""microbe：初中生物微生物知识工具。"""

from .data import (
    GROUPS,
    ITEMS,
    Microbe,
    classify_by_keywords,
    find,
    normalize_group,
    nucleus_info,
)
from .quiz import Question, QuizItem, make_questions, make_quiz
from .render import render_cards, render_demo, render_sheet

__version__ = "0.1.0"

__all__ = [
    "GROUPS",
    "ITEMS",
    "Microbe",
    "QuizItem",
    "Question",
    "normalize_group",
    "find",
    "classify_by_keywords",
    "nucleus_info",
    "make_quiz",
    "make_questions",
    "render_cards",
    "render_sheet",
    "render_demo",
    "__version__",
]
