"""8.2.10 余热锅炉接近点温差。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HRSGApproachDiff(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_approach_diff"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("tsc", "tsat"):
            if getattr(self, name) < Decimal("-273.15"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 不得低于绝对零度"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.tsat - self.tsc
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "余热锅炉接近点温差"
        return self.output


__all__ = ["HRSGApproachDiff"]
