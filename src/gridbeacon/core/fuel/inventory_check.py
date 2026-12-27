"""3.9 燃料盘点库存量。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class InventoryCheck(BaseIndicator):
    """读取燃料盘点库存量。"""

    indicator_id = "fuel.inventory_check"

    def calculate_inventory_check_quantity(self) -> Decimal:
        """Bpd 为人工盘点或仪器检测得到的燃料盘点库存量。"""

        if not isinstance(self.Bpd, Decimal) or self.Bpd < Decimal("0"):
            return Decimal("NaN")
        return self.Bpd

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查盘点库存量不能为负数。"""
        if isinstance(self.Bpd, Decimal) and self.Bpd < Decimal("0"):
            return (Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃料盘点库存量 Bpd 不可为负值"),)
        return ()

    def _calculate(self) -> CalculationResult:
        issues = []
        if isinstance(self.Bpd, Decimal) and self.Bpd < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="燃料盘点库存量 Bpd 不可为负值"))

        value = self.calculate_inventory_check_quantity()
        self.output.unit = "t"
        self.output.description = "燃料盘点库存量"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.value = value
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["InventoryCheck"]
