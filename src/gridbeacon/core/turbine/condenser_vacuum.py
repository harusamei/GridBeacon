"""6.9 凝汽器真空度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CondenserVacuum(BaseIndicator):
    indicator_id = "turbine.condenser_vacuum"

    def calculate_vacuum(self) -> Decimal:
        if not isinstance(self.pby, Decimal) or not isinstance(self.pdq, Decimal):
            return Decimal("NaN")
        if self.pby.is_nan() or self.pdq.is_nan() or self.pby < 0 or self.pdq <= 0 or self.pby > self.pdq:
            return Decimal("NaN")
        return (self.pdq - self.pby) / self.pdq * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查背压、大气压及真空度关系边界。"""
        issues = []
        for name in ("pby", "pdq"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and not value.is_nan() and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.pdq, Decimal) and not self.pdq.is_nan() and self.pdq == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="当地大气压 pdq 不可为零"))
        if isinstance(self.pby, Decimal) and isinstance(self.pdq, Decimal) and self.pby > self.pdq:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="汽轮机背压 pby 不得大于当地大气压 pdq"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = Decimal("NaN") if issues else self.calculate_vacuum()
        self.output.value = value
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "%"
        self.output.description = "凝汽器真空度"
        return self.output


__all__ = ["CondenserVacuum"]
