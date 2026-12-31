"""9.3.2 电厂效率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class PlantEfficiency(BaseIndicator):
    indicator_id = "integrated.plant_efficiency"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("eta_g", "eta_q", "eta_gd", "alpha"):
            value = getattr(self, name)
            if value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
            if value > Decimal("100"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"{name} 不可超过 100%"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = (
            (self.eta_g / Decimal("100")) * (self.eta_gd / Decimal("100")) * (self.eta_q / Decimal("100"))
            + (self.alpha / Decimal("100"))
            * (self.eta_g / Decimal("100"))
            * (self.eta_gd / Decimal("100"))
            * (Decimal("1") - self.eta_q / Decimal("100"))
        ) * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "电厂效率"
        return self.output


__all__ = ["PlantEfficiency"]
