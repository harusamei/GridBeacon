"""8.3.2 联合循环汽轮机主蒸汽压力。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class CCSteamPressure(BaseIndicator):
    indicator_id = "combined_cycle.cc_stm_pressure"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        values = normalize_decimal_values(self.P)
        if values is not None:
            for value in values:
                if value < Decimal("0"):
                    return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="主蒸汽压力 P 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        values = normalize_decimal_values(self.P)
        value = sum(values, Decimal("0")) / Decimal(len(values)) if values else Decimal("NaN")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "MPa"
        self.output.description = "联合循环汽轮机主蒸汽压力"
        return self.output


__all__ = ["CCSteamPressure"]
