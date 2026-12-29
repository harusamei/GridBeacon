"""4.15.2.6 灰渣物理热损失。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BoilerEfficiencyReverse6(BaseIndicator):
    """按公式（47）计算灰渣物理热损失。"""

    indicator_id = "boiler.ash_slag_physical_heat_loss"

    def calculate_ash_slag_loss(self) -> Decimal:
        names = ("Aar", "qnet_ar", "alpha_lz", "tlz", "tsf", "clz", "Clz", "alpha_fh", "tpy", "cfh", "Cfh")
        if not all(isinstance(getattr(self, name), Decimal) for name in names):
            return Decimal("NaN")
        if self.qnet_ar <= Decimal("0"):
            return Decimal("NaN")
        if any(getattr(self, name) < Decimal("0") for name in names if name not in ("tlz", "tsf", "tpy")):
            return Decimal("NaN")
        if self.Clz >= Decimal("100") or self.Cfh >= Decimal("100"):
            return Decimal("NaN")

        slag = self.alpha_lz * (self.tlz - self.tsf) * self.clz / (Decimal("100") - self.Clz)
        fly_ash = self.alpha_fh * (self.tpy - self.tsf) * self.cfh / (Decimal("100") - self.Cfh)
        return self.Aar / (Decimal("100") * self.qnet_ar) * (slag + fly_ash)

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Aar", "qnet_ar", "alpha_lz", "tlz", "tsf", "clz", "Clz", "alpha_fh", "tpy", "cfh", "Cfh"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.qnet_ar, Decimal) and self.qnet_ar == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="收到基低位发热量 qnet_ar 不可为零"))
        for name in ("Clz", "Cfh"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value >= Decimal("100"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 须小于 100"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_ash_slag_loss()
        self.output.unit = "%"
        self.output.description = "灰渣物理热损失"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["BoilerEfficiencyReverse6"]
