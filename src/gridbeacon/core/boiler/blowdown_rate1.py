"""4.16 锅炉排污率（排污量与蒸发量法）。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BlowdownRate1(BaseIndicator):
    """按公式（48）计算排污量与蒸发量之比。"""

    indicator_id = "boiler.blowdown_rate1"

    def calculate_blowdown_rate(self, dpw: Decimal | None = None, d: Decimal | None = None) -> Decimal:
        if dpw is None:
            dpw = getattr(self, "Dpw", None)
        if d is None:
            d = getattr(self, "D", None)
        if not isinstance(dpw, Decimal) or not isinstance(d, Decimal):
            return Decimal("NaN")
        if dpw.is_nan() or d.is_nan() or dpw < Decimal("0") or d <= Decimal("0"):
            return Decimal("NaN")
        return dpw / d * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        dpw = getattr(self, "Dpw", None)
        d = getattr(self, "D", None)
        if isinstance(dpw, Decimal) and dpw < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉排污量 Dpw 不可为负值"))
        if isinstance(d, Decimal) and d == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="锅炉实际蒸发量 D 不可为零"))
        elif isinstance(d, Decimal) and d < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉实际蒸发量 D 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.calculate_blowdown_rate(getattr(self, "Dpw"), getattr(self, "D"))
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "锅炉排污率（排污量与蒸发量法）"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output

    def notes(self) -> tuple[str, ...]:
        return ("如有锅炉排污计量装置，可直接测量排污量。",)


__all__ = ["BlowdownRate1"]
