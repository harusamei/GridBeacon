"""9.2.2.1 供热厂用电率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class HeatAuxRate(BaseIndicator):
    indicator_id = "integrated.heat_aux_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("alpha", "Wcy", "Wcf", "Wcr", "Qgr"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        if self.alpha > Decimal("100"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="分摊系数 alpha 不可超过 100%"))
        if self.Wcf + self.Wcr > self.Wcy:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="Wcf 与 Wcr之和不可大于 Wcy"))
        if self.Qgr == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="供热量之和 Qgr 不可为零"))
        return tuple(issues)

    def calculate_heat_aux_power(self) -> Decimal:
        """公式（131）：计算供热耗用的厂用电量 Wr。"""
        return self.alpha / Decimal("100") * (self.Wcy - self.Wcf - self.Wcr) + self.Wcr

    def _calculate(self) -> CalculationResult:
        wr = self.calculate_heat_aux_power()
        value = Decimal("360000") * wr / (Decimal("1000000") * self.Qgr)
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "供热厂用电率"
        return self.output


__all__ = ["HeatAuxRate"]
