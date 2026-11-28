# -*- coding: utf-8 -*-
"""微生物内置数据与规则匹配分类。

本模块只使用 Python 标准库，兼容 Python 3.9。
数据为初中生物教学用简化内容，规则匹配仅供参考。
"""

from dataclasses import dataclass
from typing import List, Tuple


@dataclass(frozen=True)
class Microbe:
    """一种微生物的数据项。

    字段说明：
    - name: 名称
    - group: 类别（细菌/真菌/病毒）
    - structure: 结构要点（含有无细胞核、细胞壁、叶绿体等信息）
    - nutrition: 营养方式
    - reproduction: 繁殖方式
    - good: 对人有益的例证
    - bad: 对人有害的例证
    - example: 常见例子
    """

    name: str
    group: str
    structure: str
    nutrition: str
    reproduction: str
    good: str
    bad: str
    example: str


# 类别固定顺序
GROUPS: List[str] = ["细菌", "真菌", "病毒"]

# 内置微生物数据（细菌 10 条、真菌 8 条、病毒 8 条，共 26 条）
ITEMS: List[Microbe] = [
    Microbe(
        name="大肠杆菌",
        group="细菌",
        structure="单细胞，有细胞壁，没有成形的细胞核（只有拟核），没有叶绿体",
        nutrition="异养，腐生，也能与人体共生",
        reproduction="分裂繁殖",
        good="在肠道内帮助合成维生素、参与食物消化",
        bad="超标会引起食物中毒、腹泻",
        example="生活在人和动物肠道中，是肠道正常菌群的主要成员",
    ),
    Microbe(
        name="乳酸菌",
        group="细菌",
        structure="单细胞，有细胞壁，没有成形的细胞核，没有叶绿体",
        nutrition="异养，腐生，分解糖类产生乳酸",
        reproduction="分裂繁殖",
        good="制作酸奶、泡菜，帮助调节肠道菌群",
        bad="食物储存不当会腐败变酸",
        example="酸奶、酸菜、泡菜的制作都离不开乳酸菌",
    ),
    Microbe(
        name="枯草杆菌",
        group="细菌",
        structure="单细胞，有细胞壁，没有成形的细胞核，能形成芽孢抵抗不良环境",
        nutrition="异养，腐生",
        reproduction="分裂繁殖",
        good="分解有机物、参与物质循环，可用于生产淀粉酶等",
        bad="使食物腐败变质",
        example="广泛分布在土壤、水和空气中",
    ),
    Microbe(
        name="金黄色葡萄球菌",
        group="细菌",
        structure="单细胞，有细胞壁，没有成形的细胞核，没有叶绿体",
        nutrition="异养，腐生或寄生",
        reproduction="分裂繁殖",
        good="少数菌株用于科研和教学",
        bad="引起皮肤化脓感染、食物中毒",
        example="常引起伤口感染化脓",
    ),
    Microbe(
        name="肺炎链球菌",
        group="细菌",
        structure="单细胞，有细胞壁，没有成形的细胞核，没有叶绿体",
        nutrition="异养，寄生",
        reproduction="分裂繁殖",
        good="部分菌株用于疫苗与科研",
        bad="引起肺炎、中耳炎等疾病",
        example="可引起大叶性肺炎",
    ),
    Microbe(
        name="结核杆菌",
        group="细菌",
        structure="单细胞，有细胞壁，没有成形的细胞核，没有叶绿体",
        nutrition="异养，寄生",
        reproduction="分裂繁殖",
        good="减毒株用于制备卡介苗",
        bad="引起肺结核，是严重传染病的病原体",
        example="引起肺结核，主要通过呼吸道传播",
    ),
    Microbe(
        name="硝化细菌",
        group="细菌",
        structure="单细胞，有细胞壁，没有成形的细胞核，没有叶绿体",
        nutrition="自养，化能合成作用，把氨氧化成硝酸盐",
        reproduction="分裂繁殖",
        good="把氨转化为硝酸盐，为植物提供氮素养料",
        bad="一般不会直接使人患病",
        example="生活在土壤中，参与氮循环",
    ),
    Microbe(
        name="蓝细菌",
        group="细菌",
        structure="单细胞，有细胞壁，没有成形的细胞核，含叶绿素能进行光合作用",
        nutrition="自养，光合作用",
        reproduction="分裂繁殖",
        good="产生氧气、固氮，是生态系统的生产者",
        bad="水体富营养化时大量繁殖会形成水华",
        example="在湖泊、池塘中大量繁殖可形成水华",
    ),
    Microbe(
        name="甲烷菌",
        group="细菌",
        structure="单细胞，有细胞壁，没有成形的细胞核，没有叶绿体",
        nutrition="异养，腐生，无氧条件下分解有机物产生甲烷",
        reproduction="分裂繁殖",
        good="产生沼气（甲烷），用作清洁能源",
        bad="管理不当可能带来安全隐患",
        example="在沼气池中产生沼气",
    ),
    Microbe(
        name="破伤风杆菌",
        group="细菌",
        structure="单细胞，有细胞壁，没有成形的细胞核，能形成芽孢",
        nutrition="异养，腐生，厌氧生活",
        reproduction="分裂繁殖",
        good="用于科研中研究毒素",
        bad="伤口深而缺氧时感染，产生毒素引起破伤风",
        example="广泛存在于土壤和灰尘中",
    ),
    Microbe(
        name="酵母菌",
        group="真菌",
        structure="单细胞，有细胞壁，有成形的细胞核，没有叶绿体",
        nutrition="异养，腐生",
        reproduction="出芽繁殖，也能进行孢子生殖",
        good="酿酒、发面做馒头和面包，生产维生素等",
        bad="食物储存不当会使食物腐败变质",
        example="酿酒和做馒头、面包时使用的酵母",
    ),
    Microbe(
        name="青霉",
        group="真菌",
        structure="多细胞，由菌丝构成，有细胞核，没有叶绿体",
        nutrition="异养，腐生",
        reproduction="孢子生殖",
        good="产生青霉素（抗生素），分解有机物",
        bad="使水果、粮食霉变",
        example="产生青霉素的霉菌",
    ),
    Microbe(
        name="曲霉",
        group="真菌",
        structure="多细胞，由菌丝构成，有细胞核，没有叶绿体",
        nutrition="异养，腐生",
        reproduction="孢子生殖",
        good="用于制酱、酿酒和生产酶制剂",
        bad="黄曲霉产生黄曲霉毒素，有致癌风险",
        example="酱油、腐乳的酿造中常使用曲霉",
    ),
    Microbe(
        name="蘑菇",
        group="真菌",
        structure="多细胞，有菌丝和子实体，有细胞核，没有叶绿体",
        nutrition="异养，腐生",
        reproduction="孢子生殖",
        good="美味食用菌，营养丰富",
        bad="误食毒蘑菇会中毒甚至死亡",
        example="香菇、平菇、金针菇等都是蘑菇",
    ),
    Microbe(
        name="木耳",
        group="真菌",
        structure="多细胞，有菌丝和子实体，有细胞核，没有叶绿体",
        nutrition="异养，腐生",
        reproduction="孢子生殖",
        good="常见食用菌，营养丰富",
        bad="变质木耳食用后可能中毒",
        example="常生长在枯木上，是常见食用菌",
    ),
    Microbe(
        name="灵芝",
        group="真菌",
        structure="多细胞，有菌丝和子实体，有细胞核，没有叶绿体",
        nutrition="异养，腐生",
        reproduction="孢子生殖",
        good="药用真菌，被用于保健",
        bad="不宜滥用，过量食用可能有风险",
        example="名贵中药材，常生于阔叶树的枯木上",
    ),
    Microbe(
        name="毛霉",
        group="真菌",
        structure="多细胞，由菌丝构成，有细胞核，没有叶绿体",
        nutrition="异养，腐生",
        reproduction="孢子生殖",
        good="制作腐乳时使豆腐发酵",
        bad="使食物腐烂变质",
        example="腐乳的制作离不开毛霉",
    ),
    Microbe(
        name="冬虫夏草菌",
        group="真菌",
        structure="多细胞，有菌丝，有细胞核，没有叶绿体",
        nutrition="寄生或腐生",
        reproduction="孢子生殖",
        good="名贵滋补药材",
        bad="使昆虫死亡，过度采集破坏生态",
        example="寄生在蝙蝠蛾幼虫体内形成的虫草",
    ),
    Microbe(
        name="流感病毒",
        group="病毒",
        structure="无细胞结构，由蛋白质外壳和内部的核酸（RNA）构成",
        nutrition="寄生，只能在活细胞内生活",
        reproduction="在宿主细胞内复制增殖",
        good="用于疫苗研发和科学研究",
        bad="引起流行性感冒，传播快",
        example="引起人流感、禽流感",
    ),
    Microbe(
        name="噬菌体",
        group="病毒",
        structure="无细胞结构，由蛋白质外壳和内部的核酸（DNA）构成",
        nutrition="寄生，专门寄生在细菌体内",
        reproduction="在细菌细胞内复制增殖",
        good="可用于治疗细菌感染，是科研常用工具",
        bad="使有益细菌死亡",
        example="专门侵染细菌的病毒",
    ),
    Microbe(
        name="HIV",
        group="病毒",
        structure="无细胞结构，由蛋白质外壳和内部的核酸（RNA）构成",
        nutrition="寄生，主要侵染人体免疫细胞",
        reproduction="在宿主细胞内复制增殖",
        good="用于研究人体免疫系统",
        bad="破坏免疫系统，引起艾滋病",
        example="通过血液、母婴和性接触传播",
    ),
    Microbe(
        name="乙肝病毒",
        group="病毒",
        structure="无细胞结构，由蛋白质外壳和内部的核酸（DNA）构成",
        nutrition="寄生，主要侵染肝细胞",
        reproduction="在宿主细胞内复制增殖",
        good="疫苗预防效果好，推动疫苗研究",
        bad="引起乙型肝炎，可能发展为肝硬化、肝癌",
        example="通过血液和体液传播",
    ),
    Microbe(
        name="新冠病毒",
        group="病毒",
        structure="无细胞结构，由蛋白质外壳和内部的核酸（RNA）构成",
        nutrition="寄生，只能在活细胞内生活",
        reproduction="在宿主细胞内复制增殖",
        good="推动疫苗研发与公共卫生建设",
        bad="引起呼吸道传染病，造成大流行",
        example="引起新型冠状病毒肺炎",
    ),
    Microbe(
        name="烟草花叶病毒",
        group="病毒",
        structure="无细胞结构，由蛋白质外壳和内部的核酸（RNA）构成",
        nutrition="寄生，侵染烟草等植物",
        reproduction="在宿主细胞内复制增殖",
        good="是科研中最早发现的病毒之一",
        bad="使烟草等植物患病减产",
        example="最早被发现的病毒，侵染烟草",
    ),
    Microbe(
        name="狂犬病毒",
        group="病毒",
        structure="无细胞结构，由蛋白质外壳和内部的核酸（RNA）构成",
        nutrition="寄生，只能生活在活细胞内",
        reproduction="在宿主细胞内复制增殖",
        good="疫苗可有效预防狂犬病",
        bad="引起狂犬病，致死率极高",
        example="被携带病毒的动物咬伤后感染",
    ),
    Microbe(
        name="水痘病毒",
        group="病毒",
        structure="无细胞结构，由蛋白质外壳和内部的核酸（DNA）构成",
        nutrition="寄生，侵染皮肤和神经细胞",
        reproduction="在宿主细胞内复制增殖",
        good="疫苗预防效果好",
        bad="引起水痘，皮肤出现疱疹",
        example="通过飞沫和接触传播",
    ),
]

