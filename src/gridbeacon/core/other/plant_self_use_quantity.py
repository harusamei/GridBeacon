"""10.6 电厂自用汽（水）量。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class PlantSelfUseQuantity(BaseIndicator):
    indicator_id = "other.plant_self_use_quantity"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Dzyq", "Dzyw"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Dzyq + self.Dzyw
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "t"
        self.output.description = "电厂自用汽（水）量"
        return self.output

__all__ = ["PlantSelfUseQuantity"]
