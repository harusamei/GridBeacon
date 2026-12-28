"""9.2.1 纯凝汽电厂生产厂用电率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class PureCondensingAuxRate(BaseIndicator):
    indicator_id = "integrated.pure_aux_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Wf", "Wcy", "Wh", "Wkc"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        if self.Wf == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="发电量 Wf 不可为零"))
        if self.Wh - self.Wkc < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="应扣除电量 Wkc 不可大于总耗用电量 Wh"))
        elif self.Wcy != self.Wh - self.Wkc:
            issues.append(Issue(category=ErrorCategory.OUT_OF_RANGE, message="厂用电量 Wcy 应等于 Wh-Wkc"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = (self.Wh - self.Wkc) / self.Wf * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "纯凝汽电厂生产厂用电率"
        return self.output

    def notes(self) -> tuple[str, ...]:
        return (
            "下列用电量不计入厂用电的计算：",
            "1）新设备或大修后设备的烘炉、煮炉、暖机、空载运行的电量。",
            "2）新设备在未正式移交生产前的带负荷试运行期间耗用的电量。",
            "3）计划大修以及基建、更改工程施工用的电量。",
            "4）发电机作调相机运行时耗用的电量。",
            "5）厂外运输用自备机车、船舶等耗用的电量。",
            "6）输配电用的升、降压变压器（不包括厂用变压器）、变波机、调相机等消耗的电量。",
            "7）修配车间、副业、综合利用及非生产用（食堂、宿舍、幼儿园、学校、医院、服务公司和办公室）的电量。",
        )


__all__ = ["PureCondensingAuxRate"]
