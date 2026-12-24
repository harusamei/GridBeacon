# 4.15.2 锅炉热效率（热损失法，反平衡）

## 指标信息

- 指标编号：`4.15.2`
- 包内指标 ID：`boiler.efficiency2`
- 实现类：`gridbeacon.core.boiler.efficiency2.BoilerEfficiencyReverse`
- 计算方法：热损失法（反平衡热效率）
- 结果单位：`%`

## 指标定义

反平衡热效率是锅炉输入热量扣除各项热损失后得到的效率：

$$
\eta_g=100-q_2-q_3-q_4-q_5-q_6
$$

其中：

- $q_2$：排烟热损失，`%`
- $q_3$：可燃气体未完全燃烧热损失，`%`
- $q_4$：固体未完全燃烧热损失，`%`
- $q_5$：锅炉散热热损失，`%`
- $q_6$：灰渣物理热损失，`%`

各项损失均按燃料收到基低位发热量计算并换算为百分数。

## 煤种及系数矩阵

理论空气量和理论干烟气量使用燃料系数矩阵：

| 燃料种类 | 无灰干燥基挥发分，％ | $K_1$ | $K_2$ | $H_{ar}$ 适用范围，％ |
|---|---|---:|---:|---|
| 无烟煤 | 5～10 | 0.98 | 0.2659 | 1～3 |
| 贫煤 | 10～20 | 0.98 | 0.2608 | 2.5～3.5 |
| 烟煤 | 20～30 | 0.98 | 0.2620 | 2.5～3.5 |
| 烟煤 | 30～40 | 0.98 | 0.2570 | 3～5 |
| 长焰煤 | >37 | 0.98 | 0.2595 | 3～4 |
| 褐煤 | >37 | 0.98 | 0.2620 | 3～4 |

矩阵由模块常量 `FUEL_COEFFICIENT_MATRIX` 保存，烟煤通过 `volatile_fraction_daf` 选择对应行。

燃油、燃气锅炉不参与本文固体未完全燃烧热损失的煤粉锅炉公式，`q4` 按 `0`处理；完整排烟及系数口径仍需补充标准参数。

## 原始输入变量

### 排烟热损失

| 变量名 | 含义 | 单位 | 必填 | 默认值 |
|---|---|---|---|---|
| `qnet_ar` | 燃料收到基低位发热量 | kJ/kg | 是 | 无 |
| `tpy` | 排烟温度 | ℃ | 是 | 无 |
| `tsf` | 送风温度 | ℃ | 是 | 无 |
| `cp_py` | 干烟气平均定压比热容 | kJ/(kg·K) | 否 | 1.38 |
| `cp_H2O` | 水蒸气平均定压比热容 | kJ/(kg·K) | 否 | 1.51 |
| `fuel_type` | 燃料种类 | 分类 | 否 | 无烟煤 |
| `volatile_fraction_daf` | 燃料无灰干燥基挥发分 | % | 是 | 无 |
| `alpha_y` | 末级受热面出口过量空气系数 | 1 | 是 | 无 |
| `Har` | 燃料收到基氢含量 | % | 是 | 无 |
| `Mar` | 燃料收到基水分含量 | % | 是 | 无 |
| `dk` | 环境空气绝对湿度 | kg/kg | 否 | 0.01 |

### 可燃气体未完全燃烧热损失

| 变量名 | 含义 | 单位 | 必填 |
|---|---|---|---|
| `CO` | 干烟气中一氧化碳容积含量 | % | 是 |
| `CH4` | 干烟气中甲烷容积含量 | % | 是 |
| `H2` | 干烟气中氢容积含量 | % | 是 |
| `CmHn` | 干烟气中 $C_mH_n$ 容积含量 | % | 是 |

### 固体未完全燃烧热损失

