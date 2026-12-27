"""8.2.5 余热锅炉再热蒸汽压力。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HRSGReheatPressure(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_reheat_pressure"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        if self.pzr < Decimal("0"):
            return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="再热蒸汽压力 pzr 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        self.output.value = self.pzr
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "MPa"
        self.output.description = "余热锅炉再热蒸汽压力"
        return self.output


__all__ = ["HRSGReheatPressure"]
