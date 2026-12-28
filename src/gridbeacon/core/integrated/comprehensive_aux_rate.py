"""9.2.3 综合厂用电率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ComprehensiveAuxRate(BaseIndicator):
    indicator_id = "integrated.comprehensive_aux_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Wf", "Wwg", "Wgk"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        if self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="全厂发电量 Wf 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = (self.Wf - self.Wgk + self.Wwg) / self.Wf * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "综合厂用电率"
        return self.output


__all__ = ["ComprehensiveAuxRate"]
