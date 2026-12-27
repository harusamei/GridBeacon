"""6.1 汽轮机主蒸汽流量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class MainSteamFlow(BaseIndicator):
    indicator_id = "turbine.main_steam_flow"

    def calculate_flow(self) -> Decimal:
        values = normalize_decimal_values(getattr(self, "Dzq", None))
        if values is None or any(value.is_nan() or value < 0 for value in values):
            return Decimal("NaN")
        return sum(values, Decimal("0"))

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查主蒸汽流量不能为负数。"""
        values = normalize_decimal_values(getattr(self, "Dzq", None))
        if values is None:
            return ()
        for value in values:
            if value.is_nan():
                continue
            if value < Decimal("0"):
                return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="主蒸汽流量 Dzq 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = Decimal("NaN") if issues else self.calculate_flow()
        self.output.value = value
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "kg/h"
        self.output.description = "汽轮机主蒸汽流量"
        return self.output


__all__ = ["MainSteamFlow"]
