"""8.1.13 气体燃料增压系统单耗。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class GasBoostUnit(BaseIndicator):
    indicator_id = "combined_cycle.gas_boost1"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Wqz < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="增压系统耗电量 Wqz 不可为负值"))
        if self.VL < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="标准状态燃气流量 VL 不可为负值"))
        if self.VL == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="标准状态燃气流量 VL 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Wqz / self.VL
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kW·h/m³"
        self.output.description = "气体燃料增压系统单耗"
        return self.output


__all__ = ["GasBoostUnit"]
