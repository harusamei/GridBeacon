"""10.3 发电补水率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class GenerationMakeupRate(BaseIndicator):
    indicator_id = "other.generation_makeup_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Dfd < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="发电补水量 Dfd 不可为负值"))
        if self.Dzh < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉实际总蒸发量 Dzh 不可为负值"))
        if self.Dzh == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="锅炉实际总蒸发量 Dzh 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Dfd / self.Dzh * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "发电补水率"
        return self.output


__all__ = ["GenerationMakeupRate"]
