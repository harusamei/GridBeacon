import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.integrated import (
    HeatRatio,
    HeatPowerRatio,
    HeatingQuantityA,
    HeatingQuantityB,
)


class IntegratedIndicators91CompatibilityTest(unittest.TestCase):
    def test_heating_compatibility_export(self):
        from gridbeacon.core.integrated.heating import (
            HeatingQuantityA,
            HeatingQuantityB,
            HeatRatio,
            HeatPowerRatio,
        )

        self.assertEqual(HeatingQuantityA.indicator_id, "integrated.heating_quantity_a")
        self.assertEqual(HeatingQuantityB.indicator_id, "integrated.heating_quantity_b")
        self.assertEqual(HeatRatio.indicator_id, "integrated.heat_ratio")
        self.assertEqual(HeatPowerRatio.indicator_id, "integrated.heat_power_ratio")


class IntegratedIndicators91Test(unittest.TestCase):
    def test_heat_ratio_formula_127(self):
        result = HeatRatio().calculate({
            "Qgr": Decimal("250"),
            "Qsr": Decimal("1000"),
        })
        self.assertEqual(result.value, Decimal("25"))
        self.assertEqual(result.unit, "%")

    def test_heat_power_ratio_formula_128(self):
        result = HeatPowerRatio().calculate({
            "Qgr": Decimal("250"),
            "Wf": Decimal("500"),
        })
        self.assertEqual(result.value, Decimal("0.5"))
        self.assertEqual(result.unit, "GJ/(MW·h)")

    def test_ratio_zero_denominator(self):
        result = HeatRatio().calculate({
            "Qgr": Decimal("250"),
            "Qsr": Decimal("0"),
        })
        self.assertEqual(result.status.value, "无效输入")

    def test_heat_power_negative_value(self):
        result = HeatPowerRatio().calculate({
            "Qgr": Decimal("-1"),
            "Wf": Decimal("500"),
        })
        self.assertEqual(result.status.value, "无效输入")

    def test_heating_quantity_a_formula_125(self):
        result = HeatingQuantityA().calculate({
            "Di": Decimal("100"),
            "hi": Decimal("3000"),
            "Dj": Decimal("80"),
            "hj": Decimal("500"),
            "Dk": Decimal("10"),
            "hk": Decimal("100"),
        })
        self.assertEqual(result.value, Decimal("0.261"))

    def test_heating_quantity_b_formula_126(self):
        result = HeatingQuantityB().calculate({
            "Qj": Decimal("261000"),
            "eta_j": Decimal("90"),
        })
        self.assertEqual(result.value, Decimal("0.29"))

    def test_heating_quantity_b_zero_efficiency(self):
        result = HeatingQuantityB().calculate({
            "Qj": Decimal("261000"),
            "eta_j": Decimal("0"),
        })
        self.assertEqual(result.status.value, "无效输入")


if __name__ == "__main__":
    unittest.main()
