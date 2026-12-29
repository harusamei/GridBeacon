"""锅炉指标 4.1～4.16 基础指标测试。"""

import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.boiler import (
    MainSteamFlow,
    MainSteamPressure,
    MainSteamTemperature,
    ReheatPressure,
    ReheatTemperature,
    FeedwaterTemperature,
    SuperheaterAttemperatorFlow,
    ReheaterAttemperatorFlow,
    WindTemperature,
    FlueTemperature,
    BoilerOxygen,
    APHLeakage,
    FlyAshCarbon,
    CoalFineness,
    BlowdownRate1,
    BlowdownRate2,
    BlowdownRate3,
)
from gridbeacon.core.models import ResultStatus


class BoilerIndicatorsTest(unittest.TestCase):
    def test_direct_measurement_indicators(self):
        cases = (
            (MainSteamFlow(), {"d": Decimal("1000")}, Decimal("1000"), "%"),
            (MainSteamPressure(), {"pgq": Decimal("16.7")}, Decimal("16.7"), "MPa"),
            (MainSteamTemperature(), {"tgq": Decimal("541")}, Decimal("541"), "℃"),
            (ReheatPressure(), {"pzr": Decimal("3.5")}, Decimal("3.5"), "MPa"),
            (ReheatTemperature(), {"tzr": Decimal("541")}, Decimal("541"), "℃"),
            (FeedwaterTemperature(), {"tgs": Decimal("280")}, Decimal("280"), "℃"),
            (SuperheaterAttemperatorFlow(), {"dgj": Decimal("50")}, Decimal("50"), "kg/h"),
            (ReheaterAttemperatorFlow(), {"dzj": Decimal("30")}, Decimal("30"), "kg/h"),
            (WindTemperature(), {"tsf": Decimal("30")}, Decimal("30"), "℃"),
            (FlueTemperature(), {"tpy": Decimal("150")}, Decimal("150"), "℃"),
        )
        for indicator, inputs, expected, _ in cases:
            with self.subTest(indicator=indicator.indicator_id):
                result = indicator.calculate(inputs)
                self.assertEqual(result.status, ResultStatus.OK)
                self.assertEqual(result.value, expected)

    def test_boiler_oxygen(self):
        result = BoilerOxygen().calculate({"O2": Decimal("4.5")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("4.5"))
        self.assertEqual(result.unit, "%")

    def test_aph_leakage_formula_28(self):
        indicator = APHLeakage()
        result = indicator.calculate({"O2_rk": Decimal("3"), "O2_ck": Decimal("7")})
        self.assertEqual(result.status, ResultStatus.OK)
        alpha_entry = Decimal("21") / Decimal("18")
        alpha_exit = Decimal("21") / Decimal("14")
        expected = (alpha_exit - alpha_entry) / alpha_entry * Decimal("90")
        self.assertEqual(result.value, expected)
        self.assertEqual(indicator.calculate_excess_air(Decimal("3")), alpha_entry)
        self.assertEqual(indicator.calculate_excess_air(Decimal("7")), alpha_exit)

    def test_fly_ash_carbon(self):
        result = FlyAshCarbon().calculate({"Cfh": Decimal("2.5")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("2.5"))

    def test_coal_fineness_formula(self):
        indicator = CoalFineness()
        indicator.validate_inputs({"Bxm": Decimal("8"), "Bxz": Decimal("100")})
        self.assertEqual(indicator.calculate_coal_fineness(), Decimal("8"))
        result = indicator.calculate({"Bxm": Decimal("8"), "Bxz": Decimal("100")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("8"))

    def test_blowdown_rate_formula_48(self):
        indicator = BlowdownRate1()
        indicator.validate_inputs({"Dpw": Decimal("100"), "D": Decimal("10000")})
        self.assertEqual(indicator.calculate_blowdown_rate(), Decimal("1"))
        result = indicator.calculate({"Dpw": Decimal("100"), "D": Decimal("10000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("1"))

    def test_blowdown_rate_formula_49(self):
        indicator = BlowdownRate2()
        result = indicator.calculate({
            "Sgs": Decimal("1"),
            "Sb": Decimal("0"),
            "Spw": Decimal("101"),
        })
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("1"))

    def test_blowdown_rate_formula_50(self):
        indicator = BlowdownRate3()
        result = indicator.calculate({"Dbh": Decimal("1.5")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("1.5"))

    def test_missing_and_invalid_inputs(self):
        result = MainSteamFlow().calculate({})
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        result = CoalFineness().calculate({"Bxm": Decimal("101"), "Bxz": Decimal("100")})
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)


if __name__ == "__main__":
    unittest.main()
