"""7.9 胶球清洗装置投入率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class RubberBallAvailability(BaseIndicator):
    indicator_id = "turbine_aux.rb_availability"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Nzc < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="正常投入次数 Nzc 不可为负值"))
        if self.Nyc < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="应投入次数 Nyc 不可为负值"))
        if self.Nyc == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="应投入次数 Nyc 不可为零"))
        if self.Nzc > self.Nyc:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="正常投入次数 Nzc 不得大于应投入次数 Nyc"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Nzc / self.Nyc * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "胶球清洗装置投入率"
        return self.output


__all__ = ["RubberBallAvailability"]
