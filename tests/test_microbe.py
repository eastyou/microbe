# -*- coding: utf-8 -*-
"""microbe 项目单元测试（仅用 unittest，兼容 Python 3.9）。"""

import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from html.parser import HTMLParser
from typing import List

import microbe
from microbe import (
    GROUPS,
    ITEMS,
    Microbe,
    Question,
    QuizItem,
    classify_by_keywords,
    find,
    make_questions,
    make_quiz,
    normalize_group,
    nucleus_info,
    render_cards,
    render_demo,
    render_sheet,
)
from microbe.cli import main

_REPRESENTATIVES = ["大肠杆菌", "乳酸菌", "酵母菌", "青霉", "蘑菇", "流感病毒", "噬菌体", "HIV"]


class _HtmlCheck(HTMLParser):
    """简单的 HTML 结构校验器。"""

    def __init__(self) -> None:
        HTMLParser.__init__(self)
        self.errors: List[str] = []
        self.saw_html = False
        self.saw_body = False

    def handle_starttag(self, tag: str, attrs: List[tuple]) -> None:
        if tag == "html":
            self.saw_html = True
        if tag == "body":
            self.saw_body = True
        if tag == "script":
            self.errors.append("unexpected script tag")


class DataTests(unittest.TestCase):
    """内置数据完整性。"""

    def test_items_at_least_24(self) -> None:
        self.assertGreaterEqual(len(ITEMS), 24)

    def test_names_unique(self) -> None:
        names = [item.name for item in ITEMS]
        self.assertEqual(len(names), len(set(names)))

    def test_groups_fixed_order(self) -> None:
        self.assertEqual(GROUPS, ["细菌", "真菌", "病毒"])

    def test_every_item_group_valid(self) -> None:
        for item in ITEMS:
            self.assertIn(item.group, GROUPS)

    def test_every_item_fields_nonempty(self) -> None:
        for item in ITEMS:
            for field in (item.name, item.structure, item.nutrition,
                          item.reproduction, item.good, item.bad, item.example):
                self.assertTrue(field and field.strip())

    def test_representatives_present(self) -> None:
        names = [item.name for item in ITEMS]
        for name in _REPRESENTATIVES:
            self.assertIn(name, names)

    def test_each_group_has_items(self) -> None:
        for group in GROUPS:
            self.assertTrue(any(item.group == group for item in ITEMS))

    def test_microbe_is_dataclass(self) -> None:
        item = ITEMS[0]
        self.assertIsInstance(item, Microbe)
        self.assertEqual(item.name, ITEMS[0].name)

    def test_structure_mentions_nucleus(self) -> None:
        for item in ITEMS:
            self.assertTrue("细胞核" in item.structure
                            or "无细胞结构" in item.structure
                            or "没有细胞结构" in item.structure)


class NormalizeGroupTests(unittest.TestCase):
    """normalize_group 校验。"""

    def test_normalize_bacteria(self) -> None:
        self.assertEqual(normalize_group("细菌"), "细菌")

    def test_normalize_fungus(self) -> None:
        self.assertEqual(normalize_group("真菌"), "真菌")

    def test_normalize_virus(self) -> None:
        self.assertEqual(normalize_group("病毒"), "病毒")

    def test_normalize_strips_whitespace(self) -> None:
        self.assertEqual(normalize_group(" 细菌 "), "细菌")

    def test_normalize_unknown_raises(self) -> None:
        with self.assertRaises(ValueError):
            normalize_group("原生动物")

    def test_normalize_unknown_message_lists_options(self) -> None:
        with self.assertRaises(ValueError) as cm:
            normalize_group("古菌")
        message = str(cm.exception)
        self.assertIn("细菌", message)
        self.assertIn("真菌", message)
        self.assertIn("病毒", message)

    def test_normalize_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            normalize_group("")
        with self.assertRaises(ValueError):
            normalize_group("   ")