# 内置分类规则（顺序即优先级）：先检查最明确的关键词，再逐级判定。
# 每条规则为 (关键词列表, 类别)，第一个命中关键词的规则决定类别。
_CLASSIFY_RULES: List[Tuple[List[str], str]] = [
    (["没有成形的细胞核", "无成形的细胞核", "不成形的细胞核", "无细胞核", "没有细胞核"], "细菌"),
    (["无细胞结构", "没有细胞结构", "蛋白质外壳", "寄生", "核酸", "DNA", "RNA", "遗传物质", "复制增殖"], "病毒"),
    (["细胞核", "孢子", "菌丝", "腐生", "出芽", "子实体", "真核", "霉菌", "酵母"], "真菌"),
    (["分裂繁殖", "拟核", "芽孢", "细胞壁", "原核", "荚膜"], "细菌"),
]


def _validate_data() -> None:
    """模块加载时校验内置数据的完整性与一致性。"""
    seen: List[str] = []
    for item in ITEMS:
        if item.group not in GROUPS:
            raise ValueError("内置数据类别非法：%s" % item.group)
        for field in (item.name, item.structure, item.nutrition,
                      item.reproduction, item.good, item.bad, item.example):
            if not field or not field.strip():
                raise ValueError("内置数据存在空字段：%s" % item.name)
        if item.name in seen:
            raise ValueError("内置数据名称重复：%s" % item.name)
        seen.append(item.name)
    if len(ITEMS) < 24:
        raise ValueError("内置数据不足 24 条")
    for group in GROUPS:
        if not any(item.group == group for item in ITEMS):
            raise ValueError("缺少类别数据：%s" % group)


