"""8.1.10 燃气轮发电机组热耗率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class GTHeatRate(BaseIndicator):
    indicator_id = "combined_cycle.gt_heat_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Gf", "Qnet", "Prj"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if self.Prj == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃气轮发电机输出功率 Prj 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Gf * self.Qnet / self.Prj
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kJ/(kW·h)"
        self.output.description = "燃气轮发电机组热耗率"
        return self.output


__all__ = ["GTHeatRate"]
