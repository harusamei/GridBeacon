import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.other import (
    PlantMakeupRate,
    ProductionMakeupRate,
    GenerationMakeupRate,
    SteamWaterLossRate,
    AirCoolingMakeupRate,
    HeatMakeupRate,
    NonGenerationMakeupRate,
    NonProductionMakeupRate,
    FreshWaterConsumption,
    ReuseWaterRate,
    WaterSlagRatio,
    WaterSlagMass,
    ChemicalSelfUseWaterRate,
    PlantSelfUseQuantity,
)


class OtherIndicators10Test(unittest.TestCase):
    def test_plant_makeup_rate_formula_145(self):
        result = PlantMakeupRate().calculate({"Dqc": Decimal("100"), "Dzh": Decimal("1000")})
        self.assertEqual(result.value, Decimal("10"))

    def test_generation_makeup_rate_formula_147(self):
        result = GenerationMakeupRate().calculate({"Dfd": Decimal("20"), "Dzh": Decimal("1000")})
        self.assertEqual(result.value, Decimal("2"))

    def test_heat_makeup_rate_formula_151(self):
        result = HeatMakeupRate().calculate({"Dgr": Decimal("30"), "Dzh": Decimal("1000")})
        self.assertEqual(result.value, Decimal("3"))

    def test_fresh_water_consumption_formula_154(self):
        result = FreshWaterConsumption().calculate({"Gxs": Decimal("500"), "Wf": Decimal("100")})
        self.assertEqual(result.value, Decimal("5"))

    def test_reuse_water_rate_formula_155(self):
        result = ReuseWaterRate().calculate({"Dcf": Decimal("200"), "Dzs": Decimal("1000")})
        self.assertEqual(result.value, Decimal("20"))

    def test_water_slag_ratio_formula_156(self):
        result = WaterSlagRatio().calculate({"Gzls": Decimal("500"), "Gzl": Decimal("100")})
        self.assertEqual(result.value, Decimal("5"))

    def test_water_slag_mass_formula_157(self):
        result = WaterSlagMass().calculate({
            "Aar": Decimal("20"),
            "Brl": Decimal("100"),
            "Cbar": Decimal("10"),
        })
        self.assertEqual(result.value, Decimal("22"))
        self.assertEqual(result.unit, "t")

    def test_water_slag_ratio_with_computed_gzl(self):
        gzl = WaterSlagMass().calculate({
            "Aar": Decimal("20"),
            "Brl": Decimal("100"),
            "Cbar": Decimal("10"),
        }).value
        result = WaterSlagRatio().calculate({"Gzls": Decimal("110"), "Gzl": gzl})
        self.assertEqual(result.value, Decimal("5"))

    def test_water_compatibility_export(self):
        from gridbeacon.core.other.water import (
            PlantMakeupRate,
            GenerationMakeupRate,
            FreshWaterConsumption,
            ChemicalSelfUseWaterRate,
        )

        self.assertEqual(PlantMakeupRate.indicator_id, "other.plant_makeup_rate")
        self.assertEqual(GenerationMakeupRate.indicator_id, "other.generation_makeup_rate")
        self.assertEqual(FreshWaterConsumption.indicator_id, "other.fresh_water_consumption")
        self.assertEqual(ChemicalSelfUseWaterRate.indicator_id, "other.chemical_self_use_water_rate")

    def test_production_makeup_rate_formula_146(self):
        result = ProductionMakeupRate().calculate({
            "Lfd": Decimal("2"),
            "Lgr": Decimal("3"),
            "Lfg": Decimal("1"),
        })
        self.assertEqual(result.value, Decimal("6"))
        self.assertEqual(result.unit, "%")

    def test_steam_water_loss_quantity_and_rate_formula_149_148(self):
        indicator = SteamWaterLossRate()
        indicator.Dfd = Decimal("100")
        indicator.Dwq = Decimal("10")
        indicator.Dzy = Decimal("5")
        indicator.Dws = Decimal("5")
        indicator.Dch = Decimal("3")
        indicator.Dpw = Decimal("7")
        indicator.Dhs = Decimal("10")
        indicator.Dzh = Decimal("400")

        self.assertEqual(indicator.calculate_steam_water_loss_quantity(), Decimal("80"))
        result = indicator.calculate({
            "Dfd": Decimal("100"),
            "Dwq": Decimal("10"),
            "Dzy": Decimal("5"),
            "Dws": Decimal("5"),
            "Dch": Decimal("3"),
            "Dpw": Decimal("7"),
            "Dhs": Decimal("10"),
            "Dzh": Decimal("400"),
        })
        self.assertEqual(result.value, Decimal("20"))

    def test_air_cooling_makeup_rate_formula_150(self):
        result = AirCoolingMakeupRate().calculate({
            "Dkl": Decimal("10"),
            "Dzh": Decimal("1000"),
        })
        self.assertEqual(result.value, Decimal("1"))
        self.assertEqual(result.unit, "%")

    def test_plant_self_use_quantity_sum(self):
        result = PlantSelfUseQuantity().calculate({
            "Dzyq": Decimal("30"),
            "Dzyw": Decimal("20"),
        })
        self.assertEqual(result.value, Decimal("50"))
        self.assertEqual(result.unit, "t")

    def test_non_generation_makeup_rate_formula_152(self):
        result = NonGenerationMakeupRate().calculate({
            "Dfdq": Decimal("10"),
            "Dzh": Decimal("1000"),
        })
        self.assertEqual(result.value, Decimal("1"))
        self.assertEqual(result.unit, "%")

    def test_non_production_makeup_rate_formula_153(self):
        result = NonProductionMakeupRate().calculate({
            "Dscq": Decimal("10"),
            "Dzh": Decimal("1000"),
        })
        self.assertEqual(result.value, Decimal("1"))
        self.assertEqual(result.unit, "%")

    def test_chemical_self_use_water_rate_formula_158(self):
        result = ChemicalSelfUseWaterRate().calculate({
            "Dys": Decimal("1000"),
            "Dgj": Decimal("900"),
        })
        self.assertEqual(result.value, Decimal("10"))
        self.assertEqual(result.unit, "%")


if __name__ == "__main__":
    unittest.main()