| 变量名 | 含义 | 单位 | 必填 | 默认值 |
|---|---|---|---|---|
| `BL` | 锅炉燃料累计消耗量 | t | 是 | 无 |
| `Bsz` | 石子煤排放量 | t | 是 | 无 |
| `Qnet_sz` | 石子煤低位发热量 | kJ/kg | 是 | 无 |
| `Aar` | 燃料收到基灰分含量 | % | 是 | 无 |
| `Clz` | 炉渣中碳的质量百分比 | % | 是 | 无 |
| `Cfh` | 飞灰中碳的质量百分比 | % | 是 | 无 |
| `lz_ratio` | 炉渣占燃煤总灰量的质量含量 | % | 否 | 10 |
| `fh_ratio` | 飞灰占燃煤总灰量的质量含量 | % | 否 | 90 |

固态排渣煤粉锅炉默认 `lz_ratio = 10`、`fh_ratio = 90`。液态排渣锅炉应根据实际灰平衡试验或锅炉性能试验选取相应比例；燃油、燃气锅炉固体损失忽略。

### 散热和灰渣物理热损失

| 变量名 | 含义 | 单位 | 必填 | 默认值 |
|---|---|---|---|---|
| `q5` | 锅炉散热热损失率 | % | 是 | 无 |
| `tlz` | 炉渣排出温度 | ℃ | 否 | 800 |
| `clz` | 炉渣比热容 | kJ/(kg·K) | 否 | 0.96 |
| `cfh` | 飞灰比热容 | kJ/(kg·K) | 否 | 0.82 |

散热损失按 GB/T 10184 实测或按标准规定选取，不能无依据地套用固定值。

## 分步计算公式

### 1. 理论干空气量

方法：`calculate_theoretical_dry_air_volume()`

式（40）：

$$
(V_{gk}^{0})^c=\frac{K_2Q_{net,ar}}{1000}
$$

其中 $Q_{net,ar}$ 为收到基低位发热量，单位为 `kJ/kg`。

### 2. 理论干烟气量

方法：`calculate_theoretical_dry_flue_volume()`

式（41）：

$$
(V_{gy}^{0})^c=K_1(V_{gk}^{0})^c
$$

### 3. 末级受热面出口实际干烟气量

方法：`calculate_actual_dry_flue_volume()`

$$
V_y=(V_{gy}^{0})^c+(\alpha_y-1)(V_{gk}^{0})^c
$$

### 4. 烟气中水蒸气体积

方法：`calculate_water_vapor_volume()`

式（42）：

$$
V_{H_2O}=1.24\left[
\frac{9H_{ar}}{100}+\frac{M_{ar}}{100}
+1.293\alpha_y(V_{gk}^{0})^cd_k
\right]
$$

其中：

- $H_{ar}$：收到基氢含量，`%`
- $M_{ar}$：收到基水分含量，`%`
- $d_k$：环境空气绝对湿度，`kg/kg`

### 5. 排烟热损失

方法：`calculate_flue_loss_percent()`

干烟气显热：

$$
Q_{py}=V_yc_{p,py}(t_{py}-t_{sf})
$$

水蒸气显热：

$$
Q_{H_2O}=V_{H_2O}c_{p,H_2O}(t_{py}-t_{sf})
$$

排烟热损失：

$$
q_2=\frac{Q_{py}+Q_{H_2O}}{Q_{net,ar}}\times100
$$

### 6. 可燃气体未完全燃烧热损失

方法：`calculate_combustible_gas_loss_percent()`

式（43）：

$$
q_3=
\frac{(V_{gy}^{0})^c}{Q_{net,ar}}
\left[
126.36CO+358.18CH_4+107.98H_2+590.79C_mH_n
\right]
\times100
$$

CO、CH4、H2、CmHn 均为干烟气容积含量，单位为 `%`。

### 7. 灰渣平均含碳量

方法：`calculate_average_ash_carbon_percent()`

式（46）：

$$
\overline C=
\frac{\alpha_{lz}C_{lz}}{100-C_{lz}}
+
\frac{\alpha_{fh}C_{fh}}{100-C_{fh}}
$$

其中：

- $C_{lz}$：炉渣含碳量，`%`
- $C_{fh}$：飞灰含碳量，`%`
- $\alpha_{lz}$：炉渣占燃煤总灰量比例，`%`
- $\alpha_{fh}$：飞灰占燃煤总灰量比例，`%`

### 8. 石子煤热量损失

方法：`calculate_stone_coal_loss_percent()`