class FindTests(unittest.TestCase):
    """find 校验。"""

    def test_find_known(self) -> None:
        item = find("大肠杆菌")
        self.assertEqual(item.group, "细菌")

    def test_find_returns_matching_fields(self) -> None:
        item = find("酵母菌")
        self.assertEqual(item.name, "酵母菌")
        self.assertEqual(item.group, "真菌")
        self.assertTrue(item.good and item.bad)

    def test_find_strips(self) -> None:
        self.assertEqual(find(" 青霉 ").name, "青霉")

    def test_find_unknown_raises(self) -> None:
        with self.assertRaises(ValueError):
            find("奥特曼")

    def test_find_unknown_message_lists_options(self) -> None:
        with self.assertRaises(ValueError) as cm:
            find("奥特曼")
        message = str(cm.exception)
        for name in [item.name for item in ITEMS[:5]]:
            self.assertIn(name, message)

    def test_find_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            find("")
        with self.assertRaises(ValueError):
            find("   ")


class ClassifyTests(unittest.TestCase):
    """classify_by_keywords 规则匹配。"""

    def test_classify_example_bacteria(self) -> None:
        group, hits = classify_by_keywords("有细胞壁但没有成形的细胞核，靠分裂繁殖")
        self.assertEqual(group, "细菌")
        self.assertTrue(hits)

    def test_classify_no_nucleus_bacteria(self) -> None:
        self.assertEqual(classify_by_keywords("没有成形的细胞核")[0], "细菌")

    def test_classify_nucleoid_bacteria(self) -> None:
        self.assertEqual(classify_by_keywords("体内有拟核")[0], "细菌")

    def test_classify_fission_bacteria(self) -> None:
        self.assertEqual(classify_by_keywords("靠分裂繁殖")[0], "细菌")

    def test_classify_cell_wall_bacteria(self) -> None:
        self.assertEqual(classify_by_keywords("有细胞壁")[0], "细菌")

    def test_classify_virus_no_cell_structure(self) -> None:
        self.assertEqual(classify_by_keywords("没有细胞结构")[0], "病毒")

    def test_classify_virus_parasite(self) -> None:
        self.assertEqual(classify_by_keywords("寄生在活细胞内生活")[0], "病毒")

    def test_classify_virus_nucleic_acid(self) -> None:
        self.assertEqual(classify_by_keywords("由核酸和蛋白质组成")[0], "病毒")

    def test_classify_virus_protein_shell(self) -> None:
        self.assertEqual(classify_by_keywords("有蛋白质外壳")[0], "病毒")

    def test_classify_fungus_nucleus(self) -> None:
        self.assertEqual(classify_by_keywords("有成形的细胞核")[0], "真菌")

    def test_classify_fungus_spore(self) -> None:
        self.assertEqual(classify_by_keywords("靠孢子繁殖")[0], "真菌")

    def test_classify_fungus_hypha(self) -> None:
        self.assertEqual(classify_by_keywords("由菌丝构成")[0], "真菌")

    def test_classify_fungus_saprophytic(self) -> None:
        self.assertEqual(classify_by_keywords("腐生生活")[0], "真菌")

    def test_classify_unknown_returns_unable(self) -> None:
        group, hits = classify_by_keywords("颜色是红色的")
        self.assertEqual(group, "无法判断")
        self.assertEqual(hits, [])

    def test_classify_unknown_no_exception(self) -> None:
        group, _ = classify_by_keywords("它今天心情很好")
        self.assertEqual(group, "无法判断")

    def test_classify_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            classify_by_keywords("")
        with self.assertRaises(ValueError):
            classify_by_keywords("   ")

    def test_classify_returns_hits(self) -> None:
        _, hits = classify_by_keywords("没有成形的细胞核，靠分裂繁殖")
        self.assertIn("没有成形的细胞核", hits)

    def test_classify_returns_tuple(self) -> None:
        result = classify_by_keywords("有蛋白质外壳")
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)


