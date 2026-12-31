# Core Contributing Guide

本文件用于约束 `src/gridbeacon/core` 下指标开发与提交，目标是保证代码、定义、追溯、文档、测试全链路一致。

## 1) 命名约束

- 指标文件名使用 `snake_case`，并直接表达方法语义。
- 指标类名使用 `PascalCase`，与文件语义一致。
- `indicator_id` 必须与目录和文件名一致。

规则：

- `indicator_id = "<所属目录>.<指标文件名>"`
- 示例：
  - 文件：`integrated/positive_standard_coal.py`
  - 类名：`PositiveStandardCoalQuantity`
  - `indicator_id`：`integrated.positive_standard_coal`

## 2) 单指标单实现原则

- 一个指标文件只放一个主指标类。
- `__all__` 仅导出该文件主类。
- 不保留无必要的旧类名别名；若因兼容保留，必须在注释中写明过渡期限。

## 3) Definitions 与 Traceability 同步约束

新增、删除、重命名指标时，必须同步更新以下文件：

- `definitions.py`
- `traceability.py`

要求：

- `definitions.py` 的 key 与 `indicator_id` 完全一致。
- `IndicatorDefinition.indicator_id` 与 key 完全一致。
- `traceability.py` 的 key 与 `indicator_id` 完全一致。
- 输入参数名必须与公式变量名一致（避免同义不同名）。

## 4) 导出链路同步约束

修改指标后必须检查导出链路：

- 所属目录 `__init__.py` 的 import 与 `__all__`
- 章节兼容导出文件（如 `integrated/coal.py`）

要求：

- 新类名可被目录级 import 正常导入。
- 兼容导出模块不出现旧文件名/旧类名残留。

## 5) 文档与公式约束

- 公式文档中的变量说明必须覆盖公式内全部变量。
- 若实现与公式一致，移除文档中的“需核对”标记与 NOTE。
- 若实现尚未覆盖公式，不得移除“需核对”标记。

## 6) 测试约束

指标变更必须同步更新对应测试：

- 修改 import（类名/文件名变化）
- 修改输入字段（变量名变化）
- 修改期望值（公式变化）

最少验证：

- 受影响章节测试通过（`python -m unittest ...`）
- 新增或重命名指标至少有 1 个直接单测覆盖

## 7) 提交前检查清单

提交前逐项确认：

- 文件名、类名、`indicator_id` 三者一致
- `definitions.py` 已同步
- `traceability.py` 已同步
- 导出链路已同步（目录 `__init__` + 兼容导出）
- 公式文档变量说明完整
- 对应 unittest 全部通过
- 全仓无旧 id / 旧类名残留引用

建议检索关键词：

- 旧 `indicator_id`
- 旧文件名
- 旧类名

## 8) 变更原则

- 优先小步改动，避免一次混入无关重构。
- 非必要不改指标 id；若必须改，必须一次性完成全链路迁移。
- 任何“仅改文件名/类名”的操作都视为功能性变更，必须跑测试。