"""7.8 凝结水过冷却度。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CondensateSubcool(BaseIndicator):
    indicator_id = "turbine_aux.condensate_subcool"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("tbbh", "trj"):
            value = getattr(self, name)
            if value < Decimal("-273.15"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 不得低于绝对零度"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.tbbh - self.trj
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "凝结水过冷却度"
        return self.output


__all__ = ["CondensateSubcool"]
