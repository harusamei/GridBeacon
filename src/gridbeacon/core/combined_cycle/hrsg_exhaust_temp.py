"""8.2.7 余热锅炉排烟温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HRSGExhaustTemp(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_exhaust_temp"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        if self.tyc < Decimal("-273.15"):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="余热锅炉排烟温度 tyc 不得低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        self.output.value = self.tyc
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "余热锅炉排烟温度"
        return self.output


__all__ = ["HRSGExhaustTemp"]
