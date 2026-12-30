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
        if self.cpyr * self.tyr - self.cpa * self.ta == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="输入热量分母项 cpyr*tyr-cpa*ta 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.beta * (self.cpyr * self.tyr - self.cpyc * self.tyc) / (self.cpyr * self.tyr - self.cpa * self.ta) * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "余热锅炉热效率"
        return self.output


__all__ = ["HRSGEfficiency"]
