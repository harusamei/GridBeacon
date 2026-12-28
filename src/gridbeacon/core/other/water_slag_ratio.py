"""10.10.3 水灰比。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class WaterSlagRatio(BaseIndicator):
    indicator_id = "other.water_slag_ratio"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Gzls < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="输灰、渣用水量 Gzls 不可为负值"))
        if self.Gzl < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="输灰、渣质量 Gzl 不可为负值"))
        if self.Gzl == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="输灰、渣质量 Gzl 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Gzls / self.Gzl
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "t水/t灰"
        self.output.description = "水灰比"
        return self.output


__all__ = ["WaterSlagRatio"]
