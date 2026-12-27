"""7.4.2 机力塔耗电率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class MechTowerRate(BaseIndicator):
    indicator_id = "turbine_aux.mech_tower_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Wjl < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="机力塔耗电量 Wjl 不可为负值"))
        if self.Wf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="全厂机组发电量 Wf 不可为负值"))
        if self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="全厂机组发电量 Wf 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Wjl / self.Wf * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "机力塔耗电率"
        return self.output


__all__ = ["MechTowerRate"]
