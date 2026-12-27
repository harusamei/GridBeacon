"""5.7 制粉系统耗电率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class PulverizingSystemPowerRate(BaseIndicator):
    indicator_id = "boiler_aux.zf_2"

    def calculate_power_rate(self) -> Decimal:
        if not isinstance(self.Wzf, Decimal) or not isinstance(self.Wf, Decimal):
            return Decimal("NaN")
        if self.Wzf < Decimal("0") or self.Wf <= Decimal("0"):
            return Decimal("NaN")
        return self.Wzf / self.Wf * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if isinstance(self.Wzf, Decimal) and self.Wzf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="制粉系统电量 Wzf 不可为负值"))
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
        self.output.description = "制粉系统耗电率"
        return self.output


__all__ = ["PulverizingSystemPowerRate"]
