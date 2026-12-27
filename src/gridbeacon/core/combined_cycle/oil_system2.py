"""8.1.12 燃油处理系统耗电率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class OilSystemRate(BaseIndicator):
    indicator_id = "combined_cycle.oil_system2"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Wyc < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃油处理系统耗电量 Wyc 不可为负值"))
        if self.Wf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="机组发电量 Wf 不可为负值"))
        if self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="机组发电量 Wf 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Wyc / self.Wf * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "燃油处理系统耗电率"
        return self.output


__all__ = ["OilSystemRate"]
