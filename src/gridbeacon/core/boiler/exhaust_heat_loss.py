"""4.15.2.2 排烟热损失。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class BoilerEfficiencyReverse2(BaseIndicator):
    """按公式（35）～（42）计算排烟热损失。"""

    indicator_id = "boiler.exhaust_heat_loss"

    @staticmethod
    def get_coefficients(fuel_type: str) -> tuple[Decimal, Decimal]:
        coefficients = {
            "无烟煤": (Decimal("0.98"), Decimal("0.2659")),
            "贫煤": (Decimal("0.98"), Decimal("0.2608")),
            "烟煤": (Decimal("0.98"), Decimal("0.2620")),
            "长焰煤": (Decimal("0.98"), Decimal("0.2595")),
            "褐煤": (Decimal("0.98"), Decimal("0.2620")),
        }
        return coefficients.get(fuel_type, (Decimal("0.98"), Decimal("0.2620")))

    def calculate_exhaust_loss(self) -> Decimal:
        names = ("qnet_ar", "tpy", "tsf", "cp_py", "cp_h2o", "alpha_py", "Har", "Mar", "dk")
        if not all(isinstance(getattr(self, name), Decimal) for name in names):
            return Decimal("NaN")
        if self.qnet_ar <= Decimal("0"):
            return Decimal("NaN")
        if any(getattr(self, name) < Decimal("0") for name in ("qnet_ar", "tpy", "tsf", "cp_py", "cp_h2o", "alpha_py", "Har", "Mar", "dk")):
            return Decimal("NaN")

        k1, k2 = self.get_coefficients(getattr(self, "fuel_type", "烟煤") or "烟煤")
        vgk = self.qnet_ar * k2 / Decimal("1000")
        vgy = k1 * vgk + (self.alpha_py - Decimal("1")) * vgk
        vh2o = Decimal("1.24") * ((Decimal("9") * self.Har + self.Mar) / Decimal("100") + Decimal("1.293") * self.alpha_py * vgk * self.dk)
        temperature_diff = self.tpy - self.tsf
        q2gy = vgy * self.cp_py * temperature_diff
        q2h2o = vh2o * self.cp_h2o * temperature_diff
        q2 = q2gy + q2h2o
        return q2 / self.qnet_ar * Decimal("100")

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("qnet_ar", "tpy", "tsf", "cp_py", "cp_h2o", "alpha_py", "Har", "Mar", "dk"):
            value = getattr(self, name)
            if isinstance(value, Decimal) and value < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"输入 {name} 不可为负值"))
        if isinstance(self.qnet_ar, Decimal) and self.qnet_ar == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="收到基低位发热量 qnet_ar 不可为零"))
        return tuple(issues)

    def _calculate(self) -> CalculationResult:
        self.output.value = self.calculate_exhaust_loss()
        self.output.unit = "%"
        self.output.description = "排烟热损失"
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        return self.output


__all__ = ["BoilerEfficiencyReverse2"]
