"""Original-document locations for GridBeacon indicators.

Source references are independent of calculation classes and shared data models.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class SourceRef:
    """Location of an indicator in DL/T 904-2004."""

    chapter: str  # 章节编号, e.g. "3.1"
    formula: tuple[int, ...] | None = None  # 公式编号（可多个）


SOURCES = MappingProxyType(
    {
        # 3 Fuel
        "fuel.income": SourceRef("3.1", (1, 2)),
        "fuel.consumption": SourceRef("3.2", (3,)),
        "fuel.inventory": SourceRef("3.3", (4,)),
        "fuel.weighing_1": SourceRef("3.4", (5,)),
        "fuel.weighing_2": SourceRef("3.4", (6,)),
        "fuel.weighing_3": SourceRef("3.4", (7,)),
        "fuel.transport_loss": SourceRef("3.5", (8,)),
        "fuel.gain_quantity_and_1": SourceRef("3.6", (9,)),
        "fuel.gain_quantity_and_2": SourceRef("3.6", (10,)),
        "fuel.loss_quantity_and_1": SourceRef("3.7", (11,)),
        "fuel.loss_quantity_and_2": SourceRef("3.7", (12,)),
        "fuel.coal_yard_storage_loss": SourceRef("3.8", (13,)),
        "fuel.inventory_check": SourceRef("3.9", None),
        "fuel.inventory_check_gain_loss": SourceRef("3.10", (14,)),
        "fuel.quality_check": SourceRef("3.11", (15,)),
        "fuel.quality_mismatch": SourceRef("3.12", (16,)),
        "fuel.quality_acceptance": SourceRef("3.13", (17,)),
        "fuel.blend_acceptance": SourceRef("3.14", (18,)),
        "fuel.tonnage_claim": SourceRef("3.15", (19,)),
        "fuel.card_claim": SourceRef("3.16", (20,)),
        "fuel.incoming_unit_price": SourceRef("3.17", (21,)),
        "fuel.incoming_heat_diff": SourceRef("3.18", (22,)),
        "fuel.incoming_moisture_diff": SourceRef("3.19", (23,)),
        "fuel.transport_consumption_1": SourceRef("3.20", (24,)),
        "fuel.transport_consumption_2": SourceRef("3.20", (25,)),
        "fuel.sampling_utilization": SourceRef("3.21", (26,)),
        "fuel.scale_acceptance": SourceRef("3.22", (27,)),

        # 4 Boiler
        "boiler.main_steam_flow": SourceRef("4.1", None),
        "boiler.main_steam_pressure": SourceRef("4.2", None),
        "boiler.main_steam_temperature": SourceRef("4.3", None),
        "boiler.reheat_pressure": SourceRef("4.4", None),
        "boiler.reheat_temperature": SourceRef("4.5", None),
        "boiler.feedwater_temperature": SourceRef("4.6", None),
        "boiler.superheater_attemperator_flow": SourceRef("4.7", None),
        "boiler.reheater_attemperator_flow": SourceRef("4.8", None),
        "boiler.wind_temperature": SourceRef("4.9", None),
        "boiler.flue_temperature": SourceRef("4.10", None),
        "boiler.oxygen": SourceRef("4.11", None),
        "boiler.aph_leakage": SourceRef("4.12", (28,)),
        "boiler.fly_ash_carbon": SourceRef("4.13", None),
        "boiler.coal_fineness": SourceRef("4.14", None),
        "boiler.efficiency1": SourceRef("4.15.1", (29, 30, 31, 32, 33)),
        "boiler.efficiency2": SourceRef("4.15.2.1", (34,)),
        "boiler.exhaust_heat_loss": SourceRef("4.15.2.2", (35, 36, 37, 38, 39, 40, 41, 42)),
        "boiler.combustible_gas_heat_loss": SourceRef("4.15.2.3", (43,)),
        "boiler.solid_incomplete_combustion_loss": SourceRef("4.15.2.4", (44, 45, 46)),
        "boiler.radiation_heat_loss": SourceRef("4.15.2.5", None),
        "boiler.ash_slag_physical_heat_loss": SourceRef("4.15.2.6", (47,)),
        "boiler.blowdown_rate1": SourceRef("4.16", (48,)),
        "boiler.blowdown_rate2": SourceRef("4.16", (49,)),
        "boiler.blowdown_rate3": SourceRef("4.16", (50,)),

        # 5 Boiler auxiliary
        "boiler_aux.ind_fan_1": SourceRef("5.1", (51,)),
        "boiler_aux.ind_fan_2": SourceRef("5.1", (52,)),
        "boiler_aux.sf_fan_1": SourceRef("5.2", (53,)),
        "boiler_aux.sf_fan_2": SourceRef("5.2", (54,)),
        "boiler_aux.pf_fan_1": SourceRef("5.3", (55,)),
        "boiler_aux.pf_fan_2": SourceRef("5.3", (56,)),
        "boiler_aux.mf_fan_1": SourceRef("5.4", (57,)),
        "boiler_aux.mf_fan_2": SourceRef("5.4", (58,)),
        "boiler_aux.mm_1": SourceRef("5.5", (59,)),
        "boiler_aux.mm_2": SourceRef("5.5", (60,)),
        "boiler_aux.gm_1": SourceRef("5.6", (61,)),
        "boiler_aux.gm_2": SourceRef("5.6", (62,)),
        "boiler_aux.zf_1": SourceRef("5.7", (63,)),
        "boiler_aux.zf_2": SourceRef("5.7", (64,)),
        "boiler_aux.lx_1": SourceRef("5.8", (65,)),
        "boiler_aux.lx_2": SourceRef("5.8", (66,)),
        "boiler_aux.ch_1": SourceRef("5.9", (67,)),
        "boiler_aux.ch_2": SourceRef("5.9", (68,)),
        "boiler_aux.tl": SourceRef("5.10", (69,)),
        "boiler_aux.sootblower": SourceRef("5.11", (70,)),

        # 6 Turbine
        "turbine.main_steam_flow": SourceRef("6.1", None),
        "turbine.main_steam_pressure": SourceRef("6.2", None),
        "turbine.main_steam_temperature": SourceRef("6.3", None),
        "turbine.reheat_pressure": SourceRef("6.4", None),
        "turbine.reheat_temperature": SourceRef("6.5", None),
        "turbine.reheat_pressure_loss": SourceRef("6.6", (71,)),
        "turbine.final_feedwater_temp": SourceRef("6.7", None),
        "turbine.final_feedwater_flow": SourceRef("6.8", None),
        "turbine.condenser_vacuum": SourceRef("6.9", (72,)),
        "turbine.exhaust_temperature": SourceRef("6.10", None),
        "turbine.vacuum_seal": SourceRef("6.11", (73,)),
        "turbine.average_load": SourceRef("6.12.1", (74,)),
        "turbine.steam_rate": SourceRef("6.12.2", (75,)),
        "turbine.reheat_heat_consumption": SourceRef("6.12.3", (76, 78, 79)),
        "turbine.non_reheat_heat_consumption": SourceRef("6.12.3", (77, 78)),
        "turbine.heat_rate": SourceRef("6.12.4", (80,)),
        "turbine.thermal_efficiency": SourceRef("6.12.5", (81,)),

        # 7 Turbine auxiliary
        "turbine_aux.cond_pump": SourceRef("7.1", (82,)),
        "turbine_aux.circ_pump": SourceRef("7.3", (90, 91)),
        "turbine_aux.circ_temp_rise": SourceRef("7.6", (100,)),
        "turbine_aux.condenser_diff": SourceRef("7.7", (101,)),
        "turbine_aux.condensate_subcool": SourceRef("7.8", (102,)),
        "turbine_aux.rb_availability": SourceRef("7.9", (103,)),
        "turbine_aux.rb_recovery": SourceRef("7.10", (104,)),
        "turbine_aux.fp_head": SourceRef("7.2.1", (83,)),
        "turbine_aux.fp_output": SourceRef("7.2.2", (84,)),
        "turbine_aux.motor_fp_unit": SourceRef("7.2.3", (85,)),
        "turbine_aux.motor_fp_rate_unit": SourceRef("7.2.4", (86,)),
        "turbine_aux.motor_fp_rate_header": SourceRef("7.2.4", (87,)),
        "turbine_aux.turbine_pump_eff": SourceRef("7.2.5", (88,)),
        "turbine_aux.turbine_pump_steam": SourceRef("7.2.6", (89,)),
        "turbine_aux.air_cool_rate": SourceRef("7.4.1", (92,)),
        "turbine_aux.mech_tower_rate": SourceRef("7.4.2", (93,)),
        "turbine_aux.cool_temp_drop": SourceRef("7.4.3", (94,)),
        "turbine_aux.wet_tower_range": SourceRef("7.4.4", (95,)),
        "turbine_aux.heater_upper_diff": SourceRef("7.5.1", (96,)),
        "turbine_aux.heater_lower_diff": SourceRef("7.5.2", (97,)),
        "turbine_aux.heater_temp_rise": SourceRef("7.5.3", (98,)),
        "turbine_aux.hp_heater_avail": SourceRef("7.5.4", (99,)),

        # 8 Combined Cycle Gas Turbine
        "combined_cycle.ci_temp": SourceRef("8.1.1", None),
        "combined_cycle.ci_pressure": SourceRef("8.1.2", None),
        "combined_cycle.co_temp": SourceRef("8.1.3", None),
        "combined_cycle.co_pressure": SourceRef("8.1.4", None),
        "combined_cycle.gt_out_temp": SourceRef("8.1.5", None),
        "combined_cycle.gt_out_pressure": SourceRef("8.1.6", None),
        "combined_cycle.compression_ratio": SourceRef("8.1.7", (105,)),
        "combined_cycle.fuel_flow": SourceRef("8.1.8", None),
        "combined_cycle.fuel_temp": SourceRef("8.1.9", None),
        "combined_cycle.gt_heat_rate": SourceRef("8.1.10", (106,)),
        "combined_cycle.gt_efficiency": SourceRef("8.1.11", (107,)),
        "combined_cycle.oil_system1": SourceRef("8.1.12", (108,)),
        "combined_cycle.oil_system2": SourceRef("8.1.12", (109,)),
        "combined_cycle.gas_boost1": SourceRef("8.1.13", (110,)),
        "combined_cycle.gas_boost2": SourceRef("8.1.13", (111,)),
        "combined_cycle.hrsg_flow": SourceRef("8.2.1", None),
        "combined_cycle.hrsg_pressure": SourceRef("8.2.2", None),
        "combined_cycle.hrsg_temp": SourceRef("8.2.3", None),
        "combined_cycle.hrsg_reheat_flow": SourceRef("8.2.4", None),
        "combined_cycle.hrsg_reheat_pressure": SourceRef("8.2.5", None),
        "combined_cycle.hrsg_reheat_temp": SourceRef("8.2.6", None),
        "combined_cycle.hrsg_exhaust_temp": SourceRef("8.2.7", None),
        "combined_cycle.hrsg_hot_diff": SourceRef("8.2.8", (112,)),
        "combined_cycle.hrsg_pinched_diff": SourceRef("8.2.9", (113,)),
        "combined_cycle.hrsg_approach_diff": SourceRef("8.2.10", (114,)),
        "combined_cycle.hrsg_pressure_drop": SourceRef("8.2.11", None),
        "combined_cycle.hrsg_efficiency": SourceRef("8.2.12", (115,)),
        "combined_cycle.hrsg_efficiency_approx": SourceRef("8.2.12", (116,)),
        "combined_cycle.cc_stm_flow": SourceRef("8.3.1", None),
        "combined_cycle.cc_stm_pressure": SourceRef("8.3.2", None),
        "combined_cycle.cc_stm_temp": SourceRef("8.3.3", None),
        "combined_cycle.cc_reheat_pressure": SourceRef("8.3.4", None),
        "combined_cycle.cc_reheat_temp": SourceRef("8.3.5", None),
        "combined_cycle.cc_power": SourceRef("8.4.1", (117,)),
        "combined_cycle.cc_stm_gt_power": SourceRef("8.4.2", (118,)),
        "combined_cycle.cc_stm_power_pct": SourceRef("8.4.3", (119,)),
        "combined_cycle.cc_availability": SourceRef("8.4.4", (120,)),
        "combined_cycle.cc_heat_rate": SourceRef("8.4.5", (121,)),
        "combined_cycle.cc_efficiency": SourceRef("8.4.6", (122,)),
        "combined_cycle.cc_efficiency2": SourceRef("8.4.6", (123,)),

        # 9 Integrated

        "integrated.heat_ratio": SourceRef("9.1.2", (127,)),
        "integrated.heat_power_ratio": SourceRef("9.1.3", (128,)),
        "integrated.heating_quantity": SourceRef("9.1.1", (124,)),
        "integrated.heating_quantity_a": SourceRef("9.1.1", (125,)),
        "integrated.heating_quantity_b": SourceRef("9.1.1", (126,)),
        "integrated.pure_aux_rate": SourceRef("9.2.1", (129,)),
        "integrated.heat_aux_rate": SourceRef("9.2.2.1", (130, 131)),
        "integrated.generation_aux_rate": SourceRef("9.2.2.2", (132, 133)),
        "integrated.comprehensive_aux_rate": SourceRef("9.2.3", (134,)),
        "integrated.pipe_efficiency": SourceRef("9.3.1", (135,)),
        "integrated.plant_efficiency": SourceRef("9.3.2", (136,)),
        "integrated.positive_standard_coal": SourceRef("9.4.1", (137,)),
        "integrated.reverse_standard_coal": SourceRef("9.4.1", (138,)),
        "integrated.generation_coal_b": SourceRef("9.4.2", (140,)),
        "integrated.generation_coal_a": SourceRef("9.4.2", (139,)),
        "integrated.heating_coal": SourceRef("9.4.3", (141,)),
        "integrated.supply_coal_consumption": SourceRef("9.5.1", (142,)),
        "integrated.comprehensive_supply_coal_a": SourceRef("9.5.2", (143,)),
        "integrated.comprehensive_supply_coal_b": SourceRef("9.5.2", (143,)),
        "integrated.load_factor": SourceRef("9.6", (144,)),

        # 10 Other
        "other.plant_makeup_rate": SourceRef("10.1", (145,)),
        "other.production_makeup_rate": SourceRef("10.2", (146,)),
        "other.generation_makeup_rate": SourceRef("10.3", (147,)),
        "other.steam_water_loss_rate": SourceRef("10.4", (148, 149)),
        "other.air_cooling_makeup_rate": SourceRef("10.5", (150,)),
        "other.plant_self_use_quantity": SourceRef("10.6", None),
        "other.heat_makeup_rate": SourceRef("10.7", (151,)),
        "other.non_generation_makeup_rate": SourceRef("10.8", (152,)),
        "other.non_production_makeup_rate": SourceRef("10.9", (153,)),
        "other.fresh_water_consumption": SourceRef("10.10.1", (154,)),
        "other.reuse_water_rate": SourceRef("10.10.2", (155,)),
        "other.water_slag_ratio": SourceRef("10.10.3", (156,)),
        "other.water_slag_mass": SourceRef("10.10.3", (157,)),
        "other.chemical_self_use_water_rate": SourceRef("10.10.4", (158,)),
    }
)


def get_source(indicator_id: str) -> SourceRef:
    """Return source location; unknown identifiers raise KeyError."""

    return SOURCES[indicator_id]

def get_ids_by_chapter(chapter: str) -> list[str]:
    """Return all indicator IDs for a given chapter."""

    return [indicator_id for indicator_id, source in SOURCES.items() if source.chapter.startswith(chapter)]