class QuizTests(unittest.TestCase):
    """make_quiz 校验。"""

    def test_quiz_count_matches(self) -> None:
        self.assertEqual(len(make_quiz(10, 1)), 10)

    def test_quiz_choices_have_four(self) -> None:
        for item in make_quiz(10, 1):
            self.assertEqual(len(item.choices), 4)

    def test_quiz_choices_unique(self) -> None:
        for item in make_quiz(10, 1):
            self.assertEqual(len(set(item.choices)), 4)

    def test_quiz_choices_contain_answer(self) -> None:
        for item in make_quiz(10, 1):
            self.assertIn(item.answer, item.choices)

    def test_quiz_answer_in_choices_each_item(self) -> None:
        items = make_quiz(30, 7)
        for item in items:
            self.assertIn(item.answer, item.choices)
            self.assertEqual(len(item.choices), 4)

    def test_quiz_seed_reproducible(self) -> None:
        first = make_quiz(10, 42)
        second = make_quiz(10, 42)
        self.assertEqual(first, second)

    def test_quiz_count_1_ok(self) -> None:
        self.assertEqual(len(make_quiz(1, 5)), 1)

    def test_quiz_count_30_ok(self) -> None:
        self.assertEqual(len(make_quiz(30, 5)), 30)

    def test_quiz_count_0_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(0, 1)

    def test_quiz_count_31_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(31, 1)

    def test_quiz_count_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(-1, 1)

    def test_quiz_count_bool_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(True, 1)

    def test_quiz_seed_0_ok(self) -> None:
        self.assertEqual(len(make_quiz(3, 0)), 3)

    def test_quiz_seed_max_ok(self) -> None:
        self.assertEqual(len(make_quiz(3, 2 ** 31 - 1)), 3)

    def test_quiz_seed_negative_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(5, -1)

    def test_quiz_seed_over_max_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(5, 2 ** 31)

    def test_quiz_seed_bool_raises(self) -> None:
        with self.assertRaises(ValueError):
            make_quiz(5, False)

    def test_quiz_item_is_dataclass(self) -> None:
        item = make_quiz(1, 3)[0]
        self.assertIsInstance(item, QuizItem)
        self.assertTrue(item.question and item.answer)


class QuestionsTests(unittest.TestCase):
    """make_questions 校验。"""

    def test_questions_count_matches(self) -> None:
        self.assertEqual(len(make_questions(8, 1)), 8)

    def test_questions_seed_reproducible(self) -> None:
        self.assertEqual(make_questions(8, 9), make_questions(8, 9))

    def test_questions_count_bounds(self) -> None:
        with self.assertRaises(ValueError):
            make_questions(0, 1)
        with self.assertRaises(ValueError):
            make_questions(31, 1)
        with self.assertRaises(ValueError):
            make_questions(-2, 1)

    def test_questions_four_types_covered(self) -> None:
        qtypes = {q.qtype for q in make_questions(8, 3)}
        self.assertTrue({"type", "fill", "match", "goodbad"} <= qtypes)

    def test_questions_answers_nonempty(self) -> None:
        for question in make_questions(8, 3):
            self.assertTrue(question.answer.strip())

    def test_questions_text_nonempty(self) -> None:
        for question in make_questions(8, 3):
            self.assertTrue(question.text.strip())

    def test_questions_item_is_dataclass(self) -> None:
        question = make_questions(1, 2)[0]
        self.assertIsInstance(question, Question)


class RenderTests(unittest.TestCase):
    """HTML/SVG 渲染校验。"""

    def _check_html(self, content: str) -> None:
        parser = _HtmlCheck()
        parser.feed(content)
        parser.close()
        self.assertTrue(parser.saw_html)
        self.assertTrue(parser.saw_body)
        self.assertEqual(parser.errors, [])

    def test_cards_parse_html(self) -> None:
        self._check_html(render_cards())

    def test_cards_contains_item_names(self) -> None:
        html_text = render_cards()
        for name in ["大肠杆菌", "酵母菌", "流感病毒", "噬菌体", "HIV"]:
            self.assertIn(name, html_text)

    def test_cards_contains_group_names(self) -> None:
        html_text = render_cards()
        for group in GROUPS:
            self.assertIn(group, html_text)

    def test_cards_no_raw_script_tag(self) -> None:
        self.assertNotIn("<script", render_cards())

    def test_sheet_parse_html(self) -> None:
        questions = make_questions(8, 1)
        self._check_html(render_sheet(questions, True))

    def test_sheet_contains_questions(self) -> None:
        questions = make_questions(3, 5)
        html_text = render_sheet(questions, False)
        for question in questions:
            self.assertIn(question.text[:10], html_text)

    def test_sheet_answers_on_contains_answer_page(self) -> None:
        questions = make_questions(4, 1)
        self.assertIn("参考答案", render_sheet(questions, True))

    def test_sheet_answers_off_no_answer_page(self) -> None:
        questions = make_questions(4, 1)
        self.assertNotIn("参考答案", render_sheet(questions, False))

    def test_sheet_empty_questions_ok(self) -> None:
        self._check_html(render_sheet([], False))

    def test_sheet_escapes_text(self) -> None:
        tricky = Question("type", "描述包含 <b>粗体</b> 与 & 符号", "细菌")
        html_text = render_sheet([tricky], False)
        self.assertIn("&lt;b&gt;", html_text)
        self.assertNotIn("<b>粗体</b>", html_text)

    def test_demo_parse_html(self) -> None:
        self._check_html(render_demo())

    def test_demo_contains_svg(self) -> None:
        self.assertIn("<svg", render_demo())

    def test_demo_contains_three_groups(self) -> None:
        html_text = render_demo()
        for group in GROUPS:
            self.assertIn(group, html_text)

    def test_demo_contains_dialectic(self) -> None:
        html_text = render_demo()
        self.assertIn("有益也有害", html_text)
        self.assertIn("辩证", html_text)

    def test_demo_svg_text_escaped(self) -> None:
        html_text = render_demo()
        self.assertNotIn("&<", html_text)


