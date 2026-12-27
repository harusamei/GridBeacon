"""7.2.1 给水泵扬程。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class FeedPumpHead(BaseIndicator):
    indicator_id = "turbine_aux.fp_head"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.rho1 <= Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="给水泵入口密度 rho1 不可为零"))
        if self.rho2 <= Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="给水泵出口密度 rho2 不可为零"))
        if self.g <= Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="重力加速度 g 不可为零"))
        if self.rho1 < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="给水泵入口密度 rho1 不可为负值"))
        if self.rho2 < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="给水泵出口密度 rho2 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        pressure_head = (self.p2 / self.rho2 - self.p1 / self.rho1) / self.g
        velocity_head = (self.v2 * self.v2 - self.v1 * self.v1) / (Decimal("2") * self.g)
        value = pressure_head + velocity_head + self.Z2 - self.Z1

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "mH₂O"
        self.output.description = "给水泵扬程"
        return self.output


__all__ = ["FeedPumpHead"]
