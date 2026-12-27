"""7.7 凝汽器端差。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CondenserTerminalDiff(BaseIndicator):
    indicator_id = "turbine_aux.condenser_diff"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("tbbh", "txhc"):
            value = getattr(self, name)
            if value < Decimal("-273.15"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 不得低于绝对零度"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.tbbh - self.txhc
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "凝汽器端差"
        return self.output


__all__ = ["CondenserTerminalDiff"]
