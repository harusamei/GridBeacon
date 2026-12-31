"""10.10.3 水力输送灰渣质量。按公式 (157)"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class WaterSlagMass(BaseIndicator):
    indicator_id = "other.water_slag_mass"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []

        if self.Brl < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="入炉煤总量 Brl 不可为负值"))

        for name in ("Aar", "Cbar"):
            value = getattr(self, name)
            if value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
            if value > Decimal("100"):
                issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message=f"{name} 不可超过 100%"))

        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        aar_ratio = self.Aar / Decimal("100")
        cbar_ratio = self.Cbar / Decimal("100")
        value = aar_ratio * self.Brl * (Decimal("1") + cbar_ratio)
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "t"
        self.output.description = "水力输送的灰、渣质量"
        return self.output


__all__ = ["WaterSlagMass"]
