"""10.2 生产补水率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ProductionMakeupRate(BaseIndicator):
    indicator_id = "other.production_makeup_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Lfd", "Lgr", "Lfg"):
            value = getattr(self, name)
            if value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Lfd + self.Lgr + self.Lfg
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "生产补水率"
        return self.output


__all__ = ["ProductionMakeupRate"]
