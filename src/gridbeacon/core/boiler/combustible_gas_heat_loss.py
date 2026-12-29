"""4.15.2.3 可燃气体未完全燃烧热损失。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BoilerEfficiencyReverse3(BaseIndicator):
    """按公式（43）计算可燃气体未完全燃烧热损失。"""

    indicator_id = "boiler.combustible_gas_heat_loss"

    def calculate_combustible_gas_loss(self) -> Decimal:
        names = ("qnet_ar", "vgy", "CO", "CH4", "H2", "CmHn")
        if not all(isinstance(getattr(self, name), Decimal) for name in names):
            return Decimal("NaN")
        if self.qnet_ar <= Decimal("0"):
            return Decimal("NaN")
        if any(getattr(self, name) < Decimal("0") for name in ("vgy", "CO", "CH4", "H2", "CmHn") ):
            return Decimal("NaN")
        combustible_heat = (
            Decimal("126.36") * self.CO
            + Decimal("358.18") * self.CH4
            + Decimal("107.98") * self.H2
            + Decimal("590.79") * self.CmHn
        )
        return self.vgy * combustible_heat / self.qnet_ar * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("qnet_ar", "vgy", "CO", "CH4", "H2", "CmHn"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.qnet_ar, Decimal) and self.qnet_ar == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="收到基低位发热量 qnet_ar 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_combustible_gas_loss()
        self.output.unit = "%"
        self.output.description = "可燃气体未完全燃烧热损失"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["BoilerEfficiencyReverse3"]
