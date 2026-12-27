"""5.7 制粉系统单耗。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class PulverizingSystem(BaseIndicator):
    indicator_id = "boiler_aux.zf_1"

    def calculate_unit_consumption(self) -> Decimal:
        if not isinstance(self.Wzf, Decimal) or not isinstance(self.Bm, Decimal):
            return Decimal("NaN")
        if self.Wzf < Decimal("0") or self.Bm <= Decimal("0"):
            return Decimal("NaN")
        return self.Wzf / self.Bm

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if isinstance(self.Wzf, Decimal) and self.Wzf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="制粉系统电量 Wzf 不可为负值"))
        if isinstance(self.Bm, Decimal) and self.Bm == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="磨制煤量 Bm 不可为零"))
        elif isinstance(self.Bm, Decimal) and self.Bm < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="磨制煤量 Bm 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        self.output.value = Decimal("NaN") if issues else self.calculate_unit_consumption()
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "kW·h/t"
        self.output.description = "制粉系统单耗"
        return self.output


__all__ = ["PulverizingSystem"]
