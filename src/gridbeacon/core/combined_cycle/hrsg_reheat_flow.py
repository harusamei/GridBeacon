"""8.2.4 余热锅炉再热蒸汽流量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HRSGReheatFlow(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_reheat_flow"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        if self.Dzr < Decimal("0"):
            return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="再热蒸汽流量 Dzr 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        self.output.value = self.Dzr
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kg/h"
        self.output.description = "余热锅炉再热蒸汽流量"
        return self.output


__all__ = ["HRSGReheatFlow"]
