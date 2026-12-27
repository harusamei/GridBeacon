"""7.2.5 汽动给水泵组效率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class TurbinePumpEfficiency(BaseIndicator):
    indicator_id = "turbine_aux.turbine_pump_eff"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Psc < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="给水泵输出功率 Psc 不可为负值"))
        if self.Dqb < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="汽动泵汽轮机进汽流量 Dqb 不可为负值"))
        enthalpy_diff = self.hqb - self.hqp
        if enthalpy_diff == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="汽动泵汽轮机进排汽焓差不可为零"))
        if enthalpy_diff < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="汽动泵汽轮机进汽焓值必须不小于排汽理想焓值"))
        if self.Dqb == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="汽动泵汽轮机进汽流量 Dqb 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Psc * Decimal("3600") / (self.Dqb * (self.hqb - self.hqp)) * Decimal("100")

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "汽动给水泵组效率"
        return self.output


__all__ = ["TurbinePumpEfficiency"]
