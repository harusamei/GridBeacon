# GridBeacon

火电厂指标计算工具包。

指标计算以《火力发电厂技术经济指标计算方法（DL/T 904-2004）》为依据。
## 项目目录结构

```text
GridBeacon/
├── LICENSE
├── README.md
├── pyproject.toml
├── docs/
│   └── formula_katex/                # 指标计算公式卡片（Markdown + KaTeX）
├── ref/
│   ├── document_parsing.md
│   ├── 指标计算方法_docx.txt
│   ├── 公式_katex_自动转换.md
│   ├── 指标计算方法_排版.docx
│   └── formula_images/
├── scripts/
├── src/
│   └── gridbeacon/
│       ├── __init__.py
│       ├── core/
│       │   ├── __init__.py
│       │   ├── base.py
│       │   ├── definitions.py
│       │   ├── models.py
│       │   ├── traceability.py
│       │   ├── utils.py
│       │   ├── fuel/                 # 第3章：燃料技术经济指标
│       │   ├── boiler/               # 第4章：锅炉技术经济指标
│       │   ├── boiler_aux/          # 第5章：锅炉辅助设备技术经济指标
│       │   ├── turbine/              # 第6章：汽轮机技术经济指标
│       │   ├── turbine_auxiliary/    # 第7章：汽轮机辅助设备技术经济指标
│       │   ├── combined_cycle/       # 第8章：燃气—蒸汽联合循环技术经济指标
│       │   ├── integrated/           # 第9章：综合技术经济指标
│       │   └── other/                # 第10章：其他技术经济指标
│       └── units/
│           └── __init__.py
└── tests/
    ├── core/
    ├── fuel/
    ├── boiler/
    ├── boiler_aux/
    ├── turbine/
    ├── turbine_auxiliary/
    ├── combined_cycle/
    ├── integrated/
    └── other/
```

## 目录说明

- `docs/`：保存面向人工查阅的项目文档与公式卡片。
- `docs/formula_katex/`：指标计算公式卡片，每个公式使用 Markdown 和 KaTeX 独立展示。
- `ref/`：保存标准原始文档、文本抽取结果和章节解析结果。
- `ref/document_parsing.md`：解析出的指标章节清单、范围结论和项目口径。
- `ref/指标计算方法_排版.docx`：DL/T 904-2004 标准排版版文档。
- `ref/指标计算方法_docx.txt`：从 DOCX 抽取的纯文本内容，用于检索和公式定位。
- `ref/公式_katex_自动转换.md`：将公式图片批量转换后的 KaTeX 文本版本（需人工校对）。
- `ref/formula_images/`：原始公式图片资源（用于对照和校对）。
- `scripts/`：文档解析、数据校验等辅助脚本。
- `src/gridbeacon/`：项目正式源码包。
- `src/gridbeacon/core/`：指标计算实现，根据标准章节分类组织。
- `src/gridbeacon/core/base.py`：定义指标计算基类与统一的输入校验、状态输出流程。
- `src/gridbeacon/core/definitions.py`：维护指标定义元数据（输入项、单位、就绪状态等）。
- `src/gridbeacon/core/models.py`：提供计算结果、问题分类与状态枚举等核心数据模型。
- `src/gridbeacon/core/traceability.py`：维护章节编号、公式编号与实现代码之间的追溯映射。
- `src/gridbeacon/core/utils.py`：封装各指标复用的通用计算与校验工具函数。
- `src/gridbeacon/core/聚合导出文件总览.md`：汇总不直接对应 indicator_id 的聚合文件与用途说明。
- `src/gridbeacon/units/`：单位转换及单位相关公共能力。
- `tests/`：核心计算逻辑和各章节指标的测试代码。
- `pyproject.toml`：项目构建、依赖和测试配置。

## 章节目录约定

指标计算按 DL/T 904-2004 的章节编号组织，每个章节对应 `core/` 下的一个目录：

- `fuel`：第 3章燃料指标
- `boiler`：第 4章锅炉指标
- `boiler_auxiliary`：第 5章锅炉辅助设备指标
- `turbine`：第 6章汽轮机指标
- `turbine_auxiliary`：第 7章汽轮机辅助设备指标
- `combined_cycle`：第 8章燃气—蒸汽联合循环指标
- `integrated`：第 9章综合指标
- `other`：第 10章其他指标

一个指标实现为独立的python 类，并继承自基类BaseIndicator，traceability.py中保留文档中的章节编号和公式编号。
异常计算应返回 `NaN`，并附带异常分类。

代码由 Copilot 辅助生成。

## 公式卡片目录说明

- `docs/formula_katex/`：指标计算公式卡片目录，每个公式使用独立 Markdown 文件保存，并使用 KaTeX 表达数学公式。
- 文件按章节和公式编号命名，如 `3_4_公式5.md` 表示第 3.4 节公式（5），`3_20_公式24.md` 表示第 3.20 节公式（24）。
- 每张公式卡片通常包含公式标题、KaTeX 公式、公式编号及变量说明，可用于公式查阅、人工校对和代码实现追溯。
- 公式卡片与 `src/gridbeacon/core/traceability.py` 中的章节、公式编号信息相互对应。

示例：

- [燃料检斤量公式卡片](docs/formula_katex/3_4_公式5.md)
- [输煤（油）单耗公式卡片](docs/formula_katex/3_20_公式24.md)

修改公式卡片时，请同时核对原始文档、变量单位、源码实现和对应测试，避免公式卡片与指标计算实现不一致。
