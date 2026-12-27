"""8.2.12 余热锅炉热效率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HRSGEfficiency(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_efficiency"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("cpyr", "cpyc", "cpa", "beta"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if self.cpyr == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="烟气入口比热容 cpyr 不可为零"))
        if self.tyr == self.ta:
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="烟气入口温度与环境温度不可相同"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.beta * (Decimal("1") - (self.cpyc / self.cpyr) * (self.tyc - self.ta) / (self.tyr - self.ta)) * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "余热锅炉热效率"
        return self.output


__all__ = ["HRSGEfficiency"]
