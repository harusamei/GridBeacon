import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.turbine_aux import (
    CondPumpPowerRate,
    CircPumpPowerRate,
    CircWaterTempRise,
    CondenserTerminalDiff,
    CondensateSubcool,
    RubberBallAvailability,
    RubberBallRecovery,
)
from gridbeacon.core.models import ErrorCategory, ResultStatus


class TurbineAuxiliaryIndicatorsTest(unittest.TestCase):
    def test_condensate_pump_power_rate_formula_82(self):
        result = CondPumpPowerRate().calculate({"Wnb": Decimal("80"), "Wf": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("8"))

    def test_circulating_pump_power_rate_formula_90_91(self):
        result = CircPumpPowerRate().calculate({"Wxhb": Decimal("90"), "Wf": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("9"))

    def test_circulating_water_temperature_rise_formula_100(self):
        result = CircWaterTempRise().calculate({"txhc": Decimal("35"), "txhj": Decimal("25")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("10"))

    def test_condenser_terminal_difference_formula_101(self):
        result = CondenserTerminalDiff().calculate({"tbbh": Decimal("40"), "txhc": Decimal("35")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("5"))

    def test_condensate_subcooling_degree_formula_102(self):
        result = CondensateSubcool().calculate({"tbbh": Decimal("40"), "trj": Decimal("38")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("2"))

    def test_rubber_ball_cleaning_availability_formula_103(self):
        result = RubberBallAvailability().calculate({"Nzc": Decimal("90"), "Nyc": Decimal("100")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("90"))

    def test_rubber_ball_recovery_rate_formula_104(self):
        result = RubberBallRecovery().calculate({"Nsh": Decimal("95"), "Ntr": Decimal("100")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("95"))

    def test_zero_denominators_and_missing_inputs(self):
        cases = (
            (CondPumpPowerRate(), {"Wnb": Decimal("80"), "Wf": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (CircPumpPowerRate(), {"Wxhb": Decimal("90"), "Wf": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (RubberBallAvailability(), {"Nzc": Decimal("90"), "Nyc": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (RubberBallRecovery(), {"Nsh": Decimal("95"), "Ntr": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
        )
        for indicator, inputs, category in cases:
            with self.subTest(indicator=indicator.indicator_id):
                result = indicator.calculate(inputs)
                self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
                self.assertEqual(result.issues[0].category, category)

        result = CondPumpPowerRate().calculate({})
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        self.assertTrue(result.issues)


if __name__ == "__main__":
    unittest.main()
