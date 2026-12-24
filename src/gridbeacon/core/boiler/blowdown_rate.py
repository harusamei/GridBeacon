"""4.16 锅炉排污率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BlowdownRate(BaseIndicator):
    indicator_id = "boiler.blowdown_rate"

    def calculate_blowdown_rate(self) -> Decimal:
        dpw = getattr(self, "Dpw", None)
        d = getattr(self, "D", None)
        if not isinstance(dpw, Decimal) or not isinstance(d, Decimal):
            return Decimal("NaN")
        if dpw.is_nan() or d.is_nan() or dpw < Decimal("0") or d <= Decimal("0"):
            return Decimal("NaN")
        return dpw / d * Decimal("100")

    def _calculate(self) -> CalculationResult:
        issues = []
        dpw = getattr(self, "Dpw", None)
        d = getattr(self, "D", None)
        if isinstance(dpw, Decimal) and dpw < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉排污量 Dpw 不可为负值"))
        if isinstance(d, Decimal) and d == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="锅炉实际蒸发量 D 不可为零"))
        elif isinstance(d, Decimal) and d < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉实际蒸发量 D 不可为负值"))

        value = self.calculate_blowdown_rate()
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "锅炉排污率"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["BlowdownRate"]
