"""8.4.3 联合循环蒸功百分率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CCSteamPowerPct(BaseIndicator):
    indicator_id = "combined_cycle.cc_stm_power_pct"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Pqj < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="汽轮机功率 Pqj 不可为负值"))
        if self.Plh < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="联合循环总功率 Plh 不可为负值"))
        if self.Plh == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="联合循环总功率 Plh 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Pqj / self.Plh * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "联合循环蒸功百分率"
        return self.output


__all__ = ["CCSteamPowerPct"]
