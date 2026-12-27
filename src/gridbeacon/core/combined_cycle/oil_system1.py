"""8.1.12 燃油处理系统单耗。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class OilSystemUnit(BaseIndicator):
    indicator_id = "combined_cycle.oil_system1"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Wyc < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃油处理系统耗电量 Wyc 不可为负值"))
        if self.Gy < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃油处理系统流量 Gy 不可为负值"))
        if self.Gy == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃油处理系统流量 Gy 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Wyc / self.Gy
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kW·h/t"
        self.output.description = "燃油处理系统单耗"
        return self.output


__all__ = ["OilSystemUnit"]
