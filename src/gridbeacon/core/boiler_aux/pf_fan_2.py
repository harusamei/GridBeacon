"""5.3 一次风机（排粉机）耗电率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class PrimaryFanPowerRate(BaseIndicator):
    indicator_id = "boiler_aux.pf_fan_2"

    def calculate_power_rate(self) -> Decimal:
        if not isinstance(self.Wpf, Decimal) or not isinstance(self.Wf, Decimal):
            return Decimal("NaN")
        if self.Wpf < Decimal("0") or self.Wf <= Decimal("0"):
            return Decimal("NaN")
        return self.Wpf / self.Wf * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if isinstance(self.Wpf, Decimal) and self.Wpf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="一次风机电量 Wpf 不可为负值"))
        if isinstance(self.Wf, Decimal) and self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="机组发电量 Wf 不可为零"))
        elif isinstance(self.Wf, Decimal) and self.Wf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="机组发电量 Wf 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        self.output.value = Decimal("NaN") if issues else self.calculate_power_rate()
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "%"
        self.output.description = "一次风机（排粉机）耗电率"
        return self.output


__all__ = ["PrimaryFanPowerRate"]
