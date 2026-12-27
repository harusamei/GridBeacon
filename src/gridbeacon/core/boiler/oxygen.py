"""4.11 锅炉氧量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BoilerOxygen(BaseIndicator):
    indicator_id = "boiler.oxygen"

    def calculate_boiler_oxygen(self) -> Decimal:
        value = getattr(self, "O2", None)
        return value if isinstance(value, Decimal) and not value.is_nan() else Decimal("NaN")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        value = getattr(self, "O2", None)
        if isinstance(value, Decimal) and (value < Decimal("0") or value > Decimal("21")):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="锅炉氧量 O2 须在 0～21％ 之间"),)
        return ()

    def _calculate(self) -> CalculationResult:
        value = self.calculate_boiler_oxygen()
        issues = ()
        if value.is_nan():
            issues = (Issue(category=ErrorCategory.MISSING_DATA, message="锅炉氧量 O2 缺失或无效"),)
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "锅炉氧量"
        self.output.status = ResultStatus.OK if not issues else ResultStatus.INVALID_INPUT
        self.output.issues = issues
        return self.output


__all__ = ["BoilerOxygen"]
