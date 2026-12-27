"""7.2.2 给水泵输出功率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class FeedPumpOutput(BaseIndicator):
    indicator_id = "turbine_aux.fp_output"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Dck", "H", "Djc", "Hc"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = (self.Dck * self.H + self.Djc * self.Hc) / Decimal("367.1")

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kW"
        self.output.description = "给水泵的输出功率"
        return self.output


__all__ = ["FeedPumpOutput"]
