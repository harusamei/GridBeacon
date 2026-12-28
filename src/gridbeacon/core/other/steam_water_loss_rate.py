"""10.4 汽水损失率。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus


class SteamWaterLossRate(BaseIndicator):
    indicator_id = "other.steam_water_loss_rate"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        issues = []
        for name in ("Dfd", "Dwq", "Dzy", "Dws", "Dch", "Dpw", "Dhs", "Dzh"):
            if getattr(self, name) < Decimal("0"):
                issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message=f"{name} 不可为负值"))
        if self.Dzh == Decimal("0"):
            issues.append(Issue(category=ErrorCategory.ZERO_DENOMINATOR, message="锅炉实际总蒸发量 Dzh 不可为零"))
        if self.calculate_steam_water_loss_quantity() < Decimal("0"):
            issues.append(Issue(category=ErrorCategory.NEGATIVE_VALUE, message="汽水损失量 Dqs 不可为负值"))
        return tuple(issues)

    def calculate_steam_water_loss_quantity(self) -> Decimal:
        """公式（149）：计算汽水损失量 Dqs。"""
        return (
            self.Dfd
            - self.Dwq
            - self.Dzy
            - self.Dws
            - self.Dch
            - self.Dpw
            + self.Dhs
        )

    def _calculate(self) -> CalculationResult:
        dqs = self.calculate_steam_water_loss_quantity()
        value = dqs / self.Dzh * Decimal("100")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "%"
        self.output.description = "汽水损失率"
        return self.output


__all__ = ["SteamWaterLossRate"]
