"""5.10 脱硫耗电率。"""

from decimal import Decimal
from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class Desulfurization(BaseIndicator):
    indicator_id = "boiler_aux.tl"

    def calculate_power_rate(self) -> Decimal:
        if not isinstance(self.Wtl, Decimal) or not isinstance(self.Wf, Decimal): return Decimal("NaN")
        if self.Wtl.is_nan() or self.Wf.is_nan() or self.Wtl < 0 or self.Wf <= 0: return Decimal("NaN")
        return self.Wtl / self.Wf * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查脱硫耗电量及发电量分母边界。"""
        issues = []
        for name in ("Wtl", "Wf"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Wf, Decimal) and not self.Wf.is_nan() and self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="相关机组发电量 Wf 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()
        self.output.value = Decimal("NaN") if issues else self.calculate_power_rate()
        self.output.status = ResultStatus.INVALID_INPUT if issues else ResultStatus.OK
        self.output.issues = tuple(issues); self.output.unit = "%"; self.output.description = "脱硫耗电率"
        return self.output
