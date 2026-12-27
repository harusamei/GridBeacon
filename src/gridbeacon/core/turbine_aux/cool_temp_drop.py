"""7.4.3 冷却塔水温降。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CoolTempDrop(BaseIndicator):
    indicator_id = "turbine_aux.cool_temp_drop"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("ttj", "ttch"):
            if getattr(self, name) < Decimal("-273.15"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"输入 {name} 不得低于绝对零度"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.ttj - self.ttch
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "冷却塔水温降"
        return self.output


__all__ = ["CoolTempDrop"]
