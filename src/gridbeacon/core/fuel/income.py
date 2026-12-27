"""3.1 燃料收入量。

采用统计计算方法：
    a）货票统计法：用货票数量相加所得；统计时按规定计算运损和盈亏吨。
"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class Income(BaseIndicator):
    """统计期内实际收入的燃料总量。"""

    indicator_id = "fuel.income"

    def __init__(self) -> None:
        super().__init__()

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """验证输入变量是否符合要求。"""

        issues = []
        for name in ("bdh", "bzj", "bdf", "bdl", "bsc", "bjw", "bqt"):
            value = getattr(self, name)
            if value is not None and value < Decimal("0"):
                issues.append(
                    Issue(
                        category=ErrorCategory.NEGATIVE_VALUE,
                        message=f"输入变量 {name} 不应为负数",
                    )
                )

        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        """按公式（1）汇总七项燃料到货量。"""

        quantities = (
            self.bdh,
            self.bzj,
            self.bdf,
            self.bdl,
            self.bsc,
            self.bjw,
            self.bqt,
        )

        total = sum((quantity for quantity in quantities if quantity is not None), Decimal("0"))
        self.output.value = total
        self.output.unit = "t"
        self.output.description = "燃料收入量"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["Income"]
