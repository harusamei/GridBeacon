"""8.1.1 压气机进气温度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CompressorInTemp(BaseIndicator):
    indicator_id = "combined_cycle.ci_temp"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        if self.T1 < Decimal("-273.15"):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="压气机进气温度 T1 不得低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        self.output.value = self.T1
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "压气机进气温度"
        return self.output


__all__ = ["CompressorInTemp"]
