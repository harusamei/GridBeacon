# GridBeacon

火电厂指标计算平台。

指标计算以《火力发电厂技术经济指标计算方法（DL/T 904-2004）》为依据。首期范围为第 3章“燃料技术经济指标”，后续按章节逐步实现。

## 项目目录结构

```text
GridBeacon/
├── LICENSE
├── README.md
├── pyproject.toml
├── ref/
│   ├── 火力发电厂技术经济指标计算方法.doc
│   └── document_parsing.md
├── scripts/
├── src/
│   └── gridbeacon/
│       ├── __init__.py
│       ├── core/
│       │   ├── __init__.py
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

- `ref/`：保存标准原始文档及指标章节解析结果。
- `ref/火力发电厂技术经济指标计算方法.doc`：DL/T 904-2004 标准原文。
- `ref/document_parsing.md`：解析出的指标章节清单、首期范围和项目口径。
- `scripts/`：文档解析、数据校验等辅助脚本。
- `src/gridbeacon/`：项目正式源码包。
- `src/gridbeacon/core/`：指标计算实现，根据标准章节分类组织。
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
