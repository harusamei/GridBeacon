"""锅炉热效率反平衡指标测试。"""

import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.boiler.efficiency2 import (
    BoilerEfficiencyReverse,
    FUEL_COEFFICIENT_MATRIX,
)
from gridbeacon.core.models import ErrorCategory, ResultStatus


class BoilerEfficiencyReverseTest(unittest.TestCase):
    def setUp(self):
        self.efficiency = BoilerEfficiencyReverse()
        self.inputs = {
            "qnet_ar": Decimal("20000"),
            "tpy": Decimal("150"),
            "tsf": Decimal("30"),
            "fuel_type": "无烟煤",
            "volatile_fraction_daf": Decimal("8"),
            "alpha_y": Decimal("1.2"),
            "Har": Decimal("2"),
            "Mar": Decimal("10"),
            "CO": Decimal("0.1"),
            "CH4": Decimal("0.1"),
            "H2": Decimal("0.1"),
            "CmHn": Decimal("0.1"),
            "BL": Decimal("100"),
            "Bsz": Decimal("1"),
            "Qnet_sz": Decimal("10000"),
            "Aar": Decimal("20"),
            "Clz": Decimal("5"),
            "Cfh": Decimal("5"),
            "q5": Decimal("0.3"),
        }

    def load_inputs(self):
        issues = self.efficiency.validate_inputs(self.inputs)
        self.assertEqual(issues, ())

    def assert_decimal_close(self, actual: Decimal, expected: Decimal, tolerance: Decimal = Decimal("0.0001")):
        self.assertFalse(actual.is_nan(), f"actual result is NaN, expected {expected}")
        self.assertLessEqual(abs(actual - expected), tolerance, f"{actual} != {expected}")

    def test_fuel_coefficient_matrix_contains_expected_rows(self):
        self.assertEqual(len(FUEL_COEFFICIENT_MATRIX), 6)
        self.assertEqual(FUEL_COEFFICIENT_MATRIX[0]["fuel_type"], "无烟煤")
        self.assertEqual(FUEL_COEFFICIENT_MATRIX[0]["K1"], Decimal("0.98"))
        self.assertEqual(FUEL_COEFFICIENT_MATRIX[0]["K2"], Decimal("0.2659"))
        self.assertEqual(self.efficiency.FUEL_TYPES.count("烟煤"), 1)

    def test_theoretical_dry_air_volume_formula_40(self):
        self.load_inputs()
        self.assert_decimal_close(
            self.efficiency.calculate_theoretical_dry_air_volume(),
            Decimal("5.3180"),
        )

    def test_theoretical_dry_flue_volume_formula_41(self):
        self.load_inputs()
        self.assert_decimal_close(
            self.efficiency.calculate_theoretical_dry_flue_volume(),
            Decimal("5.211640"),
        )

    def test_actual_and_water_vapor_volumes(self):
        self.load_inputs()
        self.assert_decimal_close(
            self.efficiency.calculate_actual_dry_flue_volume(),
            Decimal("6.275240"),
        )
        self.assert_decimal_close(
            self.efficiency.calculate_water_vapor_volume(),
            Decimal("0.449517469120"),
        )

    def test_flue_loss_formulas_35_to_38(self):
        self.load_inputs()
        self.assert_decimal_close(
            self.efficiency.calculate_flue_loss_percent(),
            Decimal("5.6031615470227200"),
            Decimal("0.00001"),
        )

    def test_combustible_gas_loss_formula_43(self):
        self.load_inputs()
        self.assert_decimal_close(
            self.efficiency.calculate_combustible_gas_loss_percent(),
            Decimal("3.08349286420000"),
            Decimal("0.00001"),
        )

    def test_solid_loss_formulas_44_to_46(self):
        self.load_inputs()
        self.assert_decimal_close(
            self.efficiency.calculate_average_ash_carbon_percent(),
            Decimal("5.263157894736842105263157894"),
            Decimal("0.0001"),
        )
        self.assert_decimal_close(
            self.efficiency.calculate_stone_coal_loss_percent(),
            Decimal("0.500"),
        )
        self.assert_decimal_close(
            self.efficiency.calculate_solid_loss_percent(),
            Decimal("2.275105263157894736842105263"),
            Decimal("0.0001"),
        )

    def test_oil_and_gas_solid_loss_are_zero(self):
        for fuel_type in ("燃油", "燃气"):
            inputs = dict(self.inputs, fuel_type=fuel_type)
            efficiency = BoilerEfficiencyReverse()
            self.assertEqual(efficiency.validate_inputs(inputs), ())
            self.assertEqual(efficiency.calculate_solid_loss_percent(), Decimal("0"))

    def test_ash_slag_and_radiation_loss(self):
        self.load_inputs()
        self.assert_decimal_close(
            self.efficiency.calculate_ash_slag_loss_percent(),
            Decimal("0.001710315789473684210526315790"),
            Decimal("0.0001"),
        )
        self.assertEqual(
            self.efficiency.calculate_radiation_loss_percent(),
            Decimal("0.3"),
        )

    def test_public_calculate_is_ok(self):
        result = self.efficiency.calculate(self.inputs)
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.unit, "%")
        self.assert_decimal_close(
            result.value,
            Decimal("88.73653000982991157894736842"),
            Decimal("0.0001"),
        )

    def test_missing_inputs_are_invalid(self):
        result = self.efficiency.calculate({})
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        self.assertTrue(result.issues)

    def test_negative_qnet_ar_is_invalid(self):
        inputs = dict(self.inputs, qnet_ar=Decimal("-1"))
        result = self.efficiency.calculate(inputs)
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        self.assertEqual(result.issues[0].category, ErrorCategory.NEGATIVE_VALUE)

    def test_zero_qnet_ar_is_zero_denominator(self):
        inputs = dict(self.inputs, qnet_ar=Decimal("0"))
        result = self.efficiency.calculate(inputs)
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        self.assertEqual(result.issues[0].category, ErrorCategory.ZERO_DENOMINATOR)

    def test_ash_ratio_must_sum_to_100(self):
        inputs = dict(self.inputs, lz_ratio=Decimal("20"), fh_ratio=Decimal("90"))
        result = self.efficiency.calculate(inputs)
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        self.assertTrue(any(issue.category == ErrorCategory.OUT_OF_RANGE for issue in result.issues))

    def test_oil_and_gas_public_calculate_is_pending(self):
        for fuel_type in ("燃油", "燃气"):
            inputs = dict(self.inputs, fuel_type=fuel_type)
            result = BoilerEfficiencyReverse().calculate(inputs)
            self.assertEqual(result.status, ResultStatus.PENDING_CONFIRMATION)

    def test_missing_intermediate_inputs_return_nan(self):
        efficiency = BoilerEfficiencyReverse()
        methods = (
            efficiency.calculate_theoretical_dry_air_volume,
            efficiency.calculate_theoretical_dry_flue_volume,
            efficiency.calculate_actual_dry_flue_volume,
            efficiency.calculate_water_vapor_volume,
            efficiency.calculate_flue_loss_percent,
            efficiency.calculate_combustible_gas_loss_percent,
            efficiency.calculate_average_ash_carbon_percent,
            efficiency.calculate_stone_coal_loss_percent,
            efficiency.calculate_solid_loss_percent,
            efficiency.calculate_ash_slag_loss_percent,
            efficiency.calculate_radiation_loss_percent,
            efficiency.calculate_boiler_efficiency,
        )
        for method in methods:
            with self.subTest(method=method.__name__):
                self.assertTrue(method().is_nan())


if __name__ == "__main__":
    unittest.main()
