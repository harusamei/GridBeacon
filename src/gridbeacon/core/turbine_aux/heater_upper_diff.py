"""7.5.1 加热器上端差。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HeaterUpperDiff(BaseIndicator):
    indicator_id = "turbine_aux.heater_upper_diff"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("tbh", "tcs"):
            if getattr(self, name) < Decimal("-273.15"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 不得低于绝对零度"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.tbh - self.tcs
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "加热器上端差"
        return self.output


__all__ = ["HeaterUpperDiff"]
