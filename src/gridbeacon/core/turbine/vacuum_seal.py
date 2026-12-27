"""6.11 真空系统严密性。"""

from decimal import Decimal
from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class VacuumSeal(BaseIndicator):
    indicator_id = "turbine.vacuum_seal"

    def calculate_vacuum_drop_rate(self) -> Decimal:
        if not isinstance(self.vacuum_drop, Decimal) or not isinstance(self.test_time, Decimal): return Decimal("NaN")
        if self.vacuum_drop.is_nan() or self.test_time.is_nan() or self.vacuum_drop < 0 or self.test_time <= 0:
            return Decimal("NaN")
        return self.vacuum_drop / self.test_time

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查真空下降值、试验时间及下降速度边界。"""
        issues = []
        for name in ("vacuum_drop", "test_time"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and not value.is_nan() and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.test_time, Decimal) and not self.test_time.is_nan() and self.test_time == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="试验时间 test_time 不可为零"))
        if isinstance(self.vacuum_drop, Decimal) and isinstance(self.test_time, Decimal):
            if self.test_time > Decimal("0"):
                drop_rate = self.calculate_vacuum_drop_rate()
                if not drop_rate.is_nan() and drop_rate > Decimal("400"):
                    issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="平均真空下降速度不得大于 400 Pa/min"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        value = Decimal("NaN") if issues else self.calculate_vacuum_drop_rate()
        self.output.value = value
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues)
        self.output.unit = "Pa/min"
        self.output.description = "真空系统下降速度"
        return self.output


__all__ = ["VacuumSeal"]
