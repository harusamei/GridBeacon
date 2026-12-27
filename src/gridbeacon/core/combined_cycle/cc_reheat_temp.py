"""8.3.5 联合循环汽轮机再热蒸汽温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class CCReheatTemp(BaseIndicator):
    indicator_id = "combined_cycle.cc_reheat_temp"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        values = normalize_decimal_values(self.tzr)
        if values is not None:
            for value in values:
                if value < Decimal("-273.15"):
                    return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="再热蒸汽温度 tzr 不得低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        values = normalize_decimal_values(self.tzr)
        value = sum(values, Decimal("0")) / Decimal(len(values)) if values else Decimal("NaN")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "联合循环汽轮机再热蒸汽温度"
        return self.output


__all__ = ["CCReheatTemp"]
