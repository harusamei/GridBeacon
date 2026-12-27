"""4.15.1 锅炉热效率——输入–输出热量法（正平衡）。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BoilerEfficiency(BaseIndicator):
    """按正平衡法计算锅炉热效率。"""

    indicator_id = "boiler.efficiency"

    def __init__(self) -> None:
        super().__init__()

    def calculate_main_steam_heat(self) -> Decimal:
        """计算主蒸汽离开热平衡界限的热量：D × hgq。"""
        return self.d * self.hgq

    def calculate_reheat_out_heat(self) -> Decimal:
        """计算再热器出口蒸汽离开界限的热量：Dzr × hzr。"""
        return self.dzr * self.hzr

    def calculate_visible_leak_heat(self) -> Decimal:
        """计算锅炉明漏离开界限的热量：Dml × hml。"""
        return self.dml * self.hml

    def calculate_feedwater_heat(self) -> Decimal:
        """计算主给水进入热平衡界限的热量：Dgs × hgs。"""
        return self.dgs * self.hgs

    def calculate_cold_reheat_heat(self) -> Decimal:
        """计算冷再热蒸汽进入界限的热量：Dlzr × hlzr。"""
        return self.dlzr * self.hlzr

    def calculate_superheater_attemperator_heat(self) -> Decimal:
        """计算过热器减温水进入界限的热量：Dgj × hgj。"""
        return self.dgj * self.hgj

    def calculate_reheater_attemperator_heat(self) -> Decimal:
        """计算再热器减温水进入界限的热量：Dzj × hzj。"""
        return self.dzj * self.hzj

    def calculate_other_output_heat(self) -> Decimal:
        """计算锅炉其他输出离开界限的热量：Dqt × hqt。"""
        return self.dqt * self.hqt

    def calculate_output_heat(self) -> Decimal:
        """计算锅炉净输出热量：离开界限热量减进入界限热量。"""
        leaving_heat = (
            self.calculate_main_steam_heat()
            + self.calculate_reheat_out_heat()
            + self.calculate_visible_leak_heat()
            + self.calculate_other_output_heat()
        )
        entering_heat = (
            self.calculate_feedwater_heat()
            + self.calculate_cold_reheat_heat()
            + self.calculate_superheater_attemperator_heat()
            + self.calculate_reheater_attemperator_heat()
        )
        return leaving_heat - entering_heat

    def calculate_output_heat_per_kg(self) -> Decimal:
        """计算每千克燃料的锅炉输出热量 Q1 = 离开界限净热量 / B。"""
        if self.b == Decimal("0"):
            return Decimal("NaN")
        return self.calculate_output_heat() / self.b

    def calculate_efficiency_percent(self) -> Decimal:
        """计算锅炉热效率 ηg = Q1 / Qr × 100。"""
        if self.qnet_ar == Decimal("0"):
            return Decimal("NaN")
        q1 = self.calculate_output_heat_per_kg()
        if q1.is_nan():
            return q1
        return q1 / self.qnet_ar * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查燃料消耗量和低位发热量的分母边界。"""
        issues = []
        if isinstance(self.b, Decimal) and self.b == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="锅炉燃料消耗量 B 不可为零"))
        elif isinstance(self.b, Decimal) and self.b < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉燃料消耗量 B 不可为负值"))

        if isinstance(self.qnet_ar, Decimal) and self.qnet_ar == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="收到基低位发热量 Qnet_ar 不可为零"))
        elif isinstance(self.qnet_ar, Decimal) and self.qnet_ar < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="收到基低位发热量 Qnet_ar 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        """执行正平衡锅炉热效率计算。"""
        issues = self._validate_inputs()

        if issues:
            self.output.value = Decimal("NaN")
            self.output.unit = "%"
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
            return self.output

        efficiency = self.calculate_efficiency_percent()
        self.output.value = efficiency
        self.output.unit = "%"
        self.output.description = "锅炉热效率（输入–输出热量法，正平衡）"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["BoilerEfficiency"]
