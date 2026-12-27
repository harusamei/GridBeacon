import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.turbine import (
    MainSteamFlow, MainSteamPressure, MainSteamTemperature,
    ReheatPressure, ReheatTemperature, ReheatPressureLoss,
    FinalFeedwaterTemperature, FinalFeedwaterFlow,
    CondenserVacuum, ExhaustTemperature, VacuumSeal,
)


class TurbineIndicators611Test(unittest.TestCase):
    def test_main_steam_measurements(self):
        self.assertEqual(MainSteamFlow().calculate({"Dzq": (Decimal("100"), Decimal("150"))}).value, Decimal("250"))
        self.assertEqual(MainSteamPressure().calculate({"pzq": (Decimal("16"), Decimal("18"))}).value, Decimal("17"))
        self.assertEqual(MainSteamTemperature().calculate({"tzq": (Decimal("535"), Decimal("545"))}).value, Decimal("540"))

    def test_reheat_and_feedwater(self):
        self.assertEqual(ReheatPressure().calculate({"pzr": (Decimal("3.4"), Decimal("3.6"))}).value, Decimal("3.5"))
        self.assertEqual(ReheatTemperature().calculate({"tzr": (Decimal("535"), Decimal("545"))}).value, Decimal("540"))
        self.assertEqual(ReheatPressureLoss().calculate({"plzr": Decimal("4"), "pzr": Decimal("3.6")}).value, Decimal("10"))
        self.assertEqual(FinalFeedwaterTemperature().calculate({"tgs": Decimal("290")}).value, Decimal("290"))
        self.assertEqual(FinalFeedwaterFlow().calculate({"Dgs": (Decimal("500"), Decimal("500"))}).value, Decimal("1000"))

    def test_vacuum_and_exhaust(self):
        self.assertEqual(CondenserVacuum().calculate({"pby": Decimal("5"), "pdq": Decimal("100")}).value, Decimal("95"))
        self.assertEqual(ExhaustTemperature().calculate({"tpx": (Decimal("35"), Decimal("37"))}).value, Decimal("36"))

    def test_vacuum_seal(self):
        result = VacuumSeal().calculate({"vacuum_drop": Decimal("1500"), "test_time": Decimal("5")})
        self.assertEqual(result.value, Decimal("300"))


if __name__ == "__main__":
    unittest.main()
