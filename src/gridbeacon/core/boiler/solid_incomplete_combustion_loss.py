"""4.15.2.4 固体未完全燃烧热损失。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BoilerEfficiencyReverse4(BaseIndicator):
    """按公式（44）～（46）计算固体未完全燃烧热损失。"""

    indicator_id = "boiler.solid_incomplete_combustion_loss"

    def calculate_solid_loss(self) -> Decimal:
        names = ("qnet_ar", "Aar", "alpha_lz", "Clz", "alpha_fh", "Cfh", "Bsz", "BL", "Qnet_sz")
        if not all(isinstance(getattr(self, name), Decimal) for name in names):
            return Decimal("NaN")
        if self.qnet_ar <= Decimal("0") or self.BL <= Decimal("0"):
            return Decimal("NaN")
        if any(getattr(self, name) < Decimal("0") for name in names):
            return Decimal("NaN")
        if self.Clz >= Decimal("100") or self.Cfh >= Decimal("100"):
            return Decimal("NaN")

        average_carbon = (
            self.alpha_lz * self.Clz / (Decimal("100") - self.Clz)
            + self.alpha_fh * self.Cfh / (Decimal("100") - self.Cfh)
        )
        stone_loss = self.Bsz * self.Qnet_sz / (self.BL * self.qnet_ar) * Decimal("100")
        ash_loss = Decimal("337.27") * self.Aar * average_carbon / self.qnet_ar
        return ash_loss + stone_loss

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("qnet_ar", "Aar", "alpha_lz", "Clz", "alpha_fh", "Cfh", "Bsz", "BL", "Qnet_sz"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        for name, value in (("qnet_ar", getattr(self, "qnet_ar")), ("BL", getattr(self, "BL"))):
            if isinstance(value, Decimal) and value == Decimal("0"):
                issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message=f"输入 {name} 不可为零"))
        for name in ("Clz", "Cfh"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value >= Decimal("100"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 须小于 100"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_solid_loss()
        self.output.unit = "%"
        self.output.description = "固体未完全燃烧热损失"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["BoilerEfficiencyReverse4"]
