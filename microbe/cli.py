# -*- coding: utf-8 -*-
"""microbe 命令行入口。

成功返回 0；输入非法或写文件失败返回 2。
结果输出到 stdout，错误输出到 stderr。
"""

import argparse
import sys
from typing import List, Optional, Sequence, Tuple

from .data import GROUPS, ITEMS, classify_by_keywords, find, normalize_group, nucleus_info
from .quiz import _check_count, _check_seed, make_questions, make_quiz
from .render import render_cards, render_demo, render_sheet


def _ensure_utf8_console() -> None:
    """尝试把 stdout/stderr 设置为 UTF-8，失败则忽略。"""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError, OSError):
            pass


def _write_file(path: str, content: str) -> None:
    """以 UTF-8 写文件，OSError 转成中文 ValueError。"""
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(content)
    except OSError as exc:
        raise ValueError("写入文件失败：%s" % exc)


def _parse_names(raw: str) -> List[str]:
    """解析逗号分隔的名称列表，要求 2..8 个非空名称。"""
    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("--names 不能为空")
    parts = [part.strip() for part in raw.split(",") if part.strip()]
    if len(parts) < 2:
        raise ValueError("--names 至少需要 2 个名称（用逗号分隔）")
    if len(parts) > 8:
        raise ValueError("--names 最多 8 个名称")
    return parts


def _pad(text: str, width: int) -> str:
    """左对齐补空格到指定宽度。"""
    gap = width - len(text)
    return text + " " * gap if gap > 0 else text


def _print_table(labels: List[str], columns: List[str], rows: List[List[str]]) -> None:
    """打印多行对比文本表格（第一列为字段名，后续列对比对象）。"""
    if not columns:
        return
    first_width = max([len(label) for label in labels] + [len("字段")])
    widths: List[int] = [first_width]
    for j in range(len(columns)):
        width = len(columns[j])
        for i in range(len(labels)):
            width = max(width, len(rows[i][j]))
        widths.append(width)

    def fmt(cells: List[str]) -> str:
        return "  ".join(_pad(cells[k], widths[k]) for k in range(len(cells)))

    print(fmt(["字段"] + columns))
    for i, label in enumerate(labels):
        print(fmt([label] + rows[i]))


def build_parser() -> argparse.ArgumentParser:
    """构建命令行参数解析器。"""
    parser = argparse.ArgumentParser(
        prog="microbe",
        description="初中生物：微生物知识工具（细菌/真菌/病毒）",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="列出全部或按类别筛选微生物")
    p_list.add_argument("--type", dest="gtype", default=None,
                        help="按类别筛选：细菌/真菌/病毒")

    p_show = sub.add_parser("show", help="查看单个微生物的详细信息")
    p_show.add_argument("--name", required=True, help="微生物名称，如：大肠杆菌")

    p_classify = sub.add_parser("classify", help="按特征描述判断微生物类别（规则匹配）")
    p_classify.add_argument("--desc", required=True, help="结构/生活方式等特征描述")

    p_compare = sub.add_parser("compare", help="对比 2..8 种微生物")
    p_compare.add_argument("--names", required=True,
                           help="逗号分隔的名称，如：大肠杆菌,酵母菌,流感病毒")

    p_quiz = sub.add_parser("quiz", help="生成四选一练习题")
    p_quiz.add_argument("--count", type=int, default=10, help="题目数量 1..30（默认 10）")
    p_quiz.add_argument("--seed", type=int, default=1, help="随机种子 0..2147483647（默认 1）")

    p_cards = sub.add_parser("cards", help="生成正反面知识卡片 HTML")
    p_cards.add_argument("-o", dest="out", required=True, help="输出 HTML 文件路径")

    p_sheet = sub.add_parser("sheet", help="生成 A4 练习纸 HTML")
    p_sheet.add_argument("--count", type=int, default=8, help="题目数量 1..30（默认 8）")
    p_sheet.add_argument("--seed", type=int, default=1, help="随机种子 0..2147483647（默认 1）")
    p_sheet.add_argument("-o", dest="out", required=True, help="输出 HTML 文件路径")
    p_sheet.add_argument("--answers", action="store_true", help="附加参考答案页")

    p_demo = sub.add_parser("demo", help="生成三大类对比图与辩证页 HTML")
    p_demo.add_argument("-o", dest="out", required=True, help="输出 HTML 文件路径")

    return parser


def _run(args: argparse.Namespace) -> int:
    """执行子命令并返回退出码。"""
    command = args.command
    if command == "list":
        if args.gtype is not None:
            group = normalize_group(args.gtype)
            items = [item for item in ITEMS if item.group == group]
            print("共 %d 种微生物（%s）：" % (len(items), group))
        else:
            items = ITEMS
            print("共 %d 种微生物：" % len(items))
        for item in items:
            print("- %s（%s）：%s" % (item.name, item.group, item.structure))
        return 0

    if command == "show":
        item = find(args.name)
        print("名称：%s" % item.name)
        print("类别：%s" % item.group)
        print("结构要点：%s" % item.structure)
        print("营养方式：%s" % item.nutrition)
        print("繁殖方式：%s" % item.reproduction)
        print("益处：%s" % item.good)
        print("害处：%s" % item.bad)
        print("常见例子：%s" % item.example)
        return 0

    if command == "classify":
        group, hits = classify_by_keywords(args.desc)
        print("判断结果：%s" % group)
        if hits:
            print("命中关键词：%s" % "、".join(hits))
        print("说明：规则匹配，仅供参考，不做自由语义判断")
        return 0

    if command == "compare":
        names = _parse_names(args.names)
        items = [find(name) for name in names]
        columns = [item.name for item in items]
        labels: List[str] = ["类别", "有无细胞核", "繁殖方式", "益处", "害处"]
        rows: List[List[str]] = [
            [item.group for item in items],
            [nucleus_info(item) for item in items],
            [item.reproduction for item in items],
            [item.good for item in items],
            [item.bad for item in items],
        ]
        _print_table(labels, columns, rows)
        return 0

    if command == "quiz":
        count = _check_count(args.count)
        seed = _check_seed(args.seed)
        items = make_quiz(count, seed)
        for i, item in enumerate(items, start=1):
            print("第 %d 题：%s" % (i, item.question))
            for idx, choice in enumerate(item.choices):
                print("  %s. %s" % ("ABCD"[idx], choice))
            print("答案：%s" % item.answer)
        return 0

    if command == "cards":
        _write_file(args.out, render_cards())
        print("已生成：%s" % args.out)
        return 0

    if command == "sheet":
        count = _check_count(args.count)
        seed = _check_seed(args.seed)
        questions = make_questions(count, seed)
        _write_file(args.out, render_sheet(questions, bool(args.answers)))
        print("已生成：%s" % args.out)
        return 0

    if command == "demo":
        _write_file(args.out, render_demo())
        print("已生成：%s" % args.out)
        return 0

    raise ValueError("未知子命令：%s" % command)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """命令行入口。返回退出码：0 成功，2 输入非法或写文件失败。"""
    _ensure_utf8_console()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return _run(args)
    except (TypeError, ValueError) as exc:
        print("错误：%s" % exc, file=sys.stderr)
        return 2
