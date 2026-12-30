"""8.4.6 燃气—蒸汽联合循环热效率（公式123）。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CCEfficiency2(BaseIndicator):
    indicator_id = "combined_cycle.cc_efficiency2"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("eta_rj", "eta_yg", "eta_q"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.eta_rj + (Decimal("100") - self.eta_rj) * self.eta_yg * self.eta_q / Decimal("10000")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "燃气—蒸汽联合循环热效率"
        return self.output

    def notes(self) -> tuple[str, ...]:
        return (
            "存在两种计算方法， 由于联合循环将燃气轮机循环和汽轮机循环组合在一起，故也可以按此方法计算联合循环热效率。",
        )
__all__ = ["CCEfficiency2"]
