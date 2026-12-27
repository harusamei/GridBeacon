"""7.10 胶球清洗装置收球率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class RubberBallRecovery(BaseIndicator):
    indicator_id = "turbine_aux.rb_recovery"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Nsh < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="收回胶球数 Nsh 不可为负值"))
        if self.Ntr < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="投入胶球数 Ntr 不可为负值"))
        if self.Ntr == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="投入胶球数 Ntr 不可为零"))
        if self.Nsh > self.Ntr:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="收回胶球数 Nsh 不得大于投入胶球数 Ntr"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Nsh / self.Ntr * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "胶球清洗装置收球率"
        return self.output


__all__ = ["RubberBallRecovery"]
