"""8.3.3 联合循环汽轮机主蒸汽温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class CCSteamTemp(BaseIndicator):
    indicator_id = "combined_cycle.cc_stm_temp"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        values = normalize_decimal_values(self.T)
        if values is not None:
            for value in values:
                if value < Decimal("-273.15"):
                    return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="主蒸汽温度 T 不得低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        values = normalize_decimal_values(self.T)
        value = sum(values, Decimal("0")) / Decimal(len(values)) if values else Decimal("NaN")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "联合循环汽轮机主蒸汽温度"
        return self.output


__all__ = ["CCSteamTemp"]
