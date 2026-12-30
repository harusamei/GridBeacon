"""8.2.12 余热锅炉热效率近似（公式116）。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HRSGEfficiencyApprox(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_efficiency_approx"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.tyr == self.ta:
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="烟气入口温度与环境空气温度不可相同"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = (self.tyr - self.tyc) / (self.tyr - self.ta) * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "余热锅炉热效率近似"
        return self.output


__all__ = ["HRSGEfficiencyApprox"]
