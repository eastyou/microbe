# microbe

[![CI](https://github.com/eastyou/microbe/actions/workflows/ci.yml/badge.svg)](https://github.com/eastyou/microbe/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-brightgreen.svg)](pyproject.toml)

## 简介

microbe 是一个初中生物「微生物」知识命令行工具，内置 26 条微生物数据（细菌 10 条、真菌 8 条、病毒 8 条），涵盖大肠杆菌、乳酸菌、酵母菌、青霉、蘑菇、流感病毒、噬菌体、HIV 等代表生物。每条数据包含名称、类别、结构要点（有无细胞核、细胞壁、叶绿体）、营养方式、繁殖方式、对人有益与有害的例证以及常见例子。

工具支持按类别列表、详情查看、特征描述判断类别、多物种对比、四选一练习，以及生成 HTML 知识卡片、A4 练习纸和三大类对比示意图。内容为初中生物教学用简化知识，供学习参考。

## 特性

- 内置 26 条微生物数据，覆盖细菌、真菌、病毒三大类，字段完整、经模块加载时自动校验。
- `list` 支持按类别筛选，未知类别给出中文错误并列出可选值。
- `show` 输出单条微生物的类别、结构、营养方式、繁殖方式、利弊与例子。
- `classify` 按内置关键词规则判断类别（如含「细胞核」判断真菌/细菌、含「寄生/核酸」判断病毒），无命中返回「无法判断」；仅规则匹配，仅供参考，不做自由语义判断。
- `compare` 对比 2..8 种微生物（类别、有无细胞核、繁殖方式、益处、害处）。
- `quiz` 生成三类四选一练习（给特征猜类别、给类别猜代表生物、给生物猜利弊），选项互不相同且含正确答案，同一种子结果一致。
- `cards` / `sheet` / `demo` 生成正反面卡片、A4 练习纸（可含答案页）与三大类 SVG 对比及「有益也有害」辩证页 HTML。
- 零第三方依赖，仅用 Python 标准库，兼容 Python 3.9+，全部文本经 HTML 转义。

## 安装

本项目无需安装第三方依赖，克隆或下载后直接在项目目录运行：

```bash
cd microbe
python3 -m microbe --help
```

如需安装为命令（可选）：

```bash
pip install .
microbe --help
```

## 使用

帮助信息：

```
$ python3 -m microbe --help
usage: microbe [-h] {list,show,classify,compare,quiz,cards,sheet,demo} ...

初中生物：微生物知识工具（细菌/真菌/病毒）

positional arguments:
  {list,show,classify,compare,quiz,cards,sheet,demo}
    list                列出全部或按类别筛选微生物
    show                查看单个微生物的详细信息
    classify            按特征描述判断微生物类别（规则匹配）
    compare             对比 2..8 种微生物
    quiz                生成四选一练习题
    cards               生成正反面知识卡片 HTML
    sheet               生成 A4 练习纸 HTML
    demo                生成三大类对比图与辩证页 HTML

options:
  -h, --help            show this help message and exit
```

列出全部或按类别筛选：

```
$ python3 -m microbe list --type 真菌
共 8 种微生物（真菌）：
- 酵母菌（真菌）：单细胞，有细胞壁，有成形的细胞核，没有叶绿体
- 青霉（真菌）：多细胞，由菌丝构成，有细胞核，没有叶绿体
- 曲霉（真菌）：多细胞，由菌丝构成，有细胞核，没有叶绿体
- 蘑菇（真菌）：多细胞，有菌丝和子实体，有细胞核，没有叶绿体
- 木耳（真菌）：多细胞，有菌丝和子实体，有细胞核，没有叶绿体
- 灵芝（真菌）：多细胞，有菌丝和子实体，有细胞核，没有叶绿体
- 毛霉（真菌）：多细胞，由菌丝构成，有细胞核，没有叶绿体
- 冬虫夏草菌（真菌）：多细胞，有菌丝，有细胞核，没有叶绿体
```

查看单个微生物：

```
$ python3 -m microbe show --name 大肠杆菌
名称：大肠杆菌
类别：细菌
结构要点：单细胞，有细胞壁，没有成形的细胞核（只有拟核），没有叶绿体
营养方式：异养，腐生，也能与人体共生
繁殖方式：分裂繁殖
益处：在肠道内帮助合成维生素、参与食物消化
害处：超标会引起食物中毒、腹泻
常见例子：生活在人和动物肠道中，是肠道正常菌群的主要成员
```

按特征描述判断类别：

```
$ python3 -m microbe classify --desc "有细胞壁但没有成形的细胞核，靠分裂繁殖"
判断结果：细菌
命中关键词：没有成形的细胞核
说明：规则匹配，仅供参考，不做自由语义判断

$ python3 -m microbe classify --desc "无细胞结构，有蛋白质外壳，寄生在活细胞内"
判断结果：病毒
命中关键词：无细胞结构、蛋白质外壳、寄生
说明：规则匹配，仅供参考，不做自由语义判断
```

说明：classify 只做内置关键词规则匹配（如含「细胞核」判断真菌或细菌、含「寄生/核酸」判断病毒、含「分裂繁殖/拟核」判断细菌），无任何关键词命中时返回「无法判断」且不报错。它不做自由语义判断，结果仅供参考，请以教材为准。

多物种对比：

```
$ python3 -m microbe compare --names 大肠杆菌,酵母菌,流感病毒
字段     大肠杆菌                酵母菌                 流感病毒       
类别     细菌                  真菌                  病毒         
有无细胞核  没有成形的细胞核            有成形的细胞核             无细胞结构      
繁殖方式   分裂繁殖                出芽繁殖，也能进行孢子生殖       在宿主细胞内复制增殖 
益处     在肠道内帮助合成维生素、参与食物消化  酿酒、发面做馒头和面包，生产维生素等  用于疫苗研发和科学研究
害处     超标会引起食物中毒、腹泻        食物储存不当会使食物腐败变质      引起流行性感冒，传播快
```

四选一练习：

```
$ python3 -m microbe quiz --count 2 --seed 3
第 1 题：「无细胞结构，由蛋白质外壳和内部的核酸（RNA）构成」这种结构特征的微生物属于哪一类？
  A. 细菌
  B. 真菌
  C. 病毒
  D. 原生动物
答案：病毒
第 2 题：肺炎链球菌（细菌）对人类有害的一个例子是？
  A. 引起肺结核，是严重传染病的病原体
  B. 引起呼吸道传染病，造成大流行
  C. 食物储存不当会使食物腐败变质
  D. 引起肺炎、中耳炎等疾病
答案：引起肺炎、中耳炎等疾病
```

生成 HTML 文件：

```bash
python3 -m microbe cards -o cards.html                      # 正反面知识卡片
python3 -m microbe sheet --count 8 --seed 1 -o sheet.html   # A4 练习纸
python3 -m microbe sheet --count 8 --seed 1 -o sheet.html --answers  # 含参考答案页
python3 -m microbe demo -o demo.html                        # 三大类对比图与辩证页
```

### 参数

| 子命令 | 参数 | 说明 | 取值范围 / 默认值 |
| --- | --- | --- | --- |
| list | `--type` | 按类别筛选 | 细菌/真菌/病毒，可选 |
| show | `--name` | 微生物名称 | 必填，未知名称报中文错误并列出可选 |
| classify | `--desc` | 结构/生活方式等特征描述 | 必填，不能为空 |
| compare | `--names` | 逗号分隔的多个名称 | 必填，2..8 个 |
| quiz | `--count` | 题目数量 | 1..30，默认 10 |
| quiz | `--seed` | 随机种子 | 0..2147483647，默认 1 |
| cards | `-o` | 输出 HTML 文件路径 | 必填 |
| sheet | `--count` | 题目数量 | 1..30，默认 8 |
| sheet | `--seed` | 随机种子 | 0..2147483647，默认 1 |
| sheet | `-o` | 输出 HTML 文件路径 | 必填 |
| sheet | `--answers` | 附加参考答案页 | 开关，默认关闭 |
| demo | `-o` | 输出 HTML 文件路径 | 必填 |

### 退出码

| 退出码 | 含义 |
| --- | --- |
| 0 | 执行成功（包括成功生成 HTML 文件） |
| 2 | 输入非法或写文件失败，错误信息以「错误：」开头输出到 stderr |

## 作为库使用

```python
from microbe import classify_by_keywords, find, make_quiz

item = find("酵母菌")
print("类别:", item.group)
print("繁殖方式:", item.reproduction)

group, hits = classify_by_keywords("有细胞壁但没有成形的细胞核，靠分裂繁殖")
print("判断:", group, hits)

quiz = make_quiz(1, 1)[0]
print("题目:", quiz.question)
print("选项:", quiz.choices)
print("答案:", quiz.answer)
```

运行输出：

```
类别: 真菌
繁殖方式: 出芽繁殖，也能进行孢子生殖
判断: 细菌 ['没有成形的细胞核']
题目: 「无细胞结构，由蛋白质外壳和内部的核酸（RNA）构成」这种结构特征的微生物属于哪一类？
选项: ['细菌', '真菌', '病毒', '原生动物']
答案: 病毒
```

主要 API：`GROUPS`（固定顺序 细菌/真菌/病毒）、`ITEMS`（`Microbe` 数据类列表）、`normalize_group`、`find`、`classify_by_keywords`、`make_quiz`、`make_questions`、`render_cards`、`render_sheet`、`render_demo`。详见包内文档字符串。

## 开发与测试

本项目仅使用 Python 标准库与 unittest，无第三方依赖。运行全部测试：

```bash
python3 -m unittest discover -s tests -v
```

测试共 115 个用例（在 Python 3.9 与 Python 3.15 两个解释器下用例数一致且全部通过），覆盖：内置数据完整性、`normalize_group`/`find` 边界与中文错误、`classify_by_keywords` 各类关键词规则与「无法判断」分支、四选一选项互不相同且含正确答案、同种子结果可复现、count 1..30 与 seed 0..2147483647 边界、HTML/SVG 可被 `html.parser` 解析与文本转义、全部子命令及 main 返回 2 时 stderr 含「错误：」等。测试产物一律写入临时目录，不会残留在仓库。

CI（`.github/workflows/ci.yml`）在 Ubuntu 上以 Python 3.9~3.13 矩阵运行测试并冒烟 `python -m microbe --help`。

## License

[MIT](LICENSE) © 2026 eastyou
