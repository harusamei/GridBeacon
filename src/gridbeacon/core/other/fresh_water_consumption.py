"""10.10.1 单位发电用新鲜水量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class FreshWaterConsumption(BaseIndicator):
    indicator_id = "other.fresh_water_consumption"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Gxs < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="发电用新鲜水量 Gxs 不可为负值"))
        if self.Wf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="发电量 Wf 不可为负值"))
        if self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="发电量 Wf 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Gxs / self.Wf
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kg/(kW·h)"
        self.output.description = "单位发电用新鲜水量（发电综合耗水率）"
        return self.output


__all__ = ["FreshWaterConsumption"]
