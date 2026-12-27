"""5.2 送风机单耗。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ForcedDraftFan(BaseIndicator):
    indicator_id = "boiler_aux.sf_fan_1"

    def calculate_unit_consumption(self) -> Decimal:
        if not isinstance(self.Wsf, Decimal) or not isinstance(self.DL, Decimal):
            return Decimal("NaN")
        if self.Wsf < Decimal("0") or self.DL <= Decimal("0"):
            return Decimal("NaN")
        return self.Wsf / self.DL

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if isinstance(self.Wsf, Decimal) and self.Wsf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="送风机电量 Wsf 不可为负值"))
        if isinstance(self.DL, Decimal) and self.DL == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="主蒸汽流量 DL 不可为零"))
        elif isinstance(self.DL, Decimal) and self.DL < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="主蒸汽流量 DL 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        self.output.value = Decimal("NaN") if issues else self.calculate_unit_consumption()
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "kW·h/t"
        self.output.description = "送风机单耗"
        return self.output


__all__ = ["ForcedDraftFan"]
