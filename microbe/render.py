# -*- coding: utf-8 -*-
"""HTML/SVG 渲染：知识卡片、A4 练习纸、对比图与辩证页。

HTML/SVG 一律使用字符串拼接，并对所有文本做 html.escape。
只使用 Python 标准库，兼容 Python 3.9。
"""

import html
from typing import List, Sequence

from .data import GROUPS, ITEMS
from .quiz import Question


def _esc(text: str) -> str:
    """对文本做 HTML 转义，防止破坏页面结构。"""
    return html.escape(text, quote=True)


def _svg_cell(group: str) -> str:
    """返回某个类别微生物的细胞结构 SVG 示意（简化教学图，非真实比例）。"""
    parts: List[str] = ['<svg width="220" height="170" viewBox="0 0 220 170" '
                        'xmlns="http://www.w3.org/2000/svg">']
    if group == "细菌":
        parts.append('<rect x="20" y="30" width="180" height="110" rx="12" '
                     'fill="#e8f5e9" stroke="#2e7d32" stroke-width="3"/>')
        parts.append('<text x="110" y="18" text-anchor="middle" font-size="14" fill="#1b5e20">%s</text>'
                     % _esc("细菌（原核生物）"))
        parts.append('<text x="110" y="156" text-anchor="middle" font-size="12" fill="#333">%s</text>'
                     % _esc("细胞壁"))
        parts.append('<circle cx="110" cy="90" r="22" fill="#ffecb3" stroke="#f9a825" stroke-width="2"/>')
        parts.append('<text x="110" y="88" text-anchor="middle" font-size="10" fill="#e65100">%s</text>'
                     % _esc("DNA"))
        parts.append('<text x="110" y="102" text-anchor="middle" font-size="10" fill="#e65100">%s</text>'
                     % _esc("（拟核）"))
        parts.append('<text x="110" y="126" text-anchor="middle" font-size="11" fill="#333">%s</text>'
                     % _esc("没有成形的细胞核"))
    elif group == "真菌":
        parts.append('<rect x="20" y="30" width="180" height="110" rx="12" '
                     'fill="#e3f2fd" stroke="#1565c0" stroke-width="3"/>')
        parts.append('<text x="110" y="18" text-anchor="middle" font-size="14" fill="#0d47a1">%s</text>'
                     % _esc("真菌（真核生物）"))
        parts.append('<text x="110" y="156" text-anchor="middle" font-size="12" fill="#333">%s</text>'
                     % _esc("细胞壁"))
        parts.append('<circle cx="110" cy="80" r="26" fill="#bbdefb" stroke="#1565c0" stroke-width="2"/>')
        parts.append('<circle cx="110" cy="80" r="10" fill="#1e88e5"/>')
        parts.append('<text x="110" y="112" text-anchor="middle" font-size="11" fill="#333">%s</text>'
                     % _esc("有成形的细胞核"))
    else:
        parts.append('<polygon points="110,30 180,70 180,130 110,170 40,130 40,70" '
                     'fill="#fce4ec" stroke="#c2185b" stroke-width="3"/>')
        parts.append('<text x="110" y="18" text-anchor="middle" font-size="14" fill="#880e4f">%s</text>'
                     % _esc("病毒（无细胞结构）"))
        parts.append('<text x="110" y="96" text-anchor="middle" font-size="11" fill="#880e4f">%s</text>'
                     % _esc("蛋白质外壳"))
        parts.append('<circle cx="110" cy="112" r="14" fill="#f8bbd0" stroke="#c2185b" stroke-width="2"/>')
        parts.append('<text x="110" y="132" text-anchor="middle" font-size="11" fill="#333">%s</text>'
                     % _esc("核酸"))
    parts.append("</svg>")
    return "".join(parts)


def _page(title: str, body: str, style: str) -> str:
    """拼装一个完整的 HTML 页面。"""
    lines: List[str] = [
        "<!DOCTYPE html>",
        '<html lang="zh-CN">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>%s</title>" % _esc(title),
        "<style>%s</style>" % style,
        "</head>",
        "<body>",
        body,
        "</body>",
        "</html>",
    ]
    return "\n".join(lines)


def render_cards() -> str:
    """生成正反面知识卡片 HTML（正面名称，背面类别与要点）。"""
    style = (
        "body{font-family:'PingFang SC','Microsoft YaHei',sans-serif;"
        "max-width:900px;margin:24px auto;padding:0 16px;color:#333}"
        "h1{text-align:center;color:#1b5e20}"
        ".grid{display:flex;flex-wrap:wrap;gap:18px;justify-content:center}"
        ".card{width:210px;height:150px;perspective:900px}"
        ".card-inner{position:relative;width:100%;height:100%;"
        "transition:transform .6s;transform-style:preserve-3d}"
        ".card:hover .card-inner{transform:rotateY(180deg)}"
        ".face{position:absolute;left:0;top:0;width:100%;height:100%;"
        "backface-visibility:hidden;border-radius:10px;box-sizing:border-box;"
        "display:flex;flex-direction:column;align-items:center;justify-content:center;"
        "padding:12px;text-align:center}"
        ".front{background:#e8f5e9;border:2px solid #2e7d32}"
        ".back{background:#fff8e1;border:2px solid #f9a825;transform:rotateY(180deg)}"
        ".front .name{font-size:22px;font-weight:bold;color:#1b5e20}"
        ".front .grp{font-size:13px;color:#558b2f;margin-top:6px}"
        ".back .label{font-size:11px;color:#8d6e63}"
        ".back .info{font-size:12px;color:#333;margin-top:4px}"
    )
    cards: List[str] = []
    for item in ITEMS:
        cards.append(
            '<div class="card"><div class="card-inner">'
            '<div class="face front"><div class="name">%s</div>'
            '<div class="grp">%s</div></div>'
            '<div class="face back"><div class="label">类别：%s</div>'
            '<div class="label">结构要点：</div><div class="info">%s</div>'
            '<div class="label">常见例子：</div><div class="info">%s</div></div>'
            "</div></div>"
            % (_esc(item.name), _esc(item.group), _esc(item.group),
               _esc(item.structure), _esc(item.example))
        )
    body = '<h1>微生物知识卡片</h1><div class="grid">%s</div>' % "".join(cards)
    return _page("微生物知识卡片", body, style)


