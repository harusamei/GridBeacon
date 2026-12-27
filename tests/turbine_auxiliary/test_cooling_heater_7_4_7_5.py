import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.turbine_aux.cooling_tower import (
    AirCoolRate,
    MechTowerRate,
    CoolTempDrop,
    WetTowerRange,
)
from gridbeacon.core.turbine_aux.heater import (
    HeaterUpperDiff,
    HeaterLowerDiff,
    HeaterTempRise,
    HPHeaterAvailability,
)
from gridbeacon.core.models import ErrorCategory, ResultStatus


class CoolingAndHeaterIndicatorsTest(unittest.TestCase):
    def test_cooling_tower_indicators(self):
        air = AirCoolRate().calculate({"Wkl": Decimal("50"), "Wf": Decimal("1000")})
        mech = MechTowerRate().calculate({"Wjl": Decimal("30"), "Wf": Decimal("1000")})
        drop = CoolTempDrop().calculate({"ttj": Decimal("35"), "ttch": Decimal("25")})
        wet = WetTowerRange().calculate({"ttch": Decimal("28"), "twb": Decimal("24")})
        self.assertEqual((air.status, air.value), (ResultStatus.OK, Decimal("5")))
        self.assertEqual((mech.status, mech.value), (ResultStatus.OK, Decimal("3")))
        self.assertEqual((drop.status, drop.value), (ResultStatus.OK, Decimal("10")))
        self.assertEqual((wet.status, wet.value), (ResultStatus.OK, Decimal("4")))

    def test_heater_indicators(self):
        upper = HeaterUpperDiff().calculate({"tbh": Decimal("200"), "tcs": Decimal("180")})
        lower = HeaterLowerDiff().calculate({"tss": Decimal("170"), "tjs": Decimal("160")})
        rise = HeaterTempRise().calculate({"tcs": Decimal("180"), "tjs": Decimal("160")})
        avail = HPHeaterAvailability().calculate({"Nzc": Decimal("90"), "Nyc": Decimal("100")})
        self.assertEqual((upper.status, upper.value), (ResultStatus.OK, Decimal("20")))
        self.assertEqual((lower.status, lower.value), (ResultStatus.OK, Decimal("10")))
        self.assertEqual((rise.status, rise.value), (ResultStatus.OK, Decimal("20")))
        self.assertEqual((avail.status, avail.value), (ResultStatus.OK, Decimal("90")))

    def test_boundaries_and_missing_inputs(self):
        cases = (
            (AirCoolRate(), {"Wkl": Decimal("50"), "Wf": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (MechTowerRate(), {"Wjl": Decimal("30"), "Wf": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (HPHeaterAvailability(), {"Nzc": Decimal("90"), "Nyc": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
        )
        for indicator, inputs, category in cases:
            with self.subTest(indicator=indicator.indicator_id):
                result = indicator.calculate(inputs)
                self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
                self.assertEqual(result.issues[0].category, category)

        result = CoolTempDrop().calculate({})
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
        self.assertTrue(result.issues)


if __name__ == "__main__":
    unittest.main()
