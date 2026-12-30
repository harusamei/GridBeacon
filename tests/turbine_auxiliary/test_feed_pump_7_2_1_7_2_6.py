import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.turbine_aux.feed_pump import (
    FeedPumpHead,
    FeedPumpOutput,
    MotorFeedPumpUnit,
    MotorFeedPumpRateUnit,
    MotorFeedPumpRateHeader,
    TurbinePumpEfficiency,
    TurbinePumpSteam,
)
from gridbeacon.core.models import ErrorCategory, ResultStatus


class FeedPumpIndicatorsTest(unittest.TestCase):
    def test_feed_pump_head_formula_83(self):
        result = FeedPumpHead().calculate({
            "p1": Decimal("1000000"), "p2": Decimal("2000000"),
            "rho1": Decimal("1000"), "rho2": Decimal("1000"),
            "Z1": Decimal("0"), "Z2": Decimal("1"),
            "g": Decimal("9.80665"), "v1": Decimal("1"), "v2": Decimal("2"),
        })
        expected = (Decimal("2000") - Decimal("1000")) / Decimal("9.80665")
        expected += (Decimal("4") - Decimal("1")) / (Decimal("2") * Decimal("9.80665"))
        expected += Decimal("1")
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, expected)

    def test_feed_pump_output_formula_84(self):
        result = FeedPumpOutput().calculate({
            "Dck": Decimal("367.1"), "H": Decimal("1"),
            "Djc": Decimal("0"), "Hc": Decimal("0"),
        })
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("1"))

    def test_motor_feed_pump_unit_formula_85(self):
        result = MotorFeedPumpUnit().calculate({"Wdb": Decimal("100"), "Ddb": Decimal("10")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("10"))

    def test_motor_feed_pump_rate_unit_formula_86(self):
        result = MotorFeedPumpRateUnit().calculate({"Wdb": Decimal("100"), "Wf": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("10"))

    def test_motor_feed_pump_rate_header_formula_87(self):
        result = MotorFeedPumpRateHeader().calculate({"Wdb": Decimal("120"), "Wf": Decimal("1200")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("10"))

    def test_turbine_pump_efficiency_formula_88(self):
        result = TurbinePumpEfficiency().calculate({
            "Psc": Decimal("1000"), "hqb": Decimal("3000"),
            "hqp": Decimal("2500"), "Dqb": Decimal("7200"),
        })
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("100"))

    def test_turbine_pump_steam_formula_89(self):
        result = TurbinePumpSteam().calculate({"Dqb": Decimal("7200"), "Psc": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("7.2"))

    def test_zero_denominators_and_negative_inputs(self):
        cases = (
            (FeedPumpHead(), {"p1": Decimal("0"), "p2": Decimal("0"), "rho1": Decimal("0"), "rho2": Decimal("1000"), "Z1": Decimal("0"), "Z2": Decimal("0"), "g": Decimal("9.80665"), "v1": Decimal("0"), "v2": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (MotorFeedPumpUnit(), {"Wdb": Decimal("100"), "Ddb": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (MotorFeedPumpRateUnit(), {"Wdb": Decimal("100"), "Wf": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (MotorFeedPumpRateHeader(), {"Wdb": Decimal("100"), "Wf": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (TurbinePumpEfficiency(), {"Psc": Decimal("1000"), "hqb": Decimal("2500"), "hqp": Decimal("2500"), "Dqb": Decimal("7200")}, ErrorCategory.ZERO_DENOMINATOR),
            (TurbinePumpSteam(), {"Dqb": Decimal("7200"), "Psc": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
        )
        for indicator, inputs, category in cases:
            with self.subTest(indicator=indicator.indicator_id):
                result = indicator.calculate(inputs)
                self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
                self.assertEqual(result.issues[0].category, category)


if __name__ == "__main__":
    unittest.main()
