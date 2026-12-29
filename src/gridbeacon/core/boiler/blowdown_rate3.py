"""4.16 锅炉排污率（补水率法）。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BlowdownRate3(BaseIndicator):
    """按公式（50）用机组补水变化率计算排污率。"""

    indicator_id = "boiler.blowdown_rate3"

    def calculate_blowdown_rate(self) -> Decimal:
        if not isinstance(self.Dbh, Decimal):
            return Decimal("NaN")
        if self.Dbh.is_nan() or self.Dbh < Decimal("0") or self.Dbh > Decimal("100"):
            return Decimal("NaN")
        return self.Dbh

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if isinstance(self.Dbh, Decimal) and self.Dbh < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="机组补水变化率 Dbh 不可为负值"))
        if isinstance(self.Dbh, Decimal) and self.Dbh > Decimal("100"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="机组补水变化率 Dbh 不应超过 100%"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_blowdown_rate()
        self.output.unit = "%"
        self.output.description = "锅炉排污率（补水率法）"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["BlowdownRate3"]
