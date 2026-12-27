"""5.8 炉水循环泵耗电率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class FurnaceWaterCirculationPumpPowerRate(BaseIndicator):
    indicator_id = "boiler_aux.lx_2"

    def calculate_power_rate(self) -> Decimal:
        if not isinstance(self.Wlx, Decimal) or not isinstance(self.Wf, Decimal):
            return Decimal("NaN")
        if self.Wlx < Decimal("0") or self.Wf <= Decimal("0"):
            return Decimal("NaN")
        return self.Wlx / self.Wf * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if isinstance(self.Wlx, Decimal) and self.Wlx < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="炉水循环泵电量 Wlx 不可为负值"))
        if isinstance(self.Wf, Decimal) and self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="机组发电量 Wf 不可为零"))
        elif isinstance(self.Wf, Decimal) and self.Wf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="机组发电量 Wf 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        self.output.value = Decimal("NaN") if issues else self.calculate_power_rate()
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "%"
        self.output.description = "炉水循环泵耗电率"
        return self.output


__all__ = ["FurnaceWaterCirculationPumpPowerRate"]
