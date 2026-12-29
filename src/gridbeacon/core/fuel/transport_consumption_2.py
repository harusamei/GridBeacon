"""3.20 输煤（油）耗电率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class TransportConsumption2(BaseIndicator):
    indicator_id = "fuel.transport_consumption_2"

    def calculate_transport_power_rate(self) -> Decimal:
        """按公式（25）计算：Dsl / Dzf × 100。"""
        if not isinstance(self.Dsl, Decimal) or not isinstance(self.Dzf, Decimal):
            return Decimal("NaN")
        if self.Dsl < Decimal("0") or self.Dzf <= Decimal("0"):
            return Decimal("NaN")
        return self.Dsl / self.Dzf * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Dsl", "Dzf"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Dzf, Decimal) and self.Dzf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="全厂发电量 Dzf 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_transport_power_rate()
        self.output.unit = "%"
        self.output.description = "输煤（油）耗电率"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["TransportConsumption2"]
