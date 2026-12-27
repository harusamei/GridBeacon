"""4.12 空气预热器漏风率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class APHLeakage(BaseIndicator):
    indicator_id = "boiler.aph_leakage"

    def calculate_excess_air(self, oxygen: Decimal) -> Decimal:
        """过量空气系数：α = 21 / (21 - O2)。
        假设 oxygen 已经是 Decimal 类型且不为 NaN。
        """

        if oxygen < Decimal("0") or oxygen >= Decimal("21"):
            return Decimal("NaN")
        return Decimal("21") / (Decimal("21") - oxygen)

    def calculate_aph_leakage(self, oxygen_entry: Decimal, oxygen_exit: Decimal) -> Decimal:
        """按公式（28）计算空气预热器漏风率：Al = (α'' - α') / α' × 90。"""

        alpha_entry = self.calculate_excess_air(oxygen_entry)
        alpha_exit = self.calculate_excess_air(oxygen_exit)
        if alpha_entry.is_nan() or alpha_exit.is_nan() or alpha_entry == Decimal("0"):
            return Decimal("NaN")
        if alpha_exit < alpha_entry:
            return Decimal("NaN")
        return (alpha_exit - alpha_entry) / alpha_entry * Decimal("90")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查入口、出口氧量的边界及关系。"""
        issues = []
        for name in ("O2_rk", "O2_ck"):
            oxygen = getattr(self, name)
            if isinstance(oxygen, Decimal) and (oxygen < Decimal("0") or oxygen >= Decimal("21")):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 须在 0～21％ 之间"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        
        if not issues:
            value = self.calculate_aph_leakage(getattr(self, "O2_rk"), getattr(self, "O2_ck"))
            if value.is_nan():
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="出口过量空气系数不得小于入口过量空气系数"))

        self.output.value = value if not issues else Decimal("NaN")
        self.output.unit = "%"
        self.output.description = "空气预热器漏风率"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = tuple(issues)
        return self.output


__all__ = ["APHLeakage"]