class NucleusInfoTests(unittest.TestCase):
    """nucleus_info 校验。"""

    def test_nucleus_bacteria(self) -> None:
        self.assertEqual(nucleus_info(find("大肠杆菌")), "没有成形的细胞核")

    def test_nucleus_fungus(self) -> None:
        self.assertEqual(nucleus_info(find("酵母菌")), "有成形的细胞核")

    def test_nucleus_virus(self) -> None:
        self.assertEqual(nucleus_info(find("流感病毒")), "无细胞结构")


class CliTests(unittest.TestCase):
    """CLI main 校验（返回码与 stderr）。"""

    def _run_main(self, args: List[str]):
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(args)
        return code, out.getvalue(), err.getvalue()

    def test_main_list_returns_0(self) -> None:
        code, out, _ = self._run_main(["list"])
        self.assertEqual(code, 0)
        self.assertIn("大肠杆菌", out)

    def test_main_list_type_bacteria_returns_0(self) -> None:
        code, out, _ = self._run_main(["list", "--type", "细菌"])
        self.assertEqual(code, 0)
        self.assertIn("大肠杆菌", out)
        self.assertNotIn("流感病毒", out)

    def test_main_list_type_fungus_returns_0(self) -> None:
        code, out, _ = self._run_main(["list", "--type", "真菌"])
        self.assertEqual(code, 0)
        self.assertIn("酵母菌", out)

    def test_main_list_type_virus_returns_0(self) -> None:
        code, out, _ = self._run_main(["list", "--type", "病毒"])
        self.assertEqual(code, 0)
        self.assertIn("流感病毒", out)

    def test_main_list_unknown_type_returns_2(self) -> None:
        code, _, err = self._run_main(["list", "--type", "古菌"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_list_unknown_type_lists_options(self) -> None:
        _, _, err = self._run_main(["list", "--type", "古菌"])
        self.assertIn("细菌", err)
        self.assertIn("病毒", err)

    def test_main_show_known_returns_0(self) -> None:
        code, out, _ = self._run_main(["show", "--name", "大肠杆菌"])
        self.assertEqual(code, 0)
        self.assertIn("类别：细菌", out)
        self.assertIn("繁殖方式", out)

    def test_main_show_output_fields(self) -> None:
        _, out, _ = self._run_main(["show", "--name", "酵母菌"])
        for label in ("名称", "类别", "结构要点", "营养方式", "繁殖方式", "益处", "害处", "常见例子"):
            self.assertIn(label, out)

    def test_main_show_unknown_returns_2(self) -> None:
        code, _, err = self._run_main(["show", "--name", "奥特曼"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_show_empty_name_returns_2(self) -> None:
        code, _, err = self._run_main(["show", "--name", "  "])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_classify_returns_0(self) -> None:
        code, out, _ = self._run_main(
            ["classify", "--desc", "有细胞壁但没有成形的细胞核，靠分裂繁殖"])
        self.assertEqual(code, 0)
        self.assertIn("细菌", out)

    def test_main_classify_output_notes_rule(self) -> None:
        _, out, _ = self._run_main(
            ["classify", "--desc", "有蛋白质外壳，寄生在活细胞内"])
        self.assertIn("规则匹配", out)
        self.assertIn("仅供参考", out)

    def test_main_classify_empty_returns_2(self) -> None:
        code, _, err = self._run_main(["classify", "--desc", "  "])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_compare_returns_0(self) -> None:
        code, out, _ = self._run_main(["compare", "--names", "大肠杆菌,酵母菌,流感病毒"])
        self.assertEqual(code, 0)
        self.assertIn("类别", out)
        self.assertIn("大肠杆菌", out)

    def test_main_compare_one_returns_2(self) -> None:
        code, _, err = self._run_main(["compare", "--names", "大肠杆菌"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_compare_nine_returns_2(self) -> None:
        names = ",".join([item.name for item in ITEMS[:9]])
        code, _, err = self._run_main(["compare", "--names", names])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_compare_unknown_returns_2(self) -> None:
        code, _, err = self._run_main(["compare", "--names", "大肠杆菌,奥特曼"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_quiz_returns_0(self) -> None:
        code, out, _ = self._run_main(["quiz", "--count", "5", "--seed", "2"])
        self.assertEqual(code, 0)
        self.assertIn("第 1 题", out)
        self.assertIn("答案：", out)

    def test_main_quiz_bad_count_returns_2(self) -> None:
        code, _, err = self._run_main(["quiz", "--count", "0"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_quiz_count_over_returns_2(self) -> None:
        code, _, err = self._run_main(["quiz", "--count", "31"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_quiz_bad_seed_returns_2(self) -> None:
        code, _, err = self._run_main(["quiz", "--seed", "-5"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_quiz_seed_over_returns_2(self) -> None:
        code, _, err = self._run_main(["quiz", "--seed", "2147483648"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_cards_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = tmp + "/cards.html"
            code, out, _ = self._run_main(["cards", "-o", path])
            self.assertEqual(code, 0)
            self.assertIn("已生成", out)
            with open(path, "r", encoding="utf-8") as fh:
                content = fh.read()
            self.assertIn("<!DOCTYPE html>", content)
            self.assertIn("微生物知识卡片", content)

    def test_main_cards_bad_path_returns_2(self) -> None:
        code, _, err = self._run_main(["cards", "-o", "/no_such_dir_xyz/cards.html"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_sheet_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = tmp + "/sheet.html"
            code, _, _ = self._run_main(["sheet", "--count", "6", "--seed", "1", "-o", path])
            self.assertEqual(code, 0)
            with open(path, "r", encoding="utf-8") as fh:
                content = fh.read()
            self.assertIn("练习纸", content)
            self.assertNotIn("参考答案", content)

    def test_main_sheet_answers_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = tmp + "/sheet.html"
            code, _, _ = self._run_main(
                ["sheet", "--count", "6", "--seed", "1", "-o", path, "--answers"])
            self.assertEqual(code, 0)
            with open(path, "r", encoding="utf-8") as fh:
                content = fh.read()
            self.assertIn("参考答案", content)

    def test_main_demo_writes_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = tmp + "/demo.html"
            code, _, _ = self._run_main(["demo", "-o", path])
            self.assertEqual(code, 0)
            with open(path, "r", encoding="utf-8") as fh:
                content = fh.read()
            self.assertIn("<svg", content)

    def test_main_demo_bad_path_returns_2(self) -> None:
        code, _, err = self._run_main(["demo", "-o", "/no_such_dir_xyz/demo.html"])
        self.assertEqual(code, 2)
        self.assertIn("错误：", err)

    def test_main_help_exits_zero(self) -> None:
        with self.assertRaises(SystemExit) as cm:
            main(["--help"])
        self.assertEqual(cm.exception.code, 0)

    def test_main_no_command_exits_two(self) -> None:
        with self.assertRaises(SystemExit) as cm:
            main([])
        self.assertEqual(cm.exception.code, 2)


class ApiTests(unittest.TestCase):
    """包公开 API 校验。"""

    def test_version_exists(self) -> None:
        self.assertEqual(microbe.__version__, "0.1.0")

    def test_all_api_exposed(self) -> None:
        for name in ("GROUPS", "ITEMS", "Microbe", "QuizItem", "Question",
                     "normalize_group", "find", "classify_by_keywords",
                     "make_quiz", "make_questions", "render_cards",
                     "render_sheet", "render_demo"):
            self.assertTrue(hasattr(microbe, name))


if __name__ == "__main__":
    unittest.main()
