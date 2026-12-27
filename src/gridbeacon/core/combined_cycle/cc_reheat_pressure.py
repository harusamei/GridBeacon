"""8.3.4 联合循环汽轮机再热蒸汽压力。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class CCReheatPressure(BaseIndicator):
    indicator_id = "combined_cycle.cc_reheat_pressure"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        values = normalize_decimal_values(self.pzr)
        if values is not None:
            for value in values:
                if value < Decimal("0"):
                    return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="再热蒸汽压力 pzr 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        values = normalize_decimal_values(self.pzr)
        value = sum(values, Decimal("0")) / Decimal(len(values)) if values else Decimal("NaN")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "MPa"
        self.output.description = "联合循环汽轮机再热蒸汽压力"
        return self.output


__all__ = ["CCReheatPressure"]
