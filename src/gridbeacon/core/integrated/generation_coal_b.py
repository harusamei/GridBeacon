"""9.4.2 发电煤耗（b，电厂效率法）。按公式 (140)"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class GenerationCoalConsumptionB(BaseIndicator):
    indicator_id = "integrated.generation_coal_b"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.eta_c <= Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="电厂效率 eta_c 必须大于 0"))
        if self.eta_c > Decimal("100"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="电厂效率 eta_c 不可超过 100%"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = Decimal("360000000") / (Decimal("29271") * self.eta_c)
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "g/(kW·h)"
        self.output.description = "发电标准煤耗"
        return self.output


__all__ = ["GenerationCoalConsumptionB"]
