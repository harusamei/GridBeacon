"""燃料收入量指标测试示例。"""

import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.fuel.income import Income
from gridbeacon.core.models import ErrorCategory, ResultStatus


class IncomeTest(unittest.TestCase):
    def test_income_calculation_initial_values(self):
        income = Income()

        result = income._calculate()

        self.assertEqual(result.value, Decimal("0"))
        self.assertEqual(result.unit, "t")
        self.assertEqual(result.status, ResultStatus.OK)

    def test_income_calculation_sum(self):
        income = Income()

        inputs = {
            "bdh": Decimal("10"),
            "bzj": Decimal("20"),
            "bdf": Decimal("30"),
            "bdl": Decimal("40"),
            "bsc": Decimal("50"),
            "bjw": Decimal("60"),
            "bqt": Decimal("70"),
        }

        for name, value in inputs.items():
            setattr(income, name, value)

        result = income._calculate()

        self.assertEqual(result.value, Decimal("280"))
        self.assertEqual(result.unit, "t")

    def test_income_public_calculate_is_invalid_for_missing_inputs(self):
        income = Income()

        result = income.calculate({})

        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)

    def test_income_public_calculate_with_all_inputs_is_ok(self):
        income = Income()
        result = income.calculate({
            "bdh": Decimal("10"),
            "bzj": Decimal("20"),
            "bdf": Decimal("30"),
            "bdl": Decimal("40"),
            "bsc": Decimal("50"),
            "bjw": Decimal("60"),
            "bqt": Decimal("70"),
        })

        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("280"))
        self.assertEqual(result.unit, "t")

    def test_income_validate_missing_required_inputs(self):
        income = Income()

        issues = income.validate_inputs({})

        self.assertEqual(len(issues), 7)
        self.assertIn("bdh", issues[0].message)

    def test_income_validate_negative_values(self):
        income = Income()

        inputs = {
            "bdh": Decimal("-10"),
            "bzj": Decimal("20"),
            "bdf": Decimal("30"),
            "bdl": Decimal("40"),
            "bsc": Decimal("50"),
            "bjw": Decimal("60"),
            "bqt": Decimal("70"),
        }

        issues = income.validate_inputs(inputs)

        self.assertEqual(len(issues), 1)
        self.assertIn("bdh", issues[0].message)
        self.assertEqual(issues[0].category, ErrorCategory.NEGATIVE_VALUE)


if __name__ == "__main__":
    unittest.main()
