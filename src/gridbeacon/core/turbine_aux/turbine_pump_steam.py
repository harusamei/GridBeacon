"""7.2.6 汽动给水泵组汽耗率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class TurbinePumpSteam(BaseIndicator):
    indicator_id = "turbine_aux.turbine_pump_steam"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Dqb < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="汽动泵汽轮机进汽流量 Dqb 不可为负值"))
        if self.Psc < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="给水泵输出功率 Psc 不可为负值"))
        if self.Psc == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="给水泵输出功率 Psc 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Dqb / self.Psc

        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "kg/(kW·h)"
        self.output.description = "汽动给水泵组汽耗率"
        return self.output


__all__ = ["TurbinePumpSteam"]
