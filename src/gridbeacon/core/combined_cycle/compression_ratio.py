"""8.1.7 压气机压缩比。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class CompressionRatio(BaseIndicator):
    indicator_id = "combined_cycle.compression_ratio"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.pyp < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="压气机排气压力 pyp 不可为负值"))
        if self.pyj < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="压气机进气压力 pyj 不可为负值"))
        if self.pyj == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="压气机进气压力 pyj 不可为零"))
        if self.pyp < self.pyj:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="压气机排气压力 pyp 不得小于进气压力 pyj"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.pyp / self.pyj
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "1"
        self.output.description = "压气机压缩比"
        return self.output


__all__ = ["CompressionRatio"]