式（45）：

$$
q_4^{sz}=\frac{B_{sz}Q_{net,sz}}{B_LQ_{net,ar}}\times100
$$

### 9. 固体未完全燃烧热损失

方法：`calculate_solid_loss_percent()`

式（44）：

$$
q_4=\frac{337.27A_{ar}\overline C}{Q_{net,ar}}+q_4^{sz}
$$

燃油、燃气锅炉时固定返回：

$$
q_4=0
$$

### 10. 灰渣物理热损失

方法：`calculate_ash_slag_loss_percent()`

式（47）：

$$
q_6=
\frac{A_{ar}}{100Q_{net,ar}}
\left[
\frac{\alpha_{lz}(t_{lz}-t_{sf})c_{lz}}{100-C_{lz}}
+
\frac{\alpha_{fh}(t_{py}-t_{sf})c_{fh}}{100-C_{fh}}
\right]
$$

分母为零或相关参数缺失时，中间结果为 `NaN`。

### 11. 锅炉散热热损失

方法：`calculate_radiation_loss_percent()`

散热热损失直接读取外部已选取值 `q5`：

$$
q_5=q_5
$$

如果未提供、类型不合法、为 `NaN` 或为负值，返回 `NaN`。

### 12. 最终热效率

方法：`calculate_efficiency_percent()`

$$
\eta_g=100-q_2-q_3-q_4-q_5-q_6
$$

任一损失为 `NaN` 时，最终效率也为 `NaN`。

## 异常输入处理

公开方法 `calculate()` 不会伪造计算结果。主要异常包括：

| 情况 | ErrorCategory |
|---|---|
| 必填输入缺失 | `MISSING_DATA` |
| `qnet_ar == 0` | `ZERO_DENOMINATOR` |
| `BL == 0` | `ZERO_DENOMINATOR` |
| 各输入或百分数为负值 | `NEGATIVE_VALUE` |
| $C_{lz}$ 或 $C_{fh}$ >= 100 | `OUT_OF_RANGE` |
| `lz_ratio + fh_ratio != 100` | `OUT_OF_RANGE` |
| `q5 > 100` | `OUT_OF_RANGE` |
| 燃油、燃气缺少排烟公式参数口径 | `PENDING_CONFIRMATION` |

计算完成时返回：

- `ResultStatus.OK`
- `value`：锅炉热效率，单位 `%`
- `issues`：空元组

未完整输入时返回：

- `ResultStatus.INVALID_INPUT`
- `value`：`NaN`
- `issues`：对应异常分类列表

## 调用示例

```python
from decimal import Decimal

from gridbeacon.core.boiler import BoilerEfficiencyReverse

indicator = BoilerEfficiencyReverse()
result = indicator.calculate({
    "qnet_ar": Decimal("20000"),
    "tpy": Decimal("150"),
    "tsf": Decimal("30"),
    "fuel_type": "无烟煤",
    "volatile_fraction_daf": Decimal("8"),
    "alpha_y": Decimal("1.2"),
    "Har": Decimal("2"),
    "Mar": Decimal("10"),
    "CO": Decimal("0.1"),
    "CH4": Decimal("0.1"),
    "H2": Decimal("0.1"),
    "CmHn": Decimal("0.1"),
    "BL": Decimal("100"),
    "Bsz": Decimal("1"),
    "Qnet_sz": Decimal("10000"),
    "Aar": Decimal("20"),
    "Clz": Decimal("5"),
    "Cfh": Decimal("5"),
    "lz_ratio": Decimal("10"),
    "fh_ratio": Decimal("90"),
    "q5": Decimal("0.3"),
})

print(result.status)
print(result.display_value)
```

## 测试覆盖

对应测试文件：`tests/boiler/test_efficiency2.py`

测试覆盖：

- 燃料系数矩阵及燃料选择
- 式（40）～式（47）的中间公式
- 排烟、可燃气体、固体、散热和灰渣损失
- 最终反平衡热效率
- 缺失输入、负值、零分母和灰渣比例校验
- 缺失输入时中间方法返回 `NaN`
- 燃油、燃气口径及固体损失忽略
