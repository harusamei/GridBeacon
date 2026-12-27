"""5.11 吹灰器投入率。"""

from decimal import Decimal
from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class Sootblower(BaseIndicator):
    indicator_id = "boiler_aux.sootblower"

    def calculate_availability_rate(self) -> Decimal:
        if not isinstance(self.Nzc, Decimal) or not isinstance(self.Nyc, Decimal): return Decimal("NaN")
        if self.Nzc.is_nan() or self.Nyc.is_nan() or self.Nzc < 0 or self.Nyc <= 0: return Decimal("NaN")
        if self.Nzc > self.Nyc: return Decimal("NaN")
        return self.Nzc / self.Nyc * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查吹灰器台次及投入台次关系。"""
        issues = []
        for name in ("Nzc", "Nyc"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Nyc, Decimal) and not self.Nyc.is_nan() and self.Nyc == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="吹灰器应投入台次 Nyc 不可为零"))
        if isinstance(self.Nzc, Decimal) and isinstance(self.Nyc, Decimal) and self.Nzc > self.Nyc:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="正常投入台次 Nzc 不得大于应投入台次 Nyc"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        self.output.value = Decimal("NaN") if issues else self.calculate_availability_rate()
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues); self.output.unit = "%"; self.output.description = "吹灰器投入率"
        return self.output


__all__ = ["Sootblower"]
