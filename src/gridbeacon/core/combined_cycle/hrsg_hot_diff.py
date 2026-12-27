"""8.2.8 余热锅炉热端温差。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HRSGHotDiff(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_hot_diff"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("tyr", "tzz"):
            if getattr(self, name) < Decimal("-273.15"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 不得低于绝对零度"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.tyr - self.tzz
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "余热锅炉热端温差"
        return self.output


__all__ = ["HRSGHotDiff"]
