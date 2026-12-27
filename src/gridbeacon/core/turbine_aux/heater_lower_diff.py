"""7.5.2 加热器下端差。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HeaterLowerDiff(BaseIndicator):
    indicator_id = "turbine_aux.heater_lower_diff"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("tss", "tjs"):
            if getattr(self, name) < Decimal("-273.15"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 不得低于绝对零度"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.tss - self.tjs
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "加热器下端差"
        return self.output


__all__ = ["HeaterLowerDiff"]
