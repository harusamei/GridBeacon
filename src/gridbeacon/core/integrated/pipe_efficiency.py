"""9.3.1 管道效率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class PipeEfficiency(BaseIndicator):
    indicator_id = "integrated.pipe_efficiency"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Qq", "Qg"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        if self.Qg == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="锅炉输出热量 Qg 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Qq / self.Qg * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "管道效率"
        return self.output

    def notes(self):
        return (
            "管道效率考虑的内容包括\n 纯粹的管道损失、机组排污、汽水损失等未能被汽机有效利用的热量。\n 其中，锅炉的输出热量是由燃料量、燃料低位发热量及锅炉热效率（反平衡）计算得出。"
        )

__all__ = ["PipeEfficiency"]
