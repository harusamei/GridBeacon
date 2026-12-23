"""燃料收入量指标测试示例。"""

import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.fuel.income import Income
from gridbeacon.core.models import DataQuality, ResultStatus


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
            "bdh_quantity": Decimal("10"),
            "bzj_quantity": Decimal("20"),
            "bdf_quantity": Decimal("30"),
            "bdl_quantity": Decimal("40"),
            "bsc_quantity": Decimal("50"),
            "bjw_quantity": Decimal("60"),
            "bqt_quantity": Decimal("70"),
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
            "bdh_quantity": Decimal("10"),
            "bzj_quantity": Decimal("20"),
            "bdf_quantity": Decimal("30"),
            "bdl_quantity": Decimal("40"),
            "bsc_quantity": Decimal("50"),
            "bjw_quantity": Decimal("60"),
            "bqt_quantity": Decimal("70"),
        })

        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("280"))
        self.assertEqual(result.unit, "t")

    def test_income_validate_missing_required_inputs(self):
        income = Income()
        
        data_quality, issues = income.validate_inputs({})

        self.assertEqual(data_quality, DataQuality.INVALID)
        self.assertEqual(len(issues), 1)
        self.assertIn("bdh_quantity", issues[0].message)


if __name__ == "__main__":
    unittest.main()
