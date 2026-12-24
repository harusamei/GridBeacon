# 4.15.1 锅炉热效率（输入–输出热量法，正平衡）

## 指标信息

- 指标编号：`4.15.1`
- 包内指标 ID：`boiler.efficiency`
- 实现类：`gridbeacon.core.boiler.efficiency.BoilerEfficiency`
- 标准方法：输入–输出热量法（正平衡热效率）
- 结果单位：`%`

## 指标定义

锅炉热效率是锅炉输出热量占输入热量的百分比。燃料以每千克燃料量为基准，输入热量采用入炉燃料收到基低位发热量。

锅炉热效率按下式计算：

$$
\eta_g = \frac{Q_1}{Q_r} \times 100
$$

其中：

- $\eta_g$：锅炉热效率，`%`
- $Q_1$：每千克燃料的锅炉输出热量，`kJ/kg`
- $Q_r$：每千克燃料的锅炉输入热量，`kJ/kg`

## 热平衡边界

锅炉热效率采用主蒸汽系统和再热汽系统的热量平衡边界：

- 主蒸汽系统：以锅炉省煤器入口至末级过热器出口为界限。
- 再热汽系统：以锅炉再热器入口至再热器出口为界限。

离开热平衡界限的主要工质包括：

- 主蒸汽：$D \times h_{gq}$
- 再热器出口蒸汽：$D_{zr} \times h_{zr}$
- 锅炉明漏：$D_{ml} \times h_{ml}$
- 锅炉其他输出：$D_{qt} \times h_{qt}$

进入热平衡界限的主要工质包括：

- 主给水：$D_{gs} \times h_{gs}$
- 冷再热蒸汽：$D_{lzr} \times h_{lzr}$
- 过热器减温水：$D_{gj} \times h_{gj}$
- 再热器减温水：$D_{zj} \times h_{zj}$

锅炉净输出热量为离开热平衡界限的工质热量减去进入热平衡界限的工质热量。

## 输入热量计算

在每千克燃料基准下，本指标的输入热量采用入炉燃料收到基低位发热量：

$$
Q_r = Q_{net,ar}
$$

其中：

- `qnet_ar`：入炉燃料收到基低位发热量，单位 `kJ/kg`
- `b`：锅炉燃料消耗量，单位 `kg/h`

燃料消耗量用于将锅炉净输出热量换算为每千克燃料的输出热量，不参与输入热量公式本身。

## 输出热量计算

离开热平衡界限的热量之和为：

$$
Q_{out}=d h_{gq}+D_{zr}h_{zr}+D_{ml}h_{ml}+D_{qt}h_{qt}
$$

进入热平衡界限的热量之和为：

$$
Q_{in}=D_{gs}h_{gs}+D_{lzr}h_{lzr}+D_{gj}h_{gj}+D_{zj}h_{zj}
$$

锅炉净输出热量为：

$$
Q_{net}=Q_{out}-Q_{in}
$$

每千克燃料的锅炉输出热量为：

$$
Q_1=\frac{Q_{net}}{B}
$$

最终锅炉热效率为：

$$
\eta_g=\frac{Q_1}{Q_{net,ar}}\times100\%
$$

## 原始输入变量

以下变量均为外部直接提供的原始流量、焓值或燃料参数，不由项目公式推导得到。

| 变量名 | 含义 | 单位 |
|---|---|---|
| `d` | 锅炉主蒸汽流量 | kg/h |
| `hgq` | 锅炉主蒸汽焓值 | kJ/kg |
| `dzr` | 锅炉再热器出口蒸汽流量 | kg/h |
| `hzr` | 锅炉再热器出口蒸汽焓值 | kJ/kg |
| `dml` | 锅炉明漏量（如排污等） | kg/h |
| `hml` | 锅炉明漏焓值 | kJ/kg |
| `dgs` | 主给水流量 | kg/h |
| `hgs` | 锅炉给水焓值 | kJ/kg |
| `dlzr` | 冷再热蒸汽流量 | kg/h |
| `hlzr` | 冷再热蒸汽焓值 | kJ/kg |
| `dgj` | 过热器减温水流量 | kg/h |
| `hgj` | 过热器减温水焓值 | kJ/kg |
| `dzj` | 再热器减温水流量 | kg/h |
| `hzj` | 再热器减温水焓值 | kJ/kg |
| `dqt` | 锅炉其他输出流量 | kg/h |
| `hqt` | 锅炉其他输出焓值 | kJ/kg |
| `b` | 锅炉燃料消耗量 | kg/h |
| `qnet_ar` | 入炉煤收到基低位发热量 | kJ/kg |

