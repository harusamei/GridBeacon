"""4.15.2.5 锅炉散热热损失。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BoilerEfficiencyReverse5(BaseIndicator):
    """按锅炉散热热损失实测或选取值计算。"""

    indicator_id = "boiler.radiation_heat_loss"

    def calculate_radiation_loss(self) -> Decimal:
        if not isinstance(self.q5, Decimal):
            return Decimal("NaN")
        if self.q5.is_nan() or self.q5 < Decimal("0"):
            return Decimal("NaN")
        return self.q5

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if isinstance(self.q5, Decimal) and self.q5 < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="散热热损失 q5 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_radiation_loss()
        self.output.unit = "%"
        self.output.description = "锅炉散热热损失"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["BoilerEfficiencyReverse5"]
