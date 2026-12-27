"""5.6 给煤机单耗。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CoalFeeder(BaseIndicator):
    indicator_id = "boiler_aux.gm_1"

    def calculate_unit_consumption(self) -> Decimal:
        if not isinstance(self.Wgm, Decimal) or not isinstance(self.Bm, Decimal):
            return Decimal("NaN")
        if self.Wgm < Decimal("0") or self.Bm <= Decimal("0"):
            return Decimal("NaN")
        return self.Wgm / self.Bm

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if isinstance(self.Wgm, Decimal) and self.Wgm < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="给煤机电量 Wgm 不可为负值"))
        if isinstance(self.Bm, Decimal) and self.Bm == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="磨制煤量 Bm 不可为零"))
        elif isinstance(self.Bm, Decimal) and self.Bm < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="磨制煤量 Bm 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_unit_consumption()
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kW·h/t"
        self.output.description = "给煤机单耗"
        return self.output


__all__ = ["CoalFeeder"]
