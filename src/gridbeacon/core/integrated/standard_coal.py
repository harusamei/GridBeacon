"""9.4.1 标准煤量正平衡法。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class StandardCoalQuantity(BaseIndicator):
    indicator_id = "integrated.standard_coal"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Bh", "Bkc"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Bh - self.Bkc
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "t"
        self.output.description = "标准煤量"
        return self.output


__all__ = ["StandardCoalQuantity"]
