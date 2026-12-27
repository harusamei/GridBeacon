"""8.1.11 燃气轮发电机组热效率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class GTEfficiency(BaseIndicator):
    indicator_id = "combined_cycle.gt_efficiency"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        if self.qrj < Decimal("0"):
            return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃气轮发电机组热耗率 qrj 不可为负值"),)
        if self.qrj == Decimal("0"):
            return (Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃气轮发电机组热耗率 qrj 不可为零"),)
        return ()

    def _calculate(self) -> CalculationResult:
        value = Decimal("3600") / self.qrj * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "燃气轮发电机组热效率"
        return self.output


__all__ = ["GTEfficiency"]
