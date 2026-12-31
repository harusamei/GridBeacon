"""9.4.2 发电煤耗（a，标准煤量法）。按公式 (139)"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class GenerationCoalConsumptionA(BaseIndicator):
    indicator_id = "integrated.generation_coal_a"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []

        if self.Bb < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="标准煤量 Bb 不可为负值"))
        if self.Wf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="发电量 Wf 不可为负值"))
        if self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="发电量 Wf 不可为零"))

        if self.alpha < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="供热比 alpha 不可为负值"))
        if self.alpha > Decimal("100"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="供热比 alpha 不可超过 100%"))

        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Bb * (Decimal("1") - self.alpha / Decimal("100")) * Decimal("1000000") / self.Wf
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "g/(kW·h)"
        self.output.description = "发电标准煤耗"
        return self.output


__all__ = ["GenerationCoalConsumptionA"]
