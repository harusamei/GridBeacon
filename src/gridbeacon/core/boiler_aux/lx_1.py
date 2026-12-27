"""5.8 炉水循环泵单耗。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class FurnaceWaterCirculationPump(BaseIndicator):
    indicator_id = "boiler_aux.lx_1"

    def calculate_unit_consumption(self) -> Decimal:
        if not isinstance(self.Wlx, Decimal) or not isinstance(self.DL, Decimal):
            return Decimal("NaN")
        if self.Wlx < Decimal("0") or self.DL <= Decimal("0"):
            return Decimal("NaN")
        return self.Wlx / self.DL

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if isinstance(self.Wlx, Decimal) and self.Wlx < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="炉水循环泵电量 Wlx 不可为负值"))
        if isinstance(self.DL, Decimal) and self.DL == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="锅炉主蒸汽流量 DL 不可为零"))
        elif isinstance(self.DL, Decimal) and self.DL < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉主蒸汽流量 DL 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        self.output.value = Decimal("NaN") if issues else self.calculate_unit_consumption()
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "kW·h/t"
        self.output.description = "炉水循环泵单耗"
        return self.output


__all__ = ["FurnaceWaterCirculationPump"]
