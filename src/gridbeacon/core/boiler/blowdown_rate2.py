"""4.16 锅炉排污率（化学盐平衡法）。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BlowdownRate2(BaseIndicator):
    """按公式（49）通过给水、饱和蒸汽和排污水盐分计算排污率。"""

    indicator_id = "boiler.blowdown_rate2"

    def calculate_blowdown_rate(self) -> Decimal:
        if not isinstance(self.Sgs, Decimal) or not isinstance(self.Sb, Decimal) or not isinstance(self.Spw, Decimal):
            return Decimal("NaN")
        if self.Sgs.is_nan() or self.Sb.is_nan() or self.Spw.is_nan():
            return Decimal("NaN")
        if self.Sgs < Decimal("0") or self.Sb < Decimal("0") or self.Spw < Decimal("0"):
            return Decimal("NaN")
        denominator = self.Spw - self.Sgs
        if denominator == Decimal("0"):
            return Decimal("NaN")
        return (self.Sgs - self.Sb) / denominator * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Sgs", "Sb", "Spw"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Spw, Decimal) and isinstance(self.Sgs, Decimal) and self.Spw == self.Sgs:
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="排污水盐分 Spw 与给水盐分 Sgs 不可相等"))
        if isinstance(self.Sgs, Decimal) and isinstance(self.Sb, Decimal) and self.Sgs < self.Sb:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="给水盐分 Sgs 不应小于饱和蒸汽盐分 Sb"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_blowdown_rate()
        self.output.unit = "%"
        self.output.description = "锅炉排污率（化学盐平衡法）"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["BlowdownRate2"]
