"""3.22 皮带秤校验合格率。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class ScaleAcceptance(BaseIndicator):
    """计算皮带秤校验合格次数占校验总次数的百分比。"""

    indicator_id = "fuel.scale_acceptance"

    def calculate_scale_acceptance_rate(self) -> Decimal:
        """按公式（27）计算：Lxy = Nxy / Nxz × 100。"""

        if not isinstance(self.Nxy, Decimal) or not isinstance(self.Nxz, Decimal):
            return Decimal("NaN")
        if self.Nxy < Decimal("0") or self.Nxz <= Decimal("0"):
            return Decimal("NaN")
        if self.Nxy > self.Nxz:
            return Decimal("NaN")
        return self.Nxy / self.Nxz * Decimal("100")

    def _calculate(self) -> CalculationResult:
        issues = []
        for name in ("Nxy", "Nxz"):
            value = getattr(self, name)
            if value is not None and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.Nxz, Decimal) and self.Nxz == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="皮带秤校验总次数 Nxz 不可为零"))
        if isinstance(self.Nxy, Decimal) and isinstance(self.Nxz, Decimal) and self.Nxy > self.Nxz:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="合格次数 Nxy 不得大于校验总次数 Nxz"))

        value = self.calculate_scale_acceptance_rate()
        self.output.value = value
        self.output.unit = "%"
        self.output.description = "皮带秤校验合格率"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["ScaleAcceptance"]