18 个变量均为必填输入。计算中不对不可确定的流量作自动汽水平衡补算。

## 分步计算逻辑

### 1. 主蒸汽离开热量

方法：`calculate_main_steam_heat()`

$$
Q_{main}=d \times hgq
$$

单位：`kJ/h`。

### 2. 再热器出口蒸汽离开热量

方法：`calculate_reheat_out_heat()`

$$
Q_{reheat,out}=dzr \times hzr
$$

### 3. 锅炉明漏离开热量

方法：`calculate_visible_leak_heat()`

$$
Q_{leak}=dml \times hml
$$

### 4. 锅炉其他输出离开热量

方法：`calculate_other_output_heat()`

$$
Q_{other,out}=dqt \times hqt
$$

### 5. 主给水进入热量

方法：`calculate_feedwater_heat()`

$$
Q_{feed}=dgs \times hgs
$$

### 6. 冷再热蒸汽进入热量

方法：`calculate_cold_reheat_heat()`

$$
Q_{cold,reheat}=dlzr \times hlzr
$$

### 7. 过热器减温水进入热量

方法：`calculate_superheater_attemperator_heat()`

$$
Q_{super,at}=dgj \times hgj
$$

### 8. 再热器减温水进入热量

方法：`calculate_reheater_attemperator_heat()`

$$
Q_{reheat,at}=dzj \times hzj
$$

### 9. 锅炉净输出热量

方法：`calculate_output_heat()`

离开热平衡界限的热量：

$$
Q_{out}=Q_{main}+Q_{reheat,out}+Q_{leak}+Q_{other,out}
$$

进入热平衡界限的热量：

$$
Q_{in}=Q_{feed}+Q_{cold,reheat}+Q_{super,at}+Q_{reheat,at}
$$

净输出热量：

$$
Q_{net}=Q_{out}-Q_{in}
$$

### 10. 每千克燃料的锅炉输出热量

方法：`calculate_output_heat_per_kg()`

$$
Q_1=\frac{Q_{net}}{B}
$$

燃料消耗量为零时，中间结果为 `Decimal("NaN")`。

### 11. 最终锅炉热效率

方法：`calculate_efficiency_percent()`

$$
\eta_g=\frac{Q_1}{qnet\_ar}\times100\%
$$

收到基低位发热量为零时，中间结果为 `Decimal("NaN")`。

## 无效输入处理

公开方法 `calculate()` 不抛出分母零异常，而是把计算结果设为 `NaN`，并返回：

- `ResultStatus.INVALID_INPUT`
- 单位：`%`
- 对应的 `Issue` 列表

处理规则：

| 情况 | ErrorCategory | 说明 |
|---|---|---|
| `b == 0` | `ZERO_DENOMINATOR` | 锅炉燃料消耗量不可为零 |
| `b < 0` | `NEGATIVE_VALUE` | 锅炉燃料消耗量不可为负值 |
| `qnet_ar == 0` | `ZERO_DENOMINATOR` | 收到基低位发热量不可为零 |
| `qnet_ar < 0` | `NEGATIVE_VALUE` | 收到基低位发热量不可为负值 |

缺少必填输入或输入类型错误时，由 `BaseIndicator.validate_inputs()` 统一转换为 `INVALID_INPUT`。

## 调用示例

```python
from decimal import Decimal

from gridbeacon.core.boiler import BoilerEfficiency

indicator = BoilerEfficiency()
result = indicator.calculate({
    "d": Decimal("1000000"),
    "hgq": Decimal("3400"),
    "dzr": Decimal("800000"),
    "hzr": Decimal("3200"),
    "dml": Decimal("50000"),
    "hml": Decimal("500"),
    "dgs": Decimal("900000"),
    "hgs": Decimal("800"),
    "dlzr": Decimal("800000"),
    "hlzr": Decimal("2900"),
    "dgj": Decimal("100000"),
    "hgj": Decimal("500"),
    "dzj": Decimal("50000"),
    "hzj": Decimal("500"),
    "dqt": Decimal("20000"),
    "hqt": Decimal("800"),
    "b": Decimal("300000"),
    "qnet_ar": Decimal("20000"),
})

print(result.value)
print(result.unit)
print(result.status)
```

## 测试覆盖

对应测试文件：`tests/boiler/test_efficiency.py`

当前测试覆盖：

- 主蒸汽等中间热量计算
- 锅炉净输出热量计算
- 每千克燃料锅炉输出热量计算
- 最终热效率计算
- 正常公开计算入口
- 燃料消耗量为零
- 燃料消耗量为负值
