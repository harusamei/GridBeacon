"""8.2.6 余热锅炉再热蒸汽温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HRSGReheatTemp(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_reheat_temp"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        if self.tzr < Decimal("-273.15"):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="再热蒸汽温度 tzr 不得低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        self.output.value = self.tzr
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "余热锅炉再热蒸汽温度"
        return self.output


__all__ = ["HRSGReheatTemp"]
