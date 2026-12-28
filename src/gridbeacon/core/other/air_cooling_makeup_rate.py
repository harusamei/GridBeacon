"""10.5 空冷塔补水率"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class AirCoolingMakeupRate(BaseIndicator):
    indicator_id = "other.air_cooling_makeup_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Dkl < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="空冷塔补水量 Dkl 不可为负值"))
        if self.Dzh < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉实际总蒸发量 Dzh 不可为负值"))
        if self.Dzh == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="锅炉实际总蒸发量 Dzh 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Dkl / self.Dzh * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "空冷塔补水率"
        return self.output


__all__ = ["AirCoolingMakeupRate"]
