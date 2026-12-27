"""6.12.2 汽耗率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class SteamRate(BaseIndicator):
    indicator_id = "turbine.steam_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.DL < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="主蒸汽流量累计值 DL 不可为负值"))
        if self.Wf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="机组发电量 Wf 不可为负值"))
        if self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="机组发电量 Wf 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = (self.DL * Decimal("1000")) / self.Wf

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kg/(kW·h)"
        self.output.description = "汽耗率"
        return self.output



__all__ = ["SteamRate"]