def normalize_group(text: str) -> str:
    """把用户输入的类别文本规范化为固定类别之一。

    未知类别抛出中文 ValueError 并列出可选值。
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("类别不能为空，可选：%s" % "、".join(GROUPS))
    value = text.strip()
    if value in GROUPS:
        return value
    raise ValueError("未知类别：%s，可选：%s" % (value, "、".join(GROUPS)))


def find(name: str) -> Microbe:
    """按名称查找微生物，未知名称抛出中文 ValueError 并列出可选。"""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("名称不能为空，可选：%s 等" % "、".join([m.name for m in ITEMS[:5]]))
    value = name.strip()
    for item in ITEMS:
        if item.name == value:
            return item
    options = "、".join([m.name for m in ITEMS[:5]])
    raise ValueError("未找到微生物「%s」，可选：%s 等" % (value, options))


def classify_by_keywords(text: str) -> Tuple[str, List[str]]:
    """按内置关键词规则判断微生物类别。

    返回 (类别, 命中关键词列表)。空输入抛出中文 ValueError；
    无任何关键词命中时返回 ("无法判断", [])，不抛错。
    这是规则匹配，仅供参考，不做自由语义判断。
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("描述不能为空")
    value = text.strip()
    for keywords, group in _CLASSIFY_RULES:
        hits = [kw for kw in keywords if kw in value]
        if hits:
            return (group, hits)
    return ("无法判断", [])


def nucleus_info(item: Microbe) -> str:
    """返回微生物「有无细胞核」的简明信息，供对比表使用。"""
    if item.group == "病毒":
        return "无细胞结构"
    if item.group == "细菌":
        return "没有成形的细胞核"
    return "有成形的细胞核"


_validate_data()
