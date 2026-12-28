"""9.2.2.2 发电厂用电率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class GenerationAuxRate(BaseIndicator):
    indicator_id = "integrated.generation_aux_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Wcy", "Wkc", "Wr", "Wf"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        if self.Wcy - self.Wkc - self.Wr < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="Wcy-Wkc-Wr 不可为负值"))
        if self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="发电量 Wf 不可为零"))
        return tuple(issues)

    def calculate_generation_aux_power(self) -> Decimal:
        """公式（133）：计算发电用的厂用电量 Wd。"""
        return self.Wcy - self.Wkc - self.Wr

    def _calculate(self) -> CalculationResult:
        wd = self.calculate_generation_aux_power()
        value = wd / self.Wf * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "发电厂用电率"
        return self.output


__all__ = ["GenerationAuxRate"]
