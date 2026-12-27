"""3.3 燃料库存量。"""

from __future__ import annotations

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class Inventory(BaseIndicator):
    """计算统计期初或期末燃料库存量。"""

    indicator_id = "fuel.inventory"

    def calculate_inventory_quantity(self) -> Decimal:
        """按公式（4）计算：Bkc = Bsr - Bhy - Bys - Bcs - Btc + Bqc。"""

        quantities = (
            self.Bsr,
            self.Bhy,
            self.Bys,
            self.Bcs,
            self.Btc,
            self.Bqc,
        )
        if any(quantity is None or not isinstance(quantity, Decimal) for quantity in quantities):
            return Decimal("NaN")
        if any(quantity < Decimal("0") for quantity in quantities):
            return Decimal("NaN")
        return self.Bsr - self.Bhy - self.Bys - self.Bcs - self.Btc + self.Bqc

    def _validate_inputs(self) -> tuple[Issue, ...]:
        """检查库存量的各项输入不能为负数。"""
        issues = []
        for name in ("Bsr", "Bhy", "Bys", "Bcs", "Btc", "Bqc"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        issues = self._validate_inputs()

        value = self.calculate_inventory_quantity()
        self.output.unit = "t"
        self.output.description = "燃料库存量"
        if issues:
            self.output.value = Decimal("NaN")
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = tuple(issues)
        else:
            self.output.value = value
            self.output.status = ResultStatus.OK
            self.output.issues = ()
        return self.output


__all__ = ["Inventory"]
