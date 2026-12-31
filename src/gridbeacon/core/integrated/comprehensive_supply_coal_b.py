"""9.5.2 综合供电煤耗（b，换算法）。按公式 (143) 右式"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ComprehensiveSupplyCoalB(BaseIndicator):
    indicator_id = "integrated.comprehensive_supply_coal_b"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []

        if self.bf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="发电标准煤耗 bf 不可为负值"))

        if self.Lzh < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="综合厂用电率 Lzh 不可为负值"))
        if self.Lzh >= Decimal("100"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="综合厂用电率 Lzh 不可大于或等于 100%"))

        if self.alpha < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="供热比 alpha 不可为负值"))
        if self.alpha >= Decimal("100"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="供热比 alpha 不可大于或等于 100%"))

        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.bf / ((Decimal("1") - self.Lzh / Decimal("100")) * (Decimal("1") - self.alpha / Decimal("100")))
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "g/(kW·h)"
        self.output.description = "综合供电煤耗"
        return self.output


__all__ = ["ComprehensiveSupplyCoalB"]
