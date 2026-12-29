import sys
import unittest
from decimal import Decimal
from pathlib import Path

from gridbeacon.core.models import ResultStatus

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.turbine import (
    AverageLoad,
    ReheatHeatConsumption,
    NonReheatHeatConsumption,
    SteamRate,
    HeatRate,
    ThermalEfficiency,
)


def _base_heat_inputs() -> dict[str, object]:
    return {
        "is_reheat": True,
        "Dgs": Decimal("900"),
        "hgs": Decimal("1000"),
        "hzq": Decimal("3200"),
        "Dbl": Decimal("10"),
        "Dml": Decimal("5"),
        "Dsl": Decimal("0"),
        "Dgj": Decimal("0"),
        "hgj": Decimal("0"),
        "Dlzr": Decimal("880"),
        "hlzr": Decimal("2600"),
        "hzr": Decimal("3200"),
        "Dzj": Decimal("20"),
        "hzj": Decimal("3000"),
        "Dgl": Decimal("15"),
        "Dgn": Decimal("10"),
        "Dhe": Decimal("5"),
        "Dx": Decimal("3"),
        "Dzqt": Decimal("2"),
    }


class TurbineIndicators612Test(unittest.TestCase):
    def test_average_load_formula_74(self):
        result = AverageLoad().calculate({"Wf": Decimal("600000"), "h": Decimal("100")})
        self.assertEqual(result.value, Decimal("6000"))

    def test_steam_rate_formula_75(self):
        result = SteamRate().calculate({"DL": Decimal("180"), "Wf": Decimal("600000")})
        self.assertEqual(result.value, Decimal("0.3"))

    def test_heat_rate_formula_80(self):
        result = HeatRate().calculate({
            "Qsr": Decimal("2616000"),
            "Qgr": Decimal("120000"),
            "Pqj": Decimal("600"),
        })
        self.assertEqual(result.value, Decimal("4160"))

    def test_thermal_efficiency_formula_81(self):
        result = ThermalEfficiency().calculate({"q": Decimal("4160")})
        self.assertEqual(result.value, Decimal("86.53846153846153846153846154"))

    def test_average_load_boundary(self):
        result = AverageLoad().calculate({"Wf": Decimal("1"), "h": Decimal("0")})
        self.assertEqual(result.status.value, "无效输入")

    def test_heat_rate_boundary_qgr_not_gt_qsr(self):
        result = HeatRate().calculate({
            "Qsr": Decimal("2616000"),
            "Qgr": Decimal("3000000"),
            "Pqj": Decimal("600"),
        })
        self.assertEqual(result.status.value, "无效输入")

    def test_reheat_heat_consumption_formula_76_78_79(self):
        result = ReheatHeatConsumption().calculate(_base_heat_inputs())
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("2368000"))
        self.assertEqual(result.unit, "kJ/h")

    def test_reheat_heat_consumption_boundary(self):
        inputs = _base_heat_inputs()
        inputs["Dzqt"] = Decimal("1000")
        result = ReheatHeatConsumption().calculate(inputs)
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)

    def test_non_reheat_heat_consumption_formula_77_78(self):
        inputs = {
            "Dgs": Decimal("900"),
            "hgs": Decimal("1000"),
            "hzq": Decimal("3200"),
            "Dbl": Decimal("10"),
            "Dml": Decimal("5"),
            "Dsl": Decimal("0"),
            "Dgj": Decimal("0"),
            "hgj": Decimal("0"),
        }
        result = NonReheatHeatConsumption().calculate(inputs)
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("1932000"))
        self.assertEqual(result.unit, "kJ/h")

    def test_non_reheat_heat_consumption_boundary(self):
        inputs = {
            "Dgs": Decimal("900"),
            "hgs": Decimal("1000"),
            "hzq": Decimal("3200"),
            "Dbl": Decimal("1000"),
            "Dml": Decimal("5"),
            "Dsl": Decimal("0"),
        }
        result = NonReheatHeatConsumption().calculate(inputs)
        self.assertEqual(result.status, ResultStatus.INVALID_INPUT)


if __name__ == "__main__":
    unittest.main()
