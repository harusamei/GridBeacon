"""指标 3.3～3.10 燃料指标测试。"""

import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.fuel import (
    Inventory,
    Weighing1,
    Weighing2,
    Weighing3,
    TransportLoss,
    GainQuantityAnd1,
    GainQuantityAnd2,
    LossQuantityAnd1,
    LossQuantityAnd2,
    CoalYardStorageLoss,
    InventoryCheck,
    InventoryCheckGainLoss,
)
from gridbeacon.core.models import ErrorCategory, ResultStatus


class FuelIndicators3310Test(unittest.TestCase):
    def test_inventory_formula_4(self):
        indicator = Inventory()
        inputs = {
            "Bsr": Decimal("1000"), "Bhy": Decimal("800"), "Bys": Decimal("10"),
            "Bcs": Decimal("5"), "Btc": Decimal("20"), "Bqc": Decimal("100"),
        }
        result = indicator.calculate(inputs)
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("265"))

    def test_weighing_formulas_5_to_7(self):
        quantity = Weighing1().calculate({"Bgh": Decimal("100"), "Bjc": Decimal("50")})
        weighing_rate = Weighing2().calculate({"Bgh": Decimal("100"), "Bjc": Decimal("50"), "Bsr": Decimal("1000")})
        over_weight_rate = Weighing3().calculate({"Bgh": Decimal("100"), "Bsr": Decimal("1000")})
        self.assertEqual(quantity.status, ResultStatus.OK)
        self.assertEqual(quantity.value, Decimal("150"))
        self.assertEqual(weighing_rate.status, ResultStatus.OK)
        self.assertEqual(weighing_rate.value, Decimal("15"))
        self.assertEqual(over_weight_rate.status, ResultStatus.OK)
        self.assertEqual(over_weight_rate.value, Decimal("10"))

    def test_transport_loss_formula_8(self):
        indicator = TransportLoss()
        result = indicator.calculate({"Bys": Decimal("10"), "Bhp": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("1"))

    def test_gain_quantity_and_formula_9_to_10(self):
        quantity = GainQuantityAnd1().calculate({"Bjj": Decimal("150"), "Bhp": Decimal("100")})
        rate = GainQuantityAnd2().calculate({"Bjj": Decimal("150"), "Bhp": Decimal("100")})
        self.assertEqual(quantity.status, ResultStatus.OK)
        self.assertEqual(quantity.value, Decimal("50"))
        self.assertEqual(rate.status, ResultStatus.OK)
        self.assertEqual(rate.value, Decimal("33.33333333333333333333333333"))

    def test_loss_quantity_and_formula_11_to_12(self):
        quantity = LossQuantityAnd1().calculate({"Bjj": Decimal("95"), "Bhp": Decimal("100"), "Lys": Decimal("10")})
        rate = LossQuantityAnd2().calculate({"Bjj": Decimal("95"), "Bhp": Decimal("100"), "Lys": Decimal("10")})
        self.assertEqual(quantity.status, ResultStatus.OK)
        self.assertEqual(quantity.value, Decimal("5"))
        self.assertEqual(rate.status, ResultStatus.OK)
        self.assertEqual(rate.value, Decimal("5.263157894736842105263157895"))

    def test_coal_yard_storage_loss_formula_13(self):
        indicator = CoalYardStorageLoss()
        result = indicator.calculate({"Bcs": Decimal("5"), "Bkc": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("0.5"))

    def test_inventory_check_returns_bpd(self):
        indicator = InventoryCheck()
        result = indicator.calculate({"Bpd": Decimal("900")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("900"))

    def test_inventory_check_gain_loss_formula_14(self):
        indicator = InventoryCheckGainLoss()
        result = indicator.calculate({"Bpd": Decimal("950"), "Bkc": Decimal("900")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("50"))

    def test_zero_denominator_transport_loss(self):
        indicator = TransportLoss()
        result = indicator.calculate({"Bys": Decimal("10"), "Bhp": Decimal("0")})
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        self.assertEqual(result.issues[0].category, ErrorCategory.ZERO_DENOMINATOR)

    def test_negative_inventory_input(self):
        indicator = Inventory()
        result = indicator.calculate({
            "Bsr": Decimal("1000"), "Bhy": Decimal("-1"), "Bys": Decimal("10"),
            "Bcs": Decimal("5"), "Btc": Decimal("20"), "Bqc": Decimal("100"),
        })
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        self.assertEqual(result.issues[0].category, ErrorCategory.NEGATIVE_VALUE)

    def test_missing_required_input(self):
        result = Inventory().calculate({})
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        self.assertTrue(result.issues)


if __name__ == "__main__":
    unittest.main()
