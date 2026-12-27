"""4.1 锅炉主蒸汽流量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class MainSteamFlow(BaseIndicator):
    indicator_id = "boiler.main_steam_flow"

    def calculate_main_steam_flow(self) -> Decimal:
        value = getattr(self, "d", None)
        if not isinstance(value, Decimal) or value.is_nan():
            return Decimal("NaN")
        return value

    def _validate_inputs(self) -> tuple[Issue, ...]:
        value = getattr(self, "d", None)
        if isinstance(value, Decimal) and value < Decimal("0"):
            return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉主蒸汽流量 d 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        value = self.calculate_main_steam_flow()
        issues = ()
        if value.is_nan():
            issues = (Issue(category=ErrorCategory.MISSING_DATA, message="锅炉主蒸汽流量 d 缺失或无效"),)
        self.output.value = value
        self.output.unit = "kg/h"
        self.output.description = "锅炉主蒸汽流量"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = issues
        return self.output


__all__ = ["MainSteamFlow"]
