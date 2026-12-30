"""8.4.6 燃气—蒸汽联合循环热效率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CCEfficiency(BaseIndicator):
    indicator_id = "combined_cycle.cc_efficiency"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Plh < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="联合循环功率 Plh 不可为负值"))
        if self.Gf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃料量 Gf 不可为负值"))
        if self.Qnet < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃料低位发热量 Qnet 不可为负值"))
        if self.Gf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃料量 Gf 不可为零"))
        if self.Qnet == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="燃料低位发热量 Qnet 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = Decimal("3600") * self.Plh / (self.Gf * self.Qnet) * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "燃气—蒸汽联合循环热效率"
        return self.output

    def notes(self) -> tuple[str, ...]:
        return ("与原公式不完全一致，按当前单位口径等价为乘以 3600 和 100",)

__all__ = ["CCEfficiency"]
