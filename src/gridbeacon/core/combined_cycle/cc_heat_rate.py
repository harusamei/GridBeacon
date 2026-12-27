"""8.4.5 联合循环热耗率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CCHeatRate(BaseIndicator):
    indicator_id = "combined_cycle.cc_heat_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Qlh < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="联合循环发电热耗量 Qlh 不可为负值"))
        if self.Plh < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="联合循环输出功率 Plh 不可为负值"))
        if self.Plh == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="联合循环输出功率 Plh 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Qlh / self.Plh
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kJ/(kW·h)"
        self.output.description = "联合循环热耗率"
        return self.output


__all__ = ["CCHeatRate"]
