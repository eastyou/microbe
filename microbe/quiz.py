# -*- coding: utf-8 -*-
"""四选一练习与练习纸题目生成。

只使用 Python 标准库，兼容 Python 3.9。
"""

import random
from dataclasses import dataclass
from typing import List, Tuple

from .data import GROUPS, ITEMS, Microbe

_MAX_COUNT = 30
_MAX_SEED = 2 ** 31 - 1


@dataclass(frozen=True)
class QuizItem:
    """一道四选一练习题。"""

    question: str
    answer: str
    choices: List[str]


@dataclass(frozen=True)
class Question:
    """练习纸上的一道题（qtype 取值 type/fill/match/goodbad）。"""

    qtype: str
    text: str
    answer: str


# 三类比较填空模板：(题干, 参考答案)
_FILL_TEMPLATES: List[Tuple[str, str]] = [
    ("细菌的结构：有细胞壁，细胞内没有叶绿体，____（填细胞核的情况）。",
     "没有成形的细胞核"),
    ("真菌的结构：有成形的细胞核，属于____生物，细胞内没有叶绿体。",
     "真核"),
    ("病毒的结构：____，由蛋白质外壳和内部的核酸组成。",
     "没有细胞结构"),
    ("细菌与真菌的繁殖方式不同：细菌主要靠____繁殖，真菌主要靠孢子繁殖。",
     "分裂"),
    ("酵母菌的繁殖方式主要是____繁殖。",
     "出芽"),
]


def _check_count(count: int) -> int:
    """校验题目数量：1..30 的整数（bool 拒绝）。"""
    if isinstance(count, bool) or not isinstance(count, int):
        raise ValueError("数量必须是整数")
    if count < 1 or count > _MAX_COUNT:
        raise ValueError("count 必须在 1..30 之间")
    return count


def _check_seed(seed: int) -> int:
    """校验随机种子：0..2**31-1 的整数（bool 拒绝）。"""
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise ValueError("随机种子必须是整数")
    if seed < 0 or seed > _MAX_SEED:
        raise ValueError("seed 必须在 0..2147483647 之间")
    return seed


def _pick_choices(rng: random.Random, correct: str, pool: List[str]) -> List[str]:
    """从候选池挑 3 个互不相同的干扰项，与正确答案组成 4 个选项。"""
    unique: List[str] = []
    seen = set([correct])
    for value in pool:
        if value not in seen:
            seen.add(value)
            unique.append(value)
    if len(unique) < 3:
        for item in ITEMS:
            for value in (item.good, item.bad):
                if value not in seen:
                    seen.add(value)
                    unique.append(value)
    rng.shuffle(unique)
    choices = [correct] + unique[:3]
    rng.shuffle(choices)
    return choices


def make_quiz(count: int, seed: int) -> List[QuizItem]:
    """按种子生成 count 道四选一练习题（同 seed 结果一致）。

    题型三种：给特征猜类别、给类别猜代表生物、给生物猜利弊。
    四个选项互不相同且包含正确答案。
    """
    _check_count(count)
    _check_seed(seed)
    rng = random.Random(seed)
    items: List[QuizItem] = []
    for _ in range(count):
        kind = rng.randrange(3)
        if kind == 0:
            microbe = rng.choice(ITEMS)
            items.append(QuizItem(
                question="「%s」这种结构特征的微生物属于哪一类？" % microbe.structure,
                answer=microbe.group,
                choices=list(GROUPS) + ["原生动物"],
            ))
        elif kind == 1:
            group = rng.choice(GROUPS)
            members = [m for m in ITEMS if m.group == group]
            others = [m.name for m in ITEMS if m.group != group]
            correct = rng.choice(members)
            rng.shuffle(others)
            picked: List[str] = []
            for name in others:
                if len(picked) == 3:
                    break
                picked.append(name)
            choices = [correct.name] + picked
            rng.shuffle(choices)
            items.append(QuizItem(
                question="下列哪种生物属于%s？" % group,
                answer=correct.name,
                choices=choices,
            ))
        else:
            microbe = rng.choice(ITEMS)
            ask_good = rng.randrange(2) == 0
            if ask_good:
                pool = [m.good for m in ITEMS if m is not microbe]
                items.append(QuizItem(
                    question="%s（%s）对人类有益的一个例子是？" % (microbe.name, microbe.group),
                    answer=microbe.good,
                    choices=_pick_choices(rng, microbe.good, pool),
                ))
            else:
                pool = [m.bad for m in ITEMS if m is not microbe]
                items.append(QuizItem(
                    question="%s（%s）对人类有害的一个例子是？" % (microbe.name, microbe.group),
                    answer=microbe.bad,
                    choices=_pick_choices(rng, microbe.bad, pool),
                ))
    return items


def make_questions(count: int, seed: int) -> List[Question]:
    """按种子生成 count 道练习纸题目（同 seed 结果一致）。

    四种题型循环分配：type（特征判断类别）、fill（三类比较填空）、
    match（匹配代表生物）、goodbad（利弊判断）。
    """
    _check_count(count)
    _check_seed(seed)
    rng = random.Random(seed)
    qtypes = ["type", "fill", "match", "goodbad"]
    questions: List[Question] = []
    for i in range(count):
        qtype = qtypes[i % 4]
        if qtype == "type":
            microbe = rng.choice(ITEMS)
            questions.append(Question(
                qtype=qtype,
                text="根据特征「%s」判断，它最可能属于哪一类微生物？" % microbe.structure,
                answer=microbe.group,
            ))
        elif qtype == "fill":
            template = rng.choice(_FILL_TEMPLATES)
            questions.append(Question(qtype=qtype, text=template[0], answer=template[1]))
        elif qtype == "match":
            if rng.randrange(2) == 0:
                microbe = rng.choice(ITEMS)
                questions.append(Question(
                    qtype=qtype,
                    text="「%s」属于细菌、真菌、病毒中的哪一类？" % microbe.name,
                    answer=microbe.group,
                ))
            else:
                group = rng.choice(GROUPS)
                members = [m for m in ITEMS if m.group == group]
                questions.append(Question(
                    qtype=qtype,
                    text="请写出%s类微生物的一个代表生物。" % group,
                    answer=rng.choice(members).name,
                ))
        else:
            microbe = rng.choice(ITEMS)
            if rng.randrange(2) == 0:
                questions.append(Question(
                    qtype=qtype,
                    text="%s对人类的一个益处是什么？" % microbe.name,
                    answer=microbe.good,
                ))
            else:
                questions.append(Question(
                    qtype=qtype,
                    text="%s对人类的一个害处是什么？" % microbe.name,
                    answer=microbe.bad,
                ))
    return questions
