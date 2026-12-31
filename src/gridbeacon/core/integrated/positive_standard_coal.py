"""9.4.1 标准煤量正平衡法。按公式 (137)"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class PositiveStandardCoalQuantity(BaseIndicator):
    indicator_id = "integrated.positive_standard_coal"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Bh", "Bkc"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        value = self.Bh - self.Bkc
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "t"
        self.output.description = "标准煤量"
        return self.output

    def notes(self) -> tuple[str, ...]:
        return (
            "应扣除的非生产用燃料量：",
            "1）新设备或大修后设备的烘炉、煮炉、暖机、空载运行的燃料。",
            "2）新设备在未移交生产前的带负荷试运行期间，耗用的燃料。",
            "3）计划大修以及基建、更改工程施工用的燃料。",
            "4）发电机做调相运行时耗用的燃料。",
            "5）厂外运输用自备机车、船舶等耗用的燃料。",
            "6）修配车间、副业、综合利用及非生产用（食堂、宿舍、幼儿园、学校、医院、服务公司和办公室等）的燃料。",
        )

__all__ = ["PositiveStandardCoalQuantity"]
