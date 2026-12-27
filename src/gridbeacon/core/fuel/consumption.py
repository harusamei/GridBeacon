"""3.2 燃料耗用量。

燃料耗用量是统计期内生产和非生产实际消耗的燃料总量。
"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class Consumption(BaseIndicator):
    """统计期内实际消耗的燃料总量。"""

    indicator_id = "fuel.consumption"

    def __init__(self) -> None:
        super().__init__()

    def _calculate(self) -> CalculationResult:
        """按公式（3）汇总发电、供热、非生产及其他燃料耗用量。"""

        quantities = (
            self.bfd,
            self.bgr,
            self.bfs,
            self.bth,
        )

        total = sum(
            (quantity for quantity in quantities if quantity is not None),
            Decimal("0"),
        )
        self.output.value = total
        self.output.unit = "t"
        self.output.description = "燃料耗用量"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查各项燃料耗用量不能为负数。"""
        issues = []
        for name in ("bfd", "bgr", "bfs", "bth"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        return tuple(issues)


__all__ = ["Consumption"]
