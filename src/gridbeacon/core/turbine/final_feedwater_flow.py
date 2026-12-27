"""6.8 最终给水流量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class FinalFeedwaterFlow(BaseIndicator):
    indicator_id = "turbine.final_feedwater_flow"

    def calculate_flow(self) -> Decimal:
        values = normalize_decimal_values(getattr(self, "Dgs", None))
        if values is None or any(v.is_nan() or v < 0 for v in values):
            return Decimal("NaN")
        return sum(values, Decimal("0"))

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查最终给水流量不能为负数。"""
        values = normalize_decimal_values(getattr(self, "Dgs", None))
        if values is None:
            return ()
        for value in values:
            if not value.is_nan() and value < Decimal("0"):
                return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="最终给水流量 Dgs 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = Decimal("NaN") if issues else self.calculate_flow()
        self.output.value = value
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "kg/h"
        self.output.description = "最终给水流量"
        return self.output


__all__ = ["FinalFeedwaterFlow"]
