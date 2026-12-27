import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.combined_cycle.gas_turbine import (
    CompressorInTemp,
    CompressorInPressure,
    CompressorOutTemp,
    CompressorOutPressure,
    GTOutTemp,
    GTOutPressure,
    CompressionRatio,
    FuelFlow,
    FuelTemp,
    GTHeatRate,
    GTEfficiency,
    OilSystemUnit,
    OilSystemRate,
    GasBoostUnit,
    GasBoostRate,
)
from gridbeacon.core.models import ErrorCategory, ResultStatus


class GasTurbineIndicatorsTest(unittest.TestCase):
    def test_direct_measurement_indicators(self):
        cases = (
            (CompressorInTemp(), {"T1": Decimal("25")}, Decimal("25"), "℃"),
            (CompressorInPressure(), {"pyj": Decimal("101")}, Decimal("101"), "kPa"),
            (CompressorOutTemp(), {"T2": Decimal("400")}, Decimal("400"), "℃"),
            (CompressorOutPressure(), {"pyp": Decimal("1500")}, Decimal("1500"), "kPa"),
            (GTOutPressure(), {"prj": Decimal("110")}, Decimal("110"), "kPa"),
            (FuelTemp(), {"Tf": Decimal("30")}, Decimal("30"), "℃"),
        )
        for indicator, inputs, expected, unit in cases:
            with self.subTest(indicator=indicator.indicator_id):
                result = indicator.calculate(inputs)
                self.assertEqual(result.status, ResultStatus.OK)
                self.assertEqual(result.value, expected)
                self.assertEqual(result.unit, unit)

    def test_gt_out_temp_average(self):
        result = GTOutTemp().calculate({"Trj": (Decimal("500"), Decimal("510"), Decimal("520"), Decimal("530"))})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("515"))

    def test_fuel_flow_supports_scalar_and_tuple(self):
        scalar = FuelFlow().calculate({"Gf": Decimal("100")})
        combined = FuelFlow().calculate({"Gf": (Decimal("60"), Decimal("40"))})
        self.assertEqual(scalar.value, Decimal("100"))
        self.assertEqual(combined.value, Decimal("100"))

    def test_compression_ratio_formula_105(self):
        result = CompressionRatio().calculate({"pyp": Decimal("1500"), "pyj": Decimal("100")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("15"))

    def test_heat_rate_formula_106(self):
        result = GTHeatRate().calculate({"Gf": Decimal("100"), "Qnet": Decimal("40000"), "Prj": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("4000"))

    def test_efficiency_formula_107(self):
        result = GTEfficiency().calculate({"qrj": Decimal("4000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("90"))

    def test_oil_system_formulas_108_109(self):
        unit = OilSystemUnit().calculate({"Wyc": Decimal("80"), "Gy": Decimal("100")})
        rate = OilSystemRate().calculate({"Wyc": Decimal("80"), "Wf": Decimal("1000")})
        self.assertEqual(unit.status, ResultStatus.OK)
        self.assertEqual(unit.value, Decimal("0.8"))
        self.assertEqual(rate.status, ResultStatus.OK)
        self.assertEqual(rate.value, Decimal("8"))

    def test_gas_boost_formulas_110_111(self):
        unit = GasBoostUnit().calculate({"Wqz": Decimal("90"), "VL": Decimal("1000")})
        rate = GasBoostRate().calculate({"Wqz": Decimal("90"), "Wf": Decimal("1000")})
        self.assertEqual(unit.status, ResultStatus.OK)
        self.assertEqual(unit.value, Decimal("0.09"))
        self.assertEqual(rate.status, ResultStatus.OK)
        self.assertEqual(rate.value, Decimal("9"))

    def test_boundaries(self):
        cases = (
            (CompressionRatio(), {"pyp": Decimal("1500"), "pyj": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (GTHeatRate(), {"Gf": Decimal("100"), "Qnet": Decimal("40000"), "Prj": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (GTEfficiency(), {"qrj": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (OilSystemUnit(), {"Wyc": Decimal("80"), "Gy": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (OilSystemRate(), {"Wyc": Decimal("80"), "Wf": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (GasBoostUnit(), {"Wqz": Decimal("90"), "VL": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (GasBoostRate(), {"Wqz": Decimal("90"), "Wf": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
        )
        for indicator, inputs, category in cases:
            with self.subTest(indicator=indicator.indicator_id):
                result = indicator.calculate(inputs)
                self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
                self.assertEqual(result.issues[0].category, category)


if __name__ == "__main__":
    unittest.main()
