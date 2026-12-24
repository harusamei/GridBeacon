"""4.4 锅炉再热蒸汽压力。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ReheatPressure(BaseIndicator):
    indicator_id = "boiler.reheat_pressure"

    def calculate_reheat_pressure(self) -> Decimal:
        value = getattr(self, "pzr", None)
        return value if isinstance(value, Decimal) and not value.is_nan() else Decimal("NaN")

    def _calculate(self) -> CalculationResult:
        value = self.calculate_reheat_pressure()
        issues = ()
        if value.is_nan():
            issues = (Issue(category=ErrorCategory.MISSING_DATA, message="锅炉再热蒸汽压力 pzr 缺失或无效"),)
        elif value < Decimal("0"):
            issues = (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉再热蒸汽压力 pzr 不可为负值"),)
            value = Decimal("NaN")
        self.output.value = value
        self.output.unit = "MPa"
        self.output.description = "锅炉再热蒸汽压力"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = issues
        return self.output


__all__ = ["ReheatPressure"]
