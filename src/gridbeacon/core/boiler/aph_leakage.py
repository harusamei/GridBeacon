"""4.12 空气预热器漏风率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class APHLeakage(BaseIndicator):
    indicator_id = "boiler.aph_leakage"

    def calculate_excess_air(self, oxygen: Decimal) -> Decimal:
        """过量空气系数：α = 21 / (21 - O2)。"""

        if not isinstance(oxygen, Decimal) or oxygen.is_nan():
            return Decimal("NaN")
        if oxygen < Decimal("0") or oxygen >= Decimal("21"):
            return Decimal("NaN")
        return Decimal("21") / (Decimal("21") - oxygen)

    def calculate_aph_leakage(self) -> Decimal:
        """按公式（28）计算空气预热器漏风率：Al = (α'' - α') / α' × 90。"""

        oxygen_entry = getattr(self, "O2_rk", None)
        oxygen_exit = getattr(self, "O2_ck", None)
        if not isinstance(oxygen_entry, Decimal) or not isinstance(oxygen_exit, Decimal):
            return Decimal("NaN")

        alpha_entry = self.calculate_excess_air(oxygen_entry)
        alpha_exit = self.calculate_excess_air(oxygen_exit)
        if alpha_entry.is_nan() or alpha_exit.is_nan() or alpha_entry == Decimal("0"):
            return Decimal("NaN")
        if alpha_exit < alpha_entry:
            return Decimal("NaN")
        return (alpha_exit - alpha_entry) / alpha_entry * Decimal("90")

    def _calculate(self) -> CalculationResult:
        issues = []
        for name in ("O2_rk", "O2_ck"):
            oxygen = getattr(self, name)
            if oxygen is None:
                issues.append(Issue(category=ErrorCategory.MISSING_DATA, message=f"输入 {name} 缺失或无效"))
            elif oxygen.is_nan():
                issues.append(Issue(category=ErrorCategory.MISSING_DATA, message=f"输入 {name} 缺失或无效"))
            elif oxygen < Decimal("0") or oxygen >= Decimal("21"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 须在 0～21％ 之间"))

        value = self.calculate_aph_leakage()
        if not issues and value.is_nan():
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="出口过量空气系数不得小于入口过量空气系数"))

        self.output.value = value if not issues else Decimal("NaN")
        self.output.unit = "%"
        self.output.description = "空气预热器漏风率"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = tuple(issues)
        return self.output


__all__ = ["APHLeakage"]
