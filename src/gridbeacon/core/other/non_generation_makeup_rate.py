"""10.8 非发电补水率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class NonGenerationMakeupRate(BaseIndicator):
    indicator_id = "other.non_generation_makeup_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        if self.Dfdq < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="非发电用水量 Dfdq 不可为负值"))
        if self.Dzh < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="锅炉实际总蒸发量 Dzh 不可为负值"))
        if self.Dzh == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="锅炉实际总蒸发量 Dzh 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Dfdq / self.Dzh * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "非发电补水率"
        return self.output

    def notes(self):
        return ("非发电补水率是指统计期内不参加热力循环的用后直接排掉的除盐水占锅炉实际总蒸发量的百分比。如凝汽器灌水查漏用水、锅炉酸洗后清洗用水、发电设备检修用除盐水、备用期间因水质不合格时放掉的除盐水等")

__all__ = ["NonGenerationMakeupRate"]
