"""9.5.2 综合供电煤耗（a，直接法）。按公式 (143) 左式"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ComprehensiveSupplyCoalA(BaseIndicator):
    indicator_id = "integrated.comprehensive_supply_coal_a"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Bb", "Wgk", "Wwg"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        comprehensive_power = self.Wgk - self.Wwg
        if comprehensive_power <= Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="综合供电量 Wgk-Wwg 不应小于或等于零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Bb / (self.Wgk - self.Wwg) * Decimal("1000000")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "g/(kW·h)"
        self.output.description = "综合供电煤耗"
        return self.output


__all__ = ["ComprehensiveSupplyCoalA"]
