"""燃料耗用量指标测试示例。"""

import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.fuel.consumption import Consumption
from gridbeacon.core.models import ErrorCategory, ResultStatus


class ConsumptionTest(unittest.TestCase):
    def test_consumption_calculation_initial_values(self):
        consumption = Consumption()

        result = consumption._calculate()

        self.assertEqual(result.value, Decimal("0"))
        self.assertEqual(result.unit, "t")
        self.assertEqual(result.status, ResultStatus.OK)

    def test_consumption_calculation_sum(self):
        consumption = Consumption()

        inputs = {
            "bfd": Decimal("100"),
            "bgr": Decimal("30"),
            "bfs": Decimal("20"),
            "bth": Decimal("10"),
        }

        for name, value in inputs.items():
            setattr(consumption, name, value)

        result = consumption._calculate()

        self.assertEqual(result.value, Decimal("160"))
        self.assertEqual(result.unit, "t")

    def test_consumption_public_calculate_is_invalid_for_missing_inputs(self):
        consumption = Consumption()

        result = consumption.calculate({})

        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)

    def test_consumption_public_calculate_with_all_inputs_is_ok(self):
        consumption = Consumption()

        result = consumption.calculate({
            "bfd": Decimal("100"),
            "bgr": Decimal("30"),
            "bfs": Decimal("20"),
            "bth": Decimal("10"),
        })

        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("160"))
        self.assertEqual(result.unit, "t")

    def test_consumption_validate_missing_required_inputs(self):
        consumption = Consumption()

        issues = consumption.validate_inputs({})

        self.assertEqual(len(issues), 4)
        self.assertIn("bfd", issues[0].message)

    def test_consumption_validate_negative_values(self):
        consumption = Consumption()

        issues = consumption.validate_inputs({
            "bfd": Decimal("-100"),
            "bgr": Decimal("30"),
            "bfs": Decimal("20"),
            "bth": Decimal("10"),
        })

        self.assertEqual(len(issues), 1)
        self.assertIn("bfd", issues[0].message)
        self.assertEqual(issues[0].category, ErrorCategory.NEGATIVE_VALUE)


if __name__ == "__main__":
    unittest.main()
