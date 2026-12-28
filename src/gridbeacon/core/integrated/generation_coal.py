"""9.4.2 发电煤耗，可按标准煤量或电厂效率计算。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class GenerationCoalConsumption(BaseIndicator):
    indicator_id = "integrated.generation_coal"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Bb < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="标准煤量 Bb 不可为负值"))
        if self.Wf < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="发电量 Wf 不可为负值"))
        if self.Bb != Decimal("0") or self.Wf != Decimal("0"):
            if self.Wf == Decimal("0"):
                issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="发电量 Wf 不可为零"))
        if self.eta_c != Decimal("0"):
            if self.eta_c < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="电厂效率 eta_c 不可为负值"))
            if self.eta_c > Decimal("100"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="电厂效率 eta_c 不可超过 100%"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        if self.eta_c != Decimal("0"):
            value = Decimal("360000000") / (Decimal("29271") * self.eta_c)
        else:
            value = self.Bb * Decimal("1000000") / self.Wf
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "g/(kW·h)"
        self.output.description = "发电标准煤耗"
        return self.output


__all__ = ["GenerationCoalConsumption"]
