"""锅炉热效率正平衡指标测试示例。"""

import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.boiler.efficiency1 import BoilerEfficiency
from gridbeacon.core.models import ErrorCategory, ResultStatus


class BoilerEfficiencyTest(unittest.TestCase):
    def setUp(self):
        self.efficiency = BoilerEfficiency()
        self.inputs = {
            "d": Decimal("1000000"),
            "hgq": Decimal("3400"),
            "dzr": Decimal("800000"),
            "hzr": Decimal("3200"),
            "dml": Decimal("50000"),
            "hml": Decimal("500"),
            "dgs": Decimal("900000"),
            "hgs": Decimal("800"),
            "dlzr": Decimal("800000"),
            "hlzr": Decimal("2900"),
            "dgj": Decimal("100000"),
            "hgj": Decimal("500"),
            "dzj": Decimal("50000"),
            "hzj": Decimal("500"),
            "dqt": Decimal("20000"),
            "hqt": Decimal("800"),
            "b": Decimal("300000"),
            "qnet_ar": Decimal("20000"),
        }

    def load_inputs(self):
        for name, value in self.inputs.items():
            setattr(self.efficiency, name, value)

    def test_intermediate_heat_calculations(self):
        self.load_inputs()

        self.assertEqual(self.efficiency.calculate_main_steam_heat(), Decimal("3400000000"))
        self.assertEqual(self.efficiency.calculate_reheat_out_heat(), Decimal("2560000000"))
        self.assertEqual(self.efficiency.calculate_visible_leak_heat(), Decimal("25000000"))
        self.assertEqual(self.efficiency.calculate_feedwater_heat(), Decimal("720000000"))
        self.assertEqual(self.efficiency.calculate_cold_reheat_heat(), Decimal("2320000000"))
        self.assertEqual(self.efficiency.calculate_output_heat(), Decimal("2886000000"))

    def test_output_heat_per_kg(self):
        self.load_inputs()

        self.assertEqual(
            self.efficiency.calculate_output_heat_per_kg(),
            Decimal("9620"),
        )

    def test_efficiency_percent(self):
        self.load_inputs()

        self.assertEqual(
            self.efficiency.calculate_efficiency_percent(),
            Decimal("48.1000"),
        )

    def test_public_calculate_is_ok(self):
        result = self.efficiency.calculate(self.inputs)

        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("48.1000"))
        self.assertEqual(result.unit, "%")

    def test_zero_fuel_consumption(self):
        inputs = dict(self.inputs)
        inputs["b"] = Decimal("0")

        result = self.efficiency.calculate(inputs)

        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        self.assertEqual(result.issues[0].category, ErrorCategory.ZERO_DENOMINATOR)

    def test_zero_output_heat_per_kg_does_not_raise(self):
        self.load_inputs()
        self.efficiency.b = Decimal("0")

        result = self.efficiency.calculate_output_heat_per_kg()

        self.assertTrue(result.is_nan())

    def test_negative_fuel_consumption(self):
        inputs = dict(self.inputs)
        inputs["b"] = Decimal("-1")

        result = self.efficiency.calculate(inputs)

        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        self.assertEqual(result.issues[0].category, ErrorCategory.NEGATIVE_VALUE)


if __name__ == "__main__":
    unittest.main()
