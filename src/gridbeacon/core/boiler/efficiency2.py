"""4.15.2 锅炉热效率——热损失法（反平衡）。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


FUEL_COEFFICIENT_MATRIX = (
    {
        "fuel_type": "无烟煤",
        "volatile_fraction_daf_range": (Decimal("5"), Decimal("10")),
        "K1": Decimal("0.98"),
        "K2": Decimal("0.2659"),
        "Har_range": (Decimal("1"), Decimal("3")),
    },
    {
        "fuel_type": "贫煤",
        "volatile_fraction_daf_range": (Decimal("10"), Decimal("20")),
        "K1": Decimal("0.98"),
        "K2": Decimal("0.2608"),
        "Har_range": (Decimal("2.5"), Decimal("3.5")),
    },
    {
        "fuel_type": "烟煤",
        "volatile_fraction_daf_range": (Decimal("20"), Decimal("30")),
        "K1": Decimal("0.98"),
        "K2": Decimal("0.2620"),
        "Har_range": (Decimal("2.5"), Decimal("3.5")),
    },
    {
        "fuel_type": "烟煤",
        "volatile_fraction_daf_range": (Decimal("30"), Decimal("40")),
        "K1": Decimal("0.98"),
        "K2": Decimal("0.2570"),
        "Har_range": (Decimal("3"), Decimal("5")),
    },
    {
        "fuel_type": "长焰煤",
        "volatile_fraction_daf_range": (Decimal("37"), None),
        "K1": Decimal("0.98"),
        "K2": Decimal("0.2595"),
        "Har_range": (Decimal("3"), Decimal("4")),
    },
    {
        "fuel_type": "褐煤",
        "volatile_fraction_daf_range": (Decimal("37"), None),
        "K1": Decimal("0.98"),
        "K2": Decimal("0.2620"),
        "Har_range": (Decimal("3"), Decimal("4")),
    },
)


class BoilerEfficiencyReverse(BaseIndicator):
    """按反平衡法计算锅炉热效率。

    当前原始文档中部分公式以公式图片保存；本类先实现已能从原始输入
    独立推导的中间过程，并在公式来源或系数仍不完整时返回待确认状态。
    """

    indicator_id = "boiler.efficiency2"
    fuel_matrix = FUEL_COEFFICIENT_MATRIX
    FUEL_TYPES = tuple(dict.fromkeys(
        (*[row["fuel_type"] for row in fuel_matrix], "燃油", "燃气")
    ))

    def _get_decimal(self, name: str) -> Decimal | None:
        """安全读取 Decimal 输入；缺失、类型错误或 NaN 时返回 None。"""

        value = getattr(self, name, None)
        if not isinstance(value, Decimal) or value.is_nan():
            return None
        return value

    def get_fuel_coefficient_row(self) -> dict[str, object] | None:
        """根据燃料种类和无灰干燥基挥发分选择系数行。"""

        fuel_type = getattr(self, "fuel_type", None)
        if not isinstance(fuel_type, str):
            return None

        candidates = [
            row for row in self.fuel_matrix
            if row["fuel_type"] == fuel_type
        ]
        if not candidates:
            return None
        if len(candidates) == 1:
            return candidates[0]

        volatile_fraction = self._get_decimal("volatile_fraction_daf")
        if volatile_fraction is None:
            return None

        for row in candidates:
            lower, upper = row["volatile_fraction_daf_range"]
            if upper is None:
                if volatile_fraction >= lower:
                    return row
            elif lower <= volatile_fraction < upper:
                return row
            elif upper == Decimal("40") and volatile_fraction == Decimal("40"):
                return row

        return None

    def calculate_theoretical_dry_air_volume(self) -> Decimal:
        """按式（40）计算每千克燃料燃烧所需的理论干空气量。

        (V_gk^0)^c = K2 × Q_net,ar / 1000
        """

        qnet_ar = self._get_decimal("qnet_ar")
        if qnet_ar is None or qnet_ar == Decimal("0"):
            return Decimal("NaN")

        row = self.get_fuel_coefficient_row()
        if row is None:
            return Decimal("NaN")
        k2 = row["K2"]
        if not isinstance(k2, Decimal):
            return Decimal("NaN")
        return k2 * qnet_ar / Decimal("1000")

    def calculate_theoretical_dry_flue_volume(self) -> Decimal:
        """按式（41）计算每千克燃料燃烧产生的理论干烟气量。

        (V_gy^0)^c = K1 × (V_gk^0)^c
        """

        theoretical_air = self.calculate_theoretical_dry_air_volume()
        if theoretical_air.is_nan():
            return Decimal("NaN")

        row = self.get_fuel_coefficient_row()
        if row is None:
            return Decimal("NaN")
        k1 = row["K1"]
        if not isinstance(k1, Decimal):
            return Decimal("NaN")
        return k1 * theoretical_air

    def calculate_actual_dry_flue_volume(self) -> Decimal:
        """计算末级受热面出口的实际干烟气体积（式（39）的中间变量）。"""

        theoretical_flue = self.calculate_theoretical_dry_flue_volume()
        theoretical_air = self.calculate_theoretical_dry_air_volume()
        alpha_y = self._get_decimal("alpha_y")
        if theoretical_flue.is_nan() or theoretical_air.is_nan() or alpha_y is None:
            return Decimal("NaN")
        return theoretical_flue + (alpha_y - Decimal("1")) * theoretical_air

    def calculate_water_vapor_volume(self) -> Decimal:
        """按式（42）计算烟气中水蒸气体积。

        V_H2O = 1.24 × [9Har/100 + Mar/100
                        + 1.293αy(V_gk^0)^c × dk]
        """

        theoretical_air = self.calculate_theoretical_dry_air_volume()
        har = self._get_decimal("Har")
        mar = self._get_decimal("Mar")
        alpha_y = self._get_decimal("alpha_y")
        dk = self._get_decimal("dk")
        if (
            theoretical_air.is_nan()
            or har is None
            or mar is None
            or alpha_y is None
            or dk is None
        ):
            return Decimal("NaN")

        fuel_hydrogen = har / Decimal("100")
        fuel_moisture = mar / Decimal("100")
        air_humidity = Decimal("1.293") * alpha_y * theoretical_air * dk

        return Decimal("1.24") * (
            Decimal("9") * fuel_hydrogen
            + fuel_moisture
            + air_humidity
        )

    def calculate_dry_flue_heat(self) -> Decimal:
        """计算干烟气带走的热量（式（35）的中间变量）。"""

        volume = self.calculate_actual_dry_flue_volume()
        tpy = self._get_decimal("tpy")
        tsf = self._get_decimal("tsf")
        cp_py = self._get_decimal("cp_py")
        if volume.is_nan() or tpy is None or tsf is None or cp_py is None:
            return Decimal("NaN")
        temperature_difference = tpy - tsf
        return volume * cp_py * temperature_difference

    def calculate_water_vapor_sensible_heat(self) -> Decimal:
        """计算烟气所含水蒸气的显热（式（36）的中间变量）。"""

        volume = self.calculate_water_vapor_volume()
        tpy = self._get_decimal("tpy")
        tsf = self._get_decimal("tsf")
        cp_h2o = self._get_decimal("cp_H2O")
        if volume.is_nan() or tpy is None or tsf is None or cp_h2o is None:
            return Decimal("NaN")
        temperature_difference = tpy - tsf
        return volume * cp_h2o * temperature_difference

    def calculate_flue_loss_percent(self) -> Decimal:
        """计算排烟热损失 q2（式（35）～（38））。"""

        qnet_ar = self._get_decimal("qnet_ar")
        if qnet_ar is None or qnet_ar == Decimal("0"):
            return Decimal("NaN")
        dry_heat = self.calculate_dry_flue_heat()
        vapor_heat = self.calculate_water_vapor_sensible_heat()
        if dry_heat.is_nan() or vapor_heat.is_nan():
            return Decimal("NaN")
        qnet_ar = self._get_decimal("qnet_ar")
        return (dry_heat + vapor_heat) / qnet_ar * Decimal("100")

    def calculate_combustible_gas_loss_percent(self) -> Decimal:
        """按式（43）计算可燃气体未完全燃烧热损失 q3。

        q3 = Vgy^0 / Qnet_ar
             × (126.36CO + 358.18CH4 + 107.98H2 + 590.79CmHn)
             × 100
        """

        qnet_ar = self._get_decimal("qnet_ar")
        if qnet_ar is None or qnet_ar == Decimal("0"):
            return Decimal("NaN")

        theoretical_flue = self.calculate_theoretical_dry_flue_volume()
        if theoretical_flue.is_nan():
            return Decimal("NaN")

        co = self._get_decimal("CO")
        ch4 = self._get_decimal("CH4")
        h2 = self._get_decimal("H2")
        cmhn = self._get_decimal("CmHn")
        if co is None or ch4 is None or h2 is None or cmhn is None:
            return Decimal("NaN")

        combustible_heat = (
            Decimal("126.36") * co
            + Decimal("358.18") * ch4
            + Decimal("107.98") * h2
            + Decimal("590.79") * cmhn
        )

        return (
            Decimal("1")
            / qnet_ar
            * theoretical_flue
            * combustible_heat
            * Decimal("100")
        )

    def calculate_average_ash_carbon_percent(self) -> Decimal:
        """按式（46）计算灰渣中平均含碳量占燃煤灰量的百分比。"""

        clz = self._get_decimal("Clz")
        cfh = self._get_decimal("Cfh")
        lz_ratio = self._get_decimal("lz_ratio")
        fh_ratio = self._get_decimal("fh_ratio")
        if clz is None or cfh is None or lz_ratio is None or fh_ratio is None:
            return Decimal("NaN")

        slag_denominator = Decimal("100") - clz
        ash_denominator = Decimal("100") - cfh
        if slag_denominator == Decimal("0") or ash_denominator == Decimal("0"):
            return Decimal("NaN")

        return (
            lz_ratio * clz / slag_denominator
            + fh_ratio * cfh / ash_denominator
        )

    def calculate_stone_coal_loss_percent(self) -> Decimal:
        """按式（45）计算中速磨煤机排出石子煤的热量损失率。"""

        bl = self._get_decimal("BL")
        bsz = self._get_decimal("Bsz")
        qnet_sz = self._get_decimal("Qnet_sz")
        qnet_ar = self._get_decimal("qnet_ar")
        if (
            bl is None
            or bsz is None
            or qnet_sz is None
            or qnet_ar is None
            or bl == Decimal("0")
            or qnet_ar == Decimal("0")
            or bl < Decimal("0")
            or bsz < Decimal("0")
            or qnet_sz < Decimal("0")
        ):
            return Decimal("NaN")
        return (
            bsz
            * qnet_sz
            / (bl * qnet_ar)
            * Decimal("100")
        )

    def calculate_solid_loss_percent(self) -> Decimal:
        """按式（44）计算固体未完全燃烧热损失 q4。"""

        fuel_type = getattr(self, "fuel_type", None)
        if fuel_type in ("燃油", "燃气"):
            return Decimal("0")

        qnet_ar = self._get_decimal("qnet_ar")
        aar = self._get_decimal("Aar")
        if qnet_ar is None or aar is None or qnet_ar == Decimal("0"):
            return Decimal("NaN")

        average_carbon = self.calculate_average_ash_carbon_percent()
        stone_coal_loss = self.calculate_stone_coal_loss_percent()
        if average_carbon.is_nan() or stone_coal_loss.is_nan():
            return Decimal("NaN")

        ash_loss = (
            Decimal("337.27")
            * aar
            * average_carbon
            / qnet_ar
        )
        return ash_loss + stone_coal_loss

    def calculate_ash_slag_loss_percent(self) -> Decimal:
        """按式（47）计算灰渣物理热损失 q6。"""

        qnet_ar = self._get_decimal("qnet_ar")
        aar = self._get_decimal("Aar")
        clz = self._get_decimal("Clz")
        cfh = self._get_decimal("Cfh")
        lz_ratio = self._get_decimal("lz_ratio")
        fh_ratio = self._get_decimal("fh_ratio")
        tlz = self._get_decimal("tlz")
        tsf = self._get_decimal("tsf")
        tpy = self._get_decimal("tpy")
        clz_cp = self._get_decimal("clz")
        cfh_cp = self._get_decimal("cfh")

        if (
            qnet_ar is None
            or aar is None
            or clz is None
            or cfh is None
            or lz_ratio is None
            or fh_ratio is None
            or tlz is None
            or tsf is None
            or tpy is None
            or clz_cp is None
            or cfh_cp is None
            or qnet_ar == Decimal("0")
        ):
            return Decimal("NaN")

        slag_denominator = Decimal("100") - clz
        ash_denominator = Decimal("100") - cfh
        if slag_denominator == Decimal("0") or ash_denominator == Decimal("0"):
            return Decimal("NaN")

        slag_heat = (
            lz_ratio
            * (tlz - tsf)
            * clz_cp
            / slag_denominator
        )
        ash_heat = (
            fh_ratio
            * (tpy - tsf)
            * cfh_cp
            / ash_denominator
        )

        return (
            aar
            / (Decimal("100") * qnet_ar)
            * (slag_heat + ash_heat)
        )

    def calculate_radiation_loss_percent(self) -> Decimal:
        """读取锅炉散热热损失 q5。

        GB/T 10184 对散热损失采用实测或按标准规定选取，不能根据锅炉类型
        无依据地套用固定值；因此本实现只接受外部已选取的百分率。
        """

        q5 = self._get_decimal("q5")
        if q5 is None:
            return Decimal("NaN")

        if q5 < Decimal("0"):
            return Decimal("NaN")
        return q5

    def calculate_efficiency_percent(
        self,
        q2: Decimal,
        q3: Decimal,
        q4: Decimal,
        q5: Decimal,
        q6: Decimal,
    ) -> Decimal:
        """计算热损失法锅炉热效率：ηg = 100 - q2 - q3 - q4 - q5 - q6。"""

        losses = (q2, q3, q4, q5, q6)
        if any(loss.is_nan() for loss in losses):
            return Decimal("NaN")
        return Decimal("100") - sum(losses, Decimal("0"))

    def calculate_boiler_efficiency(self) -> Decimal:
        """串联各中间计算过程并生成反平衡锅炉热效率。"""

        q2 = self.calculate_flue_loss_percent()
        q3 = self.calculate_combustible_gas_loss_percent()
        q4 = self.calculate_solid_loss_percent()
        q5 = self.calculate_radiation_loss_percent()
        q6 = self.calculate_ash_slag_loss_percent()
        return self.calculate_efficiency_percent(q2, q3, q4, q5, q6)

    def _calculate(self) -> CalculationResult:
        """校验输入并执行反平衡锅炉热效率计算。"""

        issues: list[Issue] = []

        fuel_type = getattr(self, "fuel_type", None)
        if fuel_type in ("燃油", "燃气"):
            self.output.value = Decimal("NaN")
            self.output.unit = "%"
            self.output.description = "锅炉热效率（热损失法，反平衡）"
            self.output.status = ResultStatus.PENDING_CONFIRMATION
            self.output.issues = (
                Issue(category=ErrorCategory.NOT_APPLICABLE, message="燃油/燃气的排烟及系数公式口径待标准参数补充"),
            )
            return self.output

        qnet_ar = self._get_decimal("qnet_ar")
        if qnet_ar is None:
            issues.append(Issue(category=ErrorCategory.MISSING_DATA, message="收到基低位发热量缺失或无效"))
        elif qnet_ar < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="收到基低位发热量不可为负值"))
        elif qnet_ar == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="收到基低位发热量不可为零"))

        q5 = self._get_decimal("q5")
        if q5 is None:
            issues.append(Issue(category=ErrorCategory.MISSING_DATA, message="散热热损失率 q5 缺失或无效"))
        elif q5 < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="散热热损失率 q5 不可为负值"))
        elif q5 > Decimal("100"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="散热热损失率 q5 须在 0～100 之间"))

        for name in (
            "alpha_y", "Har", "Mar", "dk", "CO", "CH4", "H2", "CmHn",
            "Aar", "Clz", "Cfh", "lz_ratio", "fh_ratio",
        ):
            value = self._get_decimal(name)
            if value is None:
                issues.append(Issue(category=ErrorCategory.MISSING_DATA, message=f"输入 {name} 缺失或无效"))
            elif value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))

        for name in ("Clz", "Cfh"):
            value = self._get_decimal(name)
            if value is not None and value >= Decimal("100"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 须小于 100"))

        lz_ratio = self._get_decimal("lz_ratio")
        fh_ratio = self._get_decimal("fh_ratio")
        if lz_ratio is not None and fh_ratio is not None:
            if lz_ratio + fh_ratio != Decimal("100"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="炉渣和飞灰灰量比例之和必须为 100%"))

        for name in ("BL", "Bsz", "Qnet_sz"):
            value = self._get_decimal(name)
            if value is None:
                issues.append(Issue(category=ErrorCategory.MISSING_DATA, message=f"输入 {name} 缺失或无效"))
            elif value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))

        bl = self._get_decimal("BL")
        if bl is not None and bl == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="锅炉燃料累计消耗量 BL 不可为零"))

        if issues:
            self.output.value = Decimal("NaN")
            self.output.unit = "%"
            self.output.description = "锅炉热效率（热损失法，反平衡）"
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
            return self.output

        efficiency = self.calculate_boiler_efficiency()
        self.output.value = efficiency
        self.output.unit = "%"
        self.output.description = "锅炉热效率（热损失法，反平衡）"
        self.output.status = ResultStatus.OK if not efficiency.is_nan() else ResultStatus.INVALID_INPUT
        self.output.issues = () if not efficiency.is_nan() else (
            Issue(category=ErrorCategory.NOT_APPLICABLE, message="计算过程仍存在无效或缺失参数"),
        )
        return self.output


__all__ = ["BoilerEfficiencyReverse", "FUEL_COEFFICIENT_MATRIX"]
