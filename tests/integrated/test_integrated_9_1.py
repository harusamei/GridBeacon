import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.integrated import (
    HeatRatio,
    HeatPowerRatio,
    HeatingQuantity,
    HeatingQuantityA,
    HeatingQuantityB,
)


class IntegratedIndicators91CompatibilityTest(unittest.TestCase):
    def test_heating_compatibility_export(self):
        from gridbeacon.core.integrated.heating import (
            HeatingQuantity,
            HeatingQuantityA,
            HeatingQuantityB,
            HeatRatio,
            HeatPowerRatio,
        )

        self.assertEqual(HeatingQuantity.indicator_id, "integrated.heating_quantity")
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
        self.assertEqual(result.value, Decimal("0.259"))

    def test_heating_quantity_formula_124(self):
        result = HeatingQuantity().calculate({
            "Qgr1": Decimal("0.261"),
            "Qgr2": Decimal("0.290"),
        })
        self.assertEqual(result.value, Decimal("0.551"))
        self.assertEqual(result.unit, "GJ")

    def test_heating_quantity_b_formula_126(self):
        result = HeatingQuantityB().calculate({
            "Di": Decimal("10000"),
            "hi": Decimal("3000"),
            "Dj": Decimal("1000"),
            "hj": Decimal("500"),
            "Dk": Decimal("500"),
            "hk": Decimal("1000"),
            "eta_rw": Decimal("100"),
        })
        self.assertEqual(result.value, Decimal("0.29"))

    def test_heating_quantity_b_zero_efficiency(self):
        result = HeatingQuantityB().calculate({
            "Di": Decimal("10000"),
            "hi": Decimal("3000"),
            "Dj": Decimal("1000"),
            "hj": Decimal("500"),
            "Dk": Decimal("500"),
            "hk": Decimal("1000"),
            "eta_rw": Decimal("0"),
        })
        self.assertEqual(result.status.value, "无效输入")

    def test_heating_quantity_negative_input(self):
        result = HeatingQuantity().calculate({
            "Qgr1": Decimal("-0.1"),
            "Qgr2": Decimal("0.2"),
        })
        self.assertEqual(result.status.value, "无效输入")


if __name__ == "__main__":
    unittest.main()
