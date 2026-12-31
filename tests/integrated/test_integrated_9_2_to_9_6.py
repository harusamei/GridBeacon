import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.integrated import (
    PlantEfficiency,
    PositiveStandardCoalQuantity,
    ReverseStandardCoalQuantity,
    GenerationCoalConsumptionA,
    GenerationCoalConsumptionB,
    LoadFactor,
    PureCondensingAuxRate,
    HeatAuxRate,
    GenerationAuxRate,
    ComprehensiveAuxRate,
    PipeEfficiency,
    HeatingCoalConsumption,
    SupplyCoalConsumption,
    ComprehensiveSupplyCoalA,
    ComprehensiveSupplyCoalB,
)


class IntegratedIndicators92To96Test(unittest.TestCase):
    def test_plant_efficiency_formula_136(self):
        result = PlantEfficiency().calculate({
            "eta_g": Decimal("90"),
            "eta_q": Decimal("40"),
            "eta_gd": Decimal("98"),
            "alpha": Decimal("50"),
        })
        self.assertEqual(result.value, Decimal("61.7400"))

    def test_standard_coal_quantity_formula_137(self):
        result = PositiveStandardCoalQuantity().calculate({
            "Bh": Decimal("120"),
            "Bkc": Decimal("20"),
        })
        self.assertEqual(result.value, Decimal("100"))

    def test_reverse_standard_coal_quantity_formula_138(self):
        result = ReverseStandardCoalQuantity().calculate({
            "sum_Q1": Decimal("29271"),
            "eta_g": Decimal("100"),
        })
        self.assertEqual(result.value, Decimal("1000"))

    def test_generation_coal_quantity_formula_139(self):
        result = GenerationCoalConsumptionA().calculate({
            "Bb": Decimal("123"),
            "Wf": Decimal("1000000"),
            "alpha": Decimal("0"),
        })
        self.assertEqual(result.value, Decimal("123"))

    def test_generation_coal_efficiency_formula_140(self):
        result = GenerationCoalConsumptionB().calculate({
            "eta_c": Decimal("40"),
        })
        self.assertEqual(result.value, Decimal("307.4715588808035256738751665"))

    def test_load_factor_formula_144(self):
        result = LoadFactor().calculate({
            "Ppj": Decimal("600"),
            "Pe": Decimal("1000"),
        })
        self.assertEqual(result.value, Decimal("0.6"))

    def test_pure_condensing_aux_rate_formula_129(self):
        result = PureCondensingAuxRate().calculate({
            "Wf": Decimal("1000"),
            "Wcy": Decimal("50"),
            "Wh": Decimal("60"),
            "Wkc": Decimal("10"),
        })
        self.assertEqual(result.value, Decimal("5"))
        self.assertEqual(result.unit, "%")

    def test_heat_aux_power_and_rate_formula_131_130(self):
        indicator = HeatAuxRate()
        indicator.alpha = Decimal("50")
        indicator.Wcy = Decimal("1000")
        indicator.Wcf = Decimal("300")
        indicator.Wcr = Decimal("200")
        indicator.Qgr = Decimal("100")

        self.assertEqual(indicator.calculate_heat_aux_power(), Decimal("450"))
        result = indicator.calculate({
            "alpha": Decimal("50"),
            "Wcy": Decimal("1000"),
            "Wcf": Decimal("300"),
            "Wcr": Decimal("200"),
            "Qgr": Decimal("100"),
        })
        self.assertEqual(result.value, Decimal("1.62"))

    def test_generation_aux_power_and_rate_formula_133_132(self):
        indicator = GenerationAuxRate()
        indicator.Wcy = Decimal("1000")
        indicator.Wkc = Decimal("100")
        indicator.Wr = Decimal("450")
        indicator.Wf = Decimal("10000")

        self.assertEqual(indicator.calculate_generation_aux_power(), Decimal("450"))
        result = indicator.calculate({
            "Wcy": Decimal("1000"),
            "Wkc": Decimal("100"),
            "Wr": Decimal("450"),
            "Wf": Decimal("10000"),
        })
        self.assertEqual(result.value, Decimal("4.5"))

    def test_comprehensive_aux_rate_formula_134(self):
        result = ComprehensiveAuxRate().calculate({
            "Wf": Decimal("1000"),
            "Wwg": Decimal("10"),
            "Wgk": Decimal("900"),
        })
        self.assertEqual(result.value, Decimal("11"))
        self.assertEqual(result.unit, "%")

    def test_pipe_efficiency_formula_135(self):
        result = PipeEfficiency().calculate({
            "Qq": Decimal("900"),
            "Qg": Decimal("1000"),
        })
        self.assertEqual(result.value, Decimal("90"))
        self.assertEqual(result.unit, "%")

    def test_heating_coal_consumption_formula_141(self):
        indicator = HeatingCoalConsumption()
        indicator.Bb = Decimal("100")
        indicator.alpha = Decimal("50")
        indicator.Qr = Decimal("1000")

        self.assertEqual(indicator.calculate_heating_coal_consumption(), Decimal("50"))
        result = indicator.calculate({
            "Bb": Decimal("100"),
            "alpha": Decimal("50"),
            "Qr": Decimal("1000"),
        })
        self.assertEqual(result.value, Decimal("50"))
        self.assertEqual(result.unit, "g/GJ")

    def test_supply_coal_consumption_formula_142(self):
        result = SupplyCoalConsumption().calculate({
            "bf": Decimal("300"),
            "Lfcy": Decimal("5"),
        })
        self.assertEqual(result.value, Decimal("315.7894736842105263157894737"))
        self.assertEqual(result.unit, "g/(kW·h)")

    def test_comprehensive_supply_coal_formula_143_a(self):
        result = ComprehensiveSupplyCoalA().calculate({
            "Bb": Decimal("100"),
            "Wgk": Decimal("900"),
            "Wwg": Decimal("10"),
        })
        self.assertEqual(result.value, Decimal("112359.5505617977528089887640"))
        self.assertEqual(result.unit, "g/(kW·h)")

    def test_comprehensive_supply_coal_formula_143_b(self):
        result = ComprehensiveSupplyCoalB().calculate({
            "bf": Decimal("300"),
            "Lzh": Decimal("20"),
            "alpha": Decimal("25"),
        })
        self.assertEqual(result.value, Decimal("500"))
        self.assertEqual(result.unit, "g/(kW·h)")


if __name__ == "__main__":
    unittest.main()
