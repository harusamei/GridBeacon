"""8.1.6 燃气轮机排气压力。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class GTOutPressure(BaseIndicator):
    indicator_id = "combined_cycle.gt_out_pressure"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        if self.prj < Decimal("0"):
            return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃气轮机排气压力 prj 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        self.output.value = self.prj
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kPa"
        self.output.description = "燃气轮机排气压力"
        return self.output


__all__ = ["GTOutPressure"]