def render_sheet(questions: Sequence[Question], answers: bool) -> str:
    """生成 A4 练习纸 HTML；answers 为 True 时附加参考答案页。"""
    style = (
        "@page{size:A4;margin:2cm}"
        "body{font-family:'PingFang SC','Microsoft YaHei',sans-serif;"
        "color:#222;max-width:760px;margin:0 auto;padding:24px}"
        "h1{text-align:center;color:#1565c0}"
        ".meta{display:flex;justify-content:space-between;margin:12px 0}"
        "ol.qlist{padding-left:22px}"
        "li.q{margin:0 0 26px 0}"
        ".qt{font-size:14px;line-height:1.7}"
        ".aline{border-bottom:1px solid #999;margin-top:34px}"
        "h2{color:#2e7d32;border-top:2px dashed #bbb;padding-top:14px}"
        ".ans{font-size:14px;margin:4px 0}"
    )
    body: List[str] = [
        "<h1>微生物练习纸</h1>",
        '<div class="meta"><span>姓名：________</span><span>日期：________</span></div>',
        '<ol class="qlist">',
    ]
    for i, question in enumerate(questions, start=1):
        body.append('<li class="q"><div class="qt">%d. %s</div><div class="aline"></div></li>'
                    % (i, _esc(question.text)))
    body.append("</ol>")
    if answers:
        body.append('<h2>参考答案</h2><ol class="qlist">')
        for i, question in enumerate(questions, start=1):
            body.append('<li class="ans">%d. %s</li>' % (i, _esc(question.answer)))
        body.append("</ol>")
    return _page("微生物练习纸", "".join(body), style)


def render_demo() -> str:
    """生成三大类对比图（SVG 细胞结构示意）与「有益也有害」辩证页。"""
    style = (
        "body{font-family:'PingFang SC','Microsoft YaHei',sans-serif;"
        "max-width:900px;margin:24px auto;padding:0 16px;color:#333}"
        "h1,h2{text-align:center}"
        "h1{color:#1b5e20}h2{color:#1565c0;margin-top:40px}"
        ".svgrow{display:flex;flex-wrap:wrap;gap:14px;justify-content:center}"
        "svg{background:#fafafa;border:1px solid #e0e0e0;border-radius:8px}"
        ".note{text-align:center;color:#757575;font-size:12px;margin-top:10px}"
        "table{border-collapse:collapse;margin:14px auto;width:100%}"
        "th,td{border:1px solid #bbb;padding:8px 10px;font-size:13px}"
        "th{background:#e8f5e9}.dial{background:#fff8e1;border-left:5px solid #f9a825;"
        "padding:10px 14px;margin:10px 0}"
    )
    svgs = "".join('<div>%s</div>' % _svg_cell(g) for g in GROUPS)
    header_rows: List[str] = [
        "<tr><th>对比项</th><th>细菌</th><th>真菌</th><th>病毒</th></tr>",
    ]
    rows = [
        ("细胞核", "没有成形的细胞核", "有成形的细胞核", "无细胞结构"),
        ("细胞壁", "有", "有", "无"),
        ("叶绿体", "没有（蓝细菌含叶绿素）", "没有", "没有"),
        ("代表生物", "大肠杆菌、乳酸菌", "酵母菌、青霉、蘑菇", "流感病毒、噬菌体、HIV"),
        ("繁殖方式", "分裂繁殖", "孢子生殖、出芽繁殖", "在宿主细胞内复制增殖"),
    ]
    for label, b, f, v in rows:
        header_rows.append("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>"
                           % (_esc(label), _esc(b), _esc(f), _esc(v)))
    table = "<table>%s</table>" % "".join(header_rows)

    dialogs: List[str] = []
    pairs = [
        ("大肠杆菌", "肠道内帮助合成维生素", "超标会引起食物中毒、腹泻"),
        ("酵母菌", "酿酒、发面做馒头和面包", "食物储存不当会腐败变质"),
        ("青霉", "产生青霉素（抗生素）", "使水果、粮食霉变"),
        ("噬菌体", "可用于治疗细菌感染", "使有益细菌死亡"),
    ]
    for name, good, bad in pairs:
        dialogs.append(
            '<div class="dial"><strong>%s</strong>：有益的一面是 %s；有害的一面是 %s。</div>'
            % (_esc(name), _esc(good), _esc(bad))
        )

    body: List[str] = [
        "<h1>微生物三大类对比</h1>",
        '<div class="svgrow">%s</div>' % svgs,
        '<p class="note">示意图为简化教学图，非真实比例。</p>',
        "<h2>三大类对比表</h2>",
        table,
        "<h2>微生物：有益也有害</h2>",
        '<p>同一种微生物往往既对人类有益，也可能带来危害，辩证看待很重要：</p>',
        "".join(dialogs),
    ]
    return _page("微生物对比与辩证", "".join(body), style)
