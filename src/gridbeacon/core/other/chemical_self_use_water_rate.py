"""10.10.4 化学总自用水率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ChemicalSelfUseWaterRate(BaseIndicator):
    indicator_id = "other.chemical_self_use_water_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Dys < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="进入化学预处理的原水量 Dys 不可为负值"))
        if self.Dgj < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="供给机组及系统的水量 Dgj 不可为负值"))
        if self.Dys == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="原水量 Dys 不可为零"))
        if self.Dgj > self.Dys:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="供给机组及系统的水量 Dgj 不可大于原水量 Dys"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = (self.Dys - self.Dgj) / self.Dys * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "化学总自用水率"
        return self.output
    
    def notes(self):
        return ("供给机组及系统的水量包括除盐水和供给公用系统（如消防水系统、工业水系统、除尘水系统等）的清水量",
                "化学总自用水量包括化学预处理自用水量和化学除盐自用水量")

__all__ = ["ChemicalSelfUseWaterRate"]
