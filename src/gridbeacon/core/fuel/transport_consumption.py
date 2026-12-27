"""3.20 输煤（油）单耗、输煤（油）耗电率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class TransportConsumption(BaseIndicator):
    """计算输煤（油）系统单耗和耗电率。"""

    indicator_id = "fuel.transport_consumption"

    def calculate_transport_consumption(self) -> Decimal:
        """按公式（24）计算输煤（油）单耗：Dsl / Brl。"""

        if not isinstance(self.Dsl, Decimal) or not isinstance(self.Brl, Decimal):
            return Decimal("NaN")
        if self.Dsl < Decimal("0") or self.Brl <= Decimal("0"):
            return Decimal("NaN")
        return self.Dsl / self.Brl

    def calculate_transport_power_rate(self) -> Decimal:
        """按公式（25）计算耗电率：Dsl / Dzf × 100。"""

        if not isinstance(self.Dsl, Decimal) or not isinstance(self.Dzf, Decimal):
            return Decimal("NaN")
        if self.Dsl < Decimal("0") or self.Dzf <= Decimal("0"):
            return Decimal("NaN")
        return self.Dsl / self.Dzf * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查输煤系统用电量、入炉量和发电量边界。"""
        issues = []
        for name in ("Dsl", "Brl", "Dzf"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Brl, Decimal) and self.Brl == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="入炉原煤（油）总量 Brl 不可为零"))
        if isinstance(self.Dzf, Decimal) and self.Dzf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="全厂发电量 Dzf 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = self.calculate_transport_consumption()
        self.output.value = value
        self.output.unit = "kW·h/t"
        self.output.description = "输煤（油）单耗"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["TransportConsumption"]
