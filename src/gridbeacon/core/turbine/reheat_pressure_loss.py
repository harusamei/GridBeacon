"""6.6 再热蒸汽压损率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ReheatPressureLoss(BaseIndicator):
    indicator_id = "turbine.reheat_pressure_loss"

    def calculate_pressure_loss(self) -> Decimal:
        if not isinstance(self.plzr, Decimal) or not isinstance(self.pzr, Decimal):
            return Decimal("NaN")
        if self.plzr.is_nan() or self.pzr.is_nan() or self.plzr <= 0 or self.pzr < 0 or self.pzr > self.plzr:
            return Decimal("NaN")
        return (self.plzr - self.pzr) / self.plzr * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查压损率的压力分母及压力关系边界。"""
        issues = []
        for name in ("plzr", "pzr"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and not value.is_nan() and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.plzr, Decimal) and not self.plzr.is_nan() and self.plzr == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="高压缸排汽压力 plzr 不可为零"))
        if isinstance(self.plzr, Decimal) and isinstance(self.pzr, Decimal) and self.pzr > self.plzr:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="再热蒸汽压力 pzr 不得大于高压缸排汽压力 plzr"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = Decimal("NaN") if issues else self.calculate_pressure_loss()
        self.output.value = value
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "%"
        self.output.description = "再热蒸汽压损率"
        return self.output


__all__ = ["ReheatPressureLoss"]
