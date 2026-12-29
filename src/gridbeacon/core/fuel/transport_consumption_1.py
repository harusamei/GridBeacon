"""3.20 输煤（油）单耗。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class TransportConsumption1(BaseIndicator):
    indicator_id = "fuel.transport_consumption_1"

    def calculate_transport_consumption(self) -> Decimal:
        """按公式（24）计算：Dsl / Brl。"""
        if not isinstance(self.Dsl, Decimal) or not isinstance(self.Brl, Decimal):
            return Decimal("NaN")
        if self.Dsl < Decimal("0") or self.Brl <= Decimal("0"):
            return Decimal("NaN")
        return self.Dsl / self.Brl

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Dsl", "Brl"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Brl, Decimal) and self.Brl == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="入炉原煤（油）总量 Brl 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_transport_consumption()
        self.output.unit = "kW·h/t"
        self.output.description = "输煤（油）单耗"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["TransportConsumption1"]
