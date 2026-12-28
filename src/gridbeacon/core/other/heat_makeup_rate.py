"""10.7 供热（汽）补水率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HeatMakeupRate(BaseIndicator):
    indicator_id = "other.heat_makeup_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Dgr < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="供热凝结水损失量 Dgr 不可为负值"))
        if self.Dzh < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉实际总蒸发量 Dzh 不可为负值"))
        if self.Dzh == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="锅炉实际总蒸发量 Dzh 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Dgr / self.Dzh * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "供热（汽）补水率"
        return self.output


__all__ = ["HeatMakeupRate"]
