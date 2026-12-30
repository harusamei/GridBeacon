import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.combined_cycle.hrsg import (
    HRSGFlow, HRSGPressure, HRSGTemp, HRSGReheatFlow, HRSGReheatPressure,
    HRSGReheatTemp, HRSGExhaustTemp, HRSGHotDiff, HRSGPinchedDiff,
    HRSGApproachDiff, HRSGPressureDrop, HRSGEfficiency, HRSGEfficiencyApprox,
)
from gridbeacon.core.combined_cycle.cc_turbine import (
    CCSteamFlow, CCSteamPressure, CCSteamTemp, CCReheatPressure, CCReheatTemp,
)
from gridbeacon.core.combined_cycle.combined import (
    CCPower, CCSteamGTPower, CCSteamPowerPct, CCAvailability,
    CCHeatRate, CCEfficiency, CCEfficiency2,
)
from gridbeacon.core.models import ErrorCategory, ResultStatus


class CombinedCycleSectionsTest(unittest.TestCase):
    def test_hrsg_indicators(self):
        cases = (
            (HRSGFlow(), {"D": (Decimal("100"), Decimal("50"), Decimal("25"))}, Decimal("175")),
            (HRSGPressure(), {"P": (Decimal("10"), Decimal("5"), Decimal("2"))}, Decimal("5.666666666666666666666666667")),
            (HRSGTemp(), {"T": (Decimal("540"), Decimal("530"))}, Decimal("535")),
            (HRSGReheatFlow(), {"Dzr": Decimal("80")}, Decimal("80")),
            (HRSGReheatPressure(), {"pzr": Decimal("3")}, Decimal("3")),
            (HRSGReheatTemp(), {"tzr": Decimal("540")}, Decimal("540")),
            (HRSGExhaustTemp(), {"tyc": Decimal("90")}, Decimal("90")),
            (HRSGHotDiff(), {"tyr": Decimal("600"), "tzz": Decimal("540")}, Decimal("60")),
            (HRSGPinchedDiff(), {"tyz": (Decimal("200"), Decimal("190")), "tlbh": (Decimal("180"), Decimal("165"))}, Decimal("20")),
            (HRSGApproachDiff(), {"tsc": Decimal("250"), "tsat": Decimal("260")}, Decimal("10")),
            (HRSGPressureDrop(), {"pgt_in": Decimal("105"), "pgt_out": Decimal("100")}, Decimal("5")),
        )
        for indicator, inputs, expected in cases:
            with self.subTest(indicator=indicator.indicator_id):
                result = indicator.calculate(inputs)
                self.assertEqual(result.status, ResultStatus.OK)
                self.assertEqual(result.value, expected)

    def test_hrsg_efficiency_formula_115_116(self):
        result = HRSGEfficiency().calculate({
            "tyr": Decimal("600"), "tyc": Decimal("200"), "ta": Decimal("25"),
            "cpyr": Decimal("1.10"), "cpyc": Decimal("1.05"), "cpa": Decimal("1.01"), "beta": Decimal("0.98"),
        })
        expected = Decimal("0.98") * (
            Decimal("1.10") * Decimal("600") - Decimal("1.05") * Decimal("200")
        ) / (
            Decimal("1.10") * Decimal("600") - Decimal("1.01") * Decimal("25")
        ) * Decimal("100")
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertLess(abs(result.value - expected), Decimal("1e-25"))

    def test_hrsg_efficiency_approx_formula_116(self):
        result = HRSGEfficiencyApprox().calculate({
            "tyr": Decimal("600"), "tyc": Decimal("200"), "ta": Decimal("25"),
        })
        expected = (Decimal("600") - Decimal("200")) / (Decimal("600") - Decimal("25")) * Decimal("100")
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertLess(abs(result.value - expected), Decimal("1e-25"))

    def test_cc_turbine_indicators(self):
        cases = (
            (CCSteamFlow(), {"D": (Decimal("100"), Decimal("50"))}, Decimal("150")),
            (CCSteamPressure(), {"P": (Decimal("10"), Decimal("12"))}, Decimal("11")),
            (CCSteamTemp(), {"T": (Decimal("540"), Decimal("550"))}, Decimal("545")),
            (CCReheatPressure(), {"pzr": (Decimal("3"), Decimal("3.2"))}, Decimal("3.1")),
            (CCReheatTemp(), {"tzr": (Decimal("540"), Decimal("550"))}, Decimal("545")),
        )
        for indicator, inputs, expected in cases:
            with self.subTest(indicator=indicator.indicator_id):
                result = indicator.calculate(inputs)
                self.assertEqual(result.status, ResultStatus.OK)
                self.assertEqual(result.value, expected)

    def test_cc_overall_indicators(self):
        power = CCPower().calculate({"Prj": Decimal("200000"), "Pqj": Decimal("100")})
        steam_gt = CCSteamGTPower().calculate({"Pqj": Decimal("100000"), "Prj": Decimal("200000")})
        steam_pct = CCSteamPowerPct().calculate({"Pqj": Decimal("100000"), "Plh": Decimal("300000")})
        availability = CCAvailability().calculate({"Thr": Decimal("800"), "Tgt": Decimal("1000")})
        heat_rate = CCHeatRate().calculate({"Qlh": Decimal("1200000"), "Plh": Decimal("300000")})
        efficiency = CCEfficiency().calculate({
            "Plh": Decimal("300000"),
            "Gf": Decimal("100"),
            "Qnet": Decimal("40000"),
        })
        efficiency2 = CCEfficiency2().calculate({
            "eta_rj": Decimal("40"),
            "eta_yg": Decimal("80"),
            "eta_q": Decimal("45"),
        })
        self.assertEqual(power.value, Decimal("300000"))
        self.assertEqual(steam_gt.value, Decimal("50"))
        self.assertEqual(steam_pct.value, Decimal("33.33333333333333333333333333"))
        self.assertEqual(availability.value, Decimal("80"))
        self.assertEqual(heat_rate.value, Decimal("4"))
        self.assertEqual(efficiency.value, Decimal("27000"))
        self.assertEqual(efficiency2.value, Decimal("61.6"))

    def test_boundaries(self):
        cases = (
            (HRSGPressureDrop(), {"pgt_in": Decimal("100"), "pgt_out": Decimal("101")}, ErrorCategory.OUT_OF_RANGE),
            (HRSGEfficiencyApprox(), {"tyr": Decimal("100"), "tyc": Decimal("50"), "ta": Decimal("100")}, ErrorCategory.ZERO_DENOMINATOR),
            (CCSteamGTPower(), {"Pqj": Decimal("100"), "Prj": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (CCSteamPowerPct(), {"Pqj": Decimal("100"), "Plh": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (CCAvailability(), {"Thr": Decimal("800"), "Tgt": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (CCHeatRate(), {"Qlh": Decimal("100"), "Plh": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (CCEfficiency(), {"Plh": Decimal("300000"), "Gf": Decimal("0"), "Qnet": Decimal("40000")}, ErrorCategory.ZERO_DENOMINATOR),
            (CCEfficiency(), {"Plh": Decimal("300000"), "Gf": Decimal("100"), "Qnet": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (CCEfficiency2(), {"eta_rj": Decimal("40"), "eta_yg": Decimal("-1"), "eta_q": Decimal("45")}, ErrorCategory.NEGATIVE_VALUE),
        )
        for indicator, inputs, category in cases:
            with self.subTest(indicator=indicator.indicator_id):
                result = indicator.calculate(inputs)
                self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
                self.assertEqual(result.issues[0].category, category)


if __name__ == "__main__":
    unittest.main()
