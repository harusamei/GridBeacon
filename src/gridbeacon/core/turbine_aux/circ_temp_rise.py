"""7.6 循环水温升。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CircWaterTempRise(BaseIndicator):
    indicator_id = "turbine_aux.circ_temp_rise"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("txhc", "txhj"):
            value = getattr(self, name)
            if value < Decimal("-273.15"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 不得低于绝对零度"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.txhc - self.txhj
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "循环水温升"
        return self.output


__all__ = ["CircWaterTempRise"]
