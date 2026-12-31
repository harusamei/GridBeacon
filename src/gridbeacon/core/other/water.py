"""兼容导出：10章补水与用水指标。"""

from .plant_makeup_rate import PlantMakeupRate
from .production_makeup_rate import ProductionMakeupRate
from .generation_makeup_rate import GenerationMakeupRate
from .steam_water_loss_rate import SteamWaterLossRate
from .air_cooling_makeup_rate import AirCoolingMakeupRate
from .plant_self_use_quantity import PlantSelfUseQuantity
from .heat_makeup_rate import HeatMakeupRate
from .non_generation_makeup_rate import NonGenerationMakeupRate
from .non_production_makeup_rate import NonProductionMakeupRate
from .fresh_water_consumption import FreshWaterConsumption
from .reuse_water_rate import ReuseWaterRate
from .water_slag_ratio import WaterSlagRatio
from .water_slag_mass import WaterSlagMass
from .chemical_self_use_water_rate import ChemicalSelfUseWaterRate

__all__ = [
    "PlantMakeupRate",
    "ProductionMakeupRate",
    "GenerationMakeupRate",
    "SteamWaterLossRate",
    "AirCoolingMakeupRate",
    "PlantSelfUseQuantity",
    "HeatMakeupRate",
    "NonGenerationMakeupRate",
    "NonProductionMakeupRate",
    "FreshWaterConsumption",
    "ReuseWaterRate",
    "WaterSlagRatio",
    "WaterSlagMass",
    "ChemicalSelfUseWaterRate",
]
