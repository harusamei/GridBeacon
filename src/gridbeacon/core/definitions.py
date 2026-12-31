"""Indicator interface declarations.

This module plays a role similar to a C header file: it declares the input
and output contract of each indicator. It contains no calculation formula.
Indicator classes use ``definition`` to validate and describe their inputs.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from types import MappingProxyType
from typing import Any

from .models import Readiness


@dataclass(frozen=True)
class InputSpec:
    """Description of one named indicator input."""
    description: str = ""
    unit: str | None = None
    required: bool = True
    value_type: type[Any] = Decimal
    default: Any | None = None # required inputs have no default, optional inputs may have a default value


@dataclass(frozen=True)
class IndicatorDefinition:
    """Complete input and output contract for one indicator."""

    indicator_id: str
    name: str
    inputs: dict[str, InputSpec]
    readiness: Readiness = Readiness.FORMULA_PENDING

DEFINITIONS = MappingProxyType(
    {
        "fuel.income": IndicatorDefinition(
            indicator_id="fuel.income",
            name="燃料收入量",
            inputs={
                "bdh": InputSpec(
                    description="全国订货合同燃料到货量",
                    unit="t",
                ),
                "bzj": InputSpec(
                    description="国家增拨燃料到货量",
                    unit="t",
                ),
                "bdf": InputSpec(
                    description="地方供应合同燃料到货量",
                    unit="t",
                ),
                "bdl": InputSpec(
                    description="带料加工燃料到货量",
                    unit="t",
                ),
                "bsc": InputSpec(
                    description="市场采购燃料到货量",
                    unit="t",
                ),
                "bjw": InputSpec(
                    description="计划外燃料到货量",
                    unit="t",
                ),
                "bqt": InputSpec(
                    description="其他燃料到货量",
                    unit="t",
                )
            },
            readiness=Readiness.READY,
        ),
        "fuel.consumption": IndicatorDefinition(
            indicator_id="fuel.consumption",
            name="燃料耗用量",
            inputs={
                "bfd": InputSpec(
                    description="发电燃料耗用量",
                    unit="t",
                ),
                "bgr": InputSpec(
                    description="供热燃料耗用量",
                    unit="t",
                ),
                "bfs": InputSpec(
                    description="非生产燃料耗用量",
                    unit="t",
                ),
                "bth": InputSpec(
                    description="其他燃料耗用量",
                    unit="t",
                ),
            },
            readiness=Readiness.READY,
        ),
        # ===== Fuel indicators (3.3～3.22) =====
        "fuel.inventory": IndicatorDefinition(
            indicator_id="fuel.inventory",
            name="燃料库存量",
            inputs={
                "Bsr": InputSpec(description="燃料收入量", unit="t"),
                "Bhy": InputSpec(description="燃料耗用量", unit="t"),
                "Bys": InputSpec(description="燃料运损量", unit="t"),
                "Bcs": InputSpec(description="燃料存损量", unit="t"),
                "Btc": InputSpec(description="燃料调出量", unit="t"),
                "Bqc": InputSpec(description="期初存煤量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.weighing_1": IndicatorDefinition(
            indicator_id="fuel.weighing_1",
            name="燃料检斤量",
            inputs={
                "Bgh": InputSpec(description="燃料过衡质量", unit="t"),
                "Bjc": InputSpec(description="燃料检尺量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.weighing_2": IndicatorDefinition(
            indicator_id="fuel.weighing_2",
            name="燃料检斤率",
            inputs={
                "Bgh": InputSpec(description="燃料过衡质量", unit="t"),
                "Bjc": InputSpec(description="燃料检尺量", unit="t"),
                "Bsr": InputSpec(description="燃料收入量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.weighing_3": IndicatorDefinition(
            indicator_id="fuel.weighing_3",
            name="燃料过衡率",
            inputs={
                "Bgh": InputSpec(description="燃料过衡质量", unit="t"),
                "Bsr": InputSpec(description="燃料收入量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.transport_loss": IndicatorDefinition(
            indicator_id="fuel.transport_loss",
            name="燃料运损率",
            inputs={
                "Bys": InputSpec(description="燃料运输损失量", unit="t"),
                "Bhp": InputSpec(description="燃料货票量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.gain_quantity_and_1": IndicatorDefinition(
            indicator_id="fuel.gain_quantity_and_1",
            name="燃料盈吨量",
            inputs={
                "Bjj": InputSpec(description="燃料检斤量", unit="t"),
                "Bhp": InputSpec(description="燃料货票量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.gain_quantity_and_2": IndicatorDefinition(
            indicator_id="fuel.gain_quantity_and_2",
            name="燃料盈吨率",
            inputs={
                "Bjj": InputSpec(description="燃料检斤量", unit="t"),
                "Bhp": InputSpec(description="燃料货票量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.loss_quantity_and_1": IndicatorDefinition(
            indicator_id="fuel.loss_quantity_and_1",
            name="燃料亏吨量",
            inputs={
                "Bjj": InputSpec(description="燃料检斤量", unit="t"),
                "Bhp": InputSpec(description="燃料货票量", unit="t"),
                "Lys": InputSpec(description="燃料运损率", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.loss_quantity_and_2": IndicatorDefinition(
            indicator_id="fuel.loss_quantity_and_2",
            name="燃料亏吨率",
            inputs={
                "Bjj": InputSpec(description="燃料检斤量", unit="t"),
                "Bhp": InputSpec(description="燃料货票量", unit="t"),
                "Lys": InputSpec(description="燃料运损率", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.coal_yard_storage_loss": IndicatorDefinition(
            indicator_id="fuel.coal_yard_storage_loss",
            name="煤场存损率",
            inputs={
                "Bcs": InputSpec(description="燃煤存损数量", unit="t"),
                "Bkc": InputSpec(description="实际库存燃煤量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.inventory_check": IndicatorDefinition(
            indicator_id="fuel.inventory_check",
            name="燃料盘点库存量",
            inputs={
                "Bpd": InputSpec(description="燃料盘点库存量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.inventory_check_gain_loss": IndicatorDefinition(
            indicator_id="fuel.inventory_check_gain_loss",
            name="燃料盘点盈亏量",
            inputs={
                "Bpd": InputSpec(description="燃料盘点库存量", unit="t"),
                "Bkc": InputSpec(description="帐面燃料库存量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.quality_check": IndicatorDefinition(
            indicator_id="fuel.quality_check",
            name="燃料检质率",
            inputs={
                "Bjz": InputSpec(description="燃料检质量", unit="t"),
                "Bsr": InputSpec(description="燃料收入量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.quality_mismatch": IndicatorDefinition(
            indicator_id="fuel.quality_mismatch",
            name="煤炭质级不符率",
            inputs={
                "Bbf": InputSpec(description="质级不符部分的煤量", unit="t"),
                "Bjz": InputSpec(description="燃料检质量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.quality_acceptance": IndicatorDefinition(
            indicator_id="fuel.quality_acceptance",
            name="煤质合格率",
            inputs={
                "Bhg": InputSpec(description="煤质合格煤量", unit="t"),
                "Bjz": InputSpec(description="燃料检质量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.blend_acceptance": IndicatorDefinition(
            indicator_id="fuel.blend_acceptance",
            name="配煤合格率",
            inputs={
                "Bpm": InputSpec(description="配煤合格煤量", unit="t"),
                "Brl": InputSpec(description="入炉煤量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.tonnage_claim": IndicatorDefinition(
            indicator_id="fuel.tonnage_claim",
            name="燃料亏吨索赔率",
            inputs={
                "Bds": InputSpec(description="燃料亏吨索赔煤量", unit="t"),
                "Bkd": InputSpec(description="全部亏吨量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.card_claim": IndicatorDefinition(
            indicator_id="fuel.card_claim",
            name="燃料亏卡索赔率",
            inputs={
                "Jsk": InputSpec(description="实际索回的质价不符金额", unit="元"),
                "Jyk": InputSpec(description="应索回的质价不符金额", unit="元"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.incoming_unit_price": IndicatorDefinition(
            indicator_id="fuel.incoming_unit_price",
            name="入厂标煤单价",
            inputs={
                "Km": InputSpec(description="燃料费用", unit="元"),
                "Ky": InputSpec(description="燃料运输费用", unit="元"),
                "Kz": InputSpec(description="燃料运杂费", unit="元"),
                "Bb": InputSpec(description="入厂标准煤量", unit="t标煤"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.incoming_heat_diff": IndicatorDefinition(
            indicator_id="fuel.incoming_heat_diff",
            name="入厂煤与入炉煤热量差",
            inputs={
                "Qrc": InputSpec(description="入厂煤收到基低位发热量加权平均值", unit="kJ/kg"),
                "Qrl": InputSpec(description="入炉煤收到基低位发热量加权平均值", unit="kJ/kg"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.incoming_moisture_diff": IndicatorDefinition(
            indicator_id="fuel.incoming_moisture_diff",
            name="入厂煤与入炉煤水分差",
            inputs={
                "Mrc": InputSpec(description="入厂煤收到基全水分加权平均值", unit="％"),
                "Mrl": InputSpec(description="入炉煤收到基全水分加权平均值", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.transport_consumption_1": IndicatorDefinition(
            indicator_id="fuel.transport_consumption_1",
            name="输煤（油）单耗",
            inputs={
                "Dsl": InputSpec(description="输煤（油）系统厂用电量", unit="kW·h"),
                "Brl": InputSpec(description="相应入炉原煤（油）总量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.transport_consumption_2": IndicatorDefinition(
            indicator_id="fuel.transport_consumption_2",
            name="输煤（油）耗电率",
            inputs={
                "Dsl": InputSpec(description="输煤（油）系统厂用电量", unit="kW·h"),
                "Dzf": InputSpec(description="全厂发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.sampling_utilization": IndicatorDefinition(
            indicator_id="fuel.sampling_utilization",
            name="燃煤机械采样装置投入率",
            inputs={
                "Tjc": InputSpec(description="机械采样投入时间", unit="h"),
                "Tpl": InputSpec(description="输煤皮带运行小时", unit="h"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.scale_acceptance": IndicatorDefinition(
            indicator_id="fuel.scale_acceptance",
            name="皮带秤校验合格率",
            inputs={
                "Nxy": InputSpec(description="皮带秤校验合格次数", unit="次"),
                "Nxz": InputSpec(description="皮带秤校验总次数", unit="次"),
            },
            readiness=Readiness.READY,
        ),
        # ===== Boiler indicators =====
        "boiler.main_steam_flow": IndicatorDefinition(
            indicator_id="boiler.main_steam_flow",
            name="锅炉主蒸汽流量",
            inputs={
                "d": InputSpec(description="锅炉末级过热器出口的主蒸汽流量", unit="kg/h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.main_steam_pressure": IndicatorDefinition(
            indicator_id="boiler.main_steam_pressure",
            name="锅炉主蒸汽压力",
            inputs={
                "pgq": InputSpec(description="锅炉末级过热器出口的主蒸汽压力，多路管道取算术平均值", unit="MPa"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.main_steam_temperature": IndicatorDefinition(
            indicator_id="boiler.main_steam_temperature",
            name="锅炉主蒸汽温度",
            inputs={
                "tgq": InputSpec(description="锅炉末级过热器出口的主蒸汽温度，多路管道取算术平均值", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.reheat_pressure": IndicatorDefinition(
            indicator_id="boiler.reheat_pressure",
            name="锅炉再热蒸汽压力",
            inputs={
                "pzr": InputSpec(description="锅炉末级再热器出口的再热蒸汽压力，多路管道取算术平均值", unit="MPa"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.reheat_temperature": IndicatorDefinition(
            indicator_id="boiler.reheat_temperature",
            name="锅炉再热蒸汽温度",
            inputs={
                "tzr": InputSpec(description="锅炉末级再热器出口的再热蒸汽温度，多路管道取算术平均值", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.efficiency1": IndicatorDefinition(
            indicator_id="boiler.efficiency1",
            name="锅炉热效率",
            inputs={
                "d": InputSpec(description="锅炉主蒸汽流量", unit="kg/h"),
                "hgq": InputSpec(description="锅炉主蒸汽焓值", unit="kJ/kg"),
                "dzr": InputSpec(description="锅炉再热器出口蒸汽流量", unit="kg/h"),
                "hzr": InputSpec(description="锅炉再热器出口蒸汽焓值", unit="kJ/kg"),
                "dml": InputSpec(description="锅炉明漏量（如排污等）", unit="kg/h"),
                "hml": InputSpec(description="锅炉明漏焓值", unit="kJ/kg"),
                "dgs": InputSpec(description="主给水流量", unit="kg/h"),
                "hgs": InputSpec(description="锅炉给水焓值", unit="kJ/kg"),
                "dlzr": InputSpec(description="冷再热蒸汽流量", unit="kg/h"),
                "hlzr": InputSpec(description="冷再热蒸汽焓值", unit="kJ/kg"),
                "dgj": InputSpec(description="过热器减温水流量", unit="kg/h"),
                "hgj": InputSpec(description="过热器减温水焓值", unit="kJ/kg"),
                "dzj": InputSpec(description="再热器减温水流量", unit="kg/h"),
                "hzj": InputSpec(description="再热器减温水焓值", unit="kJ/kg"),
                "dqt": InputSpec(description="锅炉其他输出流量", unit="kg/h"),
                "hqt": InputSpec(description="锅炉其他输出焓值", unit="kJ/kg"),
                "b": InputSpec(description="锅炉燃料消耗量", unit="kg/h"),
                "qnet_ar": InputSpec(description="入炉煤收到基低位发热量", unit="kJ/kg"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.feedwater_temperature": IndicatorDefinition(
            indicator_id="boiler.feedwater_temperature",
            name="锅炉给水温度",
            inputs={
                "tgs": InputSpec(description="锅炉省煤器入口的给水温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.superheater_attemperator_flow": IndicatorDefinition(
            indicator_id="boiler.superheater_attemperator_flow",
            name="过热器减温水流量",
            inputs={
                "dgj": InputSpec(description="进入过热器系统的各级减温水流量原始值；多级时需逐项提供", unit="kg/h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.reheater_attemperator_flow": IndicatorDefinition(
            indicator_id="boiler.reheater_attemperator_flow",
            name="再热器减温水流量",
            inputs={
                "dzj": InputSpec(description="进入再热器系统的各级减温水流量原始值；多级时需逐项提供", unit="kg/h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.wind_temperature": IndicatorDefinition(
            indicator_id="boiler.wind_temperature",
            name="送风温度",
            inputs={
                "tsf": InputSpec(description="锅炉送风系统风机入口处的送风温度或各风机入口原始温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.flue_temperature": IndicatorDefinition(
            indicator_id="boiler.flue_temperature",
            name="排烟温度",
            inputs={
                "tpy": InputSpec(description="锅炉末级受热面后的烟道烟气温度原始值；多烟道时逐项提供", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.oxygen": IndicatorDefinition(
            indicator_id="boiler.oxygen",
            name="锅炉氧量",
            inputs={
                "O2": InputSpec(description="烟气中氧的容积含量原始测量值；多烟道时逐项提供", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.aph_leakage": IndicatorDefinition(
            indicator_id="boiler.aph_leakage",
            name="空气预热器漏风率",
            inputs={
                "O2_rk": InputSpec(description="空气预热器入口烟气氧量原始测量值", unit="％"),
                "O2_ck": InputSpec(description="空气预热器出口烟气氧量原始测量值", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.fly_ash_carbon": IndicatorDefinition(
            indicator_id="boiler.fly_ash_carbon",
            name="飞灰含碳量",
            inputs={
                "Cfh": InputSpec(description="飞灰中碳的质量百分比原始测量值；无在线装置时逐班值或逐次值提供", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.coal_fineness": IndicatorDefinition(
            indicator_id="boiler.coal_fineness",
            name="煤粉细度",
            inputs={
                "Bxm": InputSpec(description="标准筛筛分后留在筛上的煤粉质量", unit="t"),
                "Bxz": InputSpec(description="所筛分煤粉的总质量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.blowdown_rate1": IndicatorDefinition(
            indicator_id="boiler.blowdown_rate1",
            name="锅炉排污率（排污量与蒸发量法）",
            inputs={
                "Dpw": InputSpec(description="锅炉排污量", unit="kg/h"),
                "D": InputSpec(description="锅炉实际蒸发量", unit="kg/h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.blowdown_rate2": IndicatorDefinition(
            indicator_id="boiler.blowdown_rate2",
            name="锅炉排污率（化学盐平衡法）",
            inputs={
                "Sgs": InputSpec(description="给水中的盐分含量", unit="mg/kg"),
                "Sb": InputSpec(description="饱和蒸汽中的盐分含量", unit="mg/kg"),
                "Spw": InputSpec(description="排污水中的盐分含量", unit="mg/kg"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.blowdown_rate3": IndicatorDefinition(
            indicator_id="boiler.blowdown_rate3",
            name="锅炉排污率（补水率法）",
            inputs={
                "Dbh": InputSpec(description="机组补水变化率", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        # ===== Boiler auxiliary indicators (5.1～5.11) =====
        "boiler_aux.ind_fan_1": IndicatorDefinition(
            indicator_id="boiler_aux.ind_fan_1",
            name="引风机单耗",
            inputs={
                "Wyf": InputSpec(description="统计期内引风机消耗的电量", unit="kW·h"),
                "DL": InputSpec(description="统计期内主蒸汽流量累计值", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.ind_fan_2": IndicatorDefinition(
            indicator_id="boiler_aux.ind_fan_2",
            name="引风机耗电率",
            inputs={
                "Wyf": InputSpec(description="统计期内引风机消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.sf_fan_1": IndicatorDefinition(
            indicator_id="boiler_aux.sf_fan_1",
            name="送风机单耗",
            inputs={
                "Wsf": InputSpec(description="统计期内送风机消耗的电量", unit="kW·h"),
                "DL": InputSpec(description="统计期内主蒸汽流量累计值", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.sf_fan_2": IndicatorDefinition(
            indicator_id="boiler_aux.sf_fan_2",
            name="送风机耗电率",
            inputs={
                "Wsf": InputSpec(description="统计期内送风机消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.pf_fan_1": IndicatorDefinition(
            indicator_id="boiler_aux.pf_fan_1",
            name="一次风机（排粉机）单耗",
            inputs={
                "Wpf": InputSpec(description="统计期内一次风机（排粉机）消耗的电量", unit="kW·h"),
                "Bm": InputSpec(description="统计期内磨制煤量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.pf_fan_2": IndicatorDefinition(
            indicator_id="boiler_aux.pf_fan_2",
            name="一次风机（排粉机）耗电率",
            inputs={
                "Wpf": InputSpec(description="统计期内一次风机（排粉机）消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.mf_fan_1": IndicatorDefinition(
            indicator_id="boiler_aux.mf_fan_1",
            name="密封风机单耗",
            inputs={
                "Wmf": InputSpec(description="统计期内密封风机消耗的电量", unit="kW·h"),
                "Bm": InputSpec(description="统计期内磨制煤量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.mf_fan_2": IndicatorDefinition(
            indicator_id="boiler_aux.mf_fan_2",
            name="密封风机耗电率",
            inputs={
                "Wmf": InputSpec(description="统计期内密封风机消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.mm_1": IndicatorDefinition(
            indicator_id="boiler_aux.mm_1",
            name="磨煤机单耗",
            inputs={
                "Wmm": InputSpec(description="统计期内磨煤机消耗的电量", unit="kW·h"),
                "Bm": InputSpec(description="统计期内磨制煤量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.mm_2": IndicatorDefinition(
            indicator_id="boiler_aux.mm_2",
            name="磨煤机耗电率",
            inputs={
                "Wmm": InputSpec(description="统计期内磨煤机消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.gm_1": IndicatorDefinition(
            indicator_id="boiler_aux.gm_1",
            name="给煤机单耗",
            inputs={
                "Wgm": InputSpec(description="统计期内给煤机消耗的电量", unit="kW·h"),
                "Bm": InputSpec(description="统计期内磨制煤量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.gm_2": IndicatorDefinition(
            indicator_id="boiler_aux.gm_2",
            name="给煤机耗电率",
            inputs={
                "Wgm": InputSpec(description="统计期内给煤机消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.zf_1": IndicatorDefinition(
            indicator_id="boiler_aux.zf_1",
            name="制粉系统单耗",
            inputs={
                "Wzf": InputSpec(description="统计期内制粉系统消耗的电量", unit="kW·h"),
                "Bm": InputSpec(description="统计期内磨制煤量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.zf_2": IndicatorDefinition(
            indicator_id="boiler_aux.zf_2",
            name="制粉系统耗电率",
            inputs={
                "Wzf": InputSpec(description="统计期内制粉系统消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.lx_1": IndicatorDefinition(
            indicator_id="boiler_aux.lx_1",
            name="炉水循环泵单耗",
            inputs={
                "Wlx": InputSpec(description="统计期内炉水循环泵消耗的电量", unit="kW·h"),
                "DL": InputSpec(description="统计期内锅炉主蒸汽流量累计值", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.lx_2": IndicatorDefinition(
            indicator_id="boiler_aux.lx_2",
            name="炉水循环泵耗电率",
            inputs={
                "Wlx": InputSpec(description="统计期内炉水循环泵消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.ch_1": IndicatorDefinition(
            indicator_id="boiler_aux.ch_1",
            name="除灰、除尘系统单耗",
            inputs={
                "Wch": InputSpec(description="统计期内除灰、除尘系统消耗的电量", unit="kW·h"),
                "Bm": InputSpec(description="统计期内燃烧原煤量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.ch_2": IndicatorDefinition(
            indicator_id="boiler_aux.ch_2",
            name="除灰、除尘系统耗电率",
            inputs={
                "Wch": InputSpec(description="统计期内除灰、除尘系统消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.tl": IndicatorDefinition(
            indicator_id="boiler_aux.tl",
            name="脱硫耗电率",
            inputs={
                "Wtl": InputSpec(description="统计期内脱硫设备总耗电量", unit="kW·h"),
                "Wf": InputSpec(description="相关机组统计期内发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "boiler_aux.sootblower": IndicatorDefinition(
            indicator_id="boiler_aux.sootblower",
            name="吹灰器投入率",
            inputs={
                "Nzc": InputSpec(description="统计期内吹灰器正常投入台次", unit="台次"),
                "Nyc": InputSpec(description="统计期内吹灰器应投入台次", unit="台次"),
            },
            readiness=Readiness.READY,
        ),
        # ===== Turbine indicators (6.1～6.11) =====
        "turbine.main_steam_flow": IndicatorDefinition(
            indicator_id="turbine.main_steam_flow",
            name="汽轮机主蒸汽流量",
            inputs={
                "Dzq": InputSpec(description="进入汽轮机的主蒸汽流量；单值或多路元组", unit="kg/h", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "turbine.main_steam_pressure": IndicatorDefinition(
            indicator_id="turbine.main_steam_pressure",
            name="汽轮机主蒸汽压力",
            inputs={
                "pzq": InputSpec(description="汽轮机进口主蒸汽压力；单值或多路元组", unit="MPa", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "turbine.main_steam_temperature": IndicatorDefinition(
            indicator_id="turbine.main_steam_temperature",
            name="汽轮机主蒸汽温度",
            inputs={
                "tzq": InputSpec(description="汽轮机进口主蒸汽温度；单值或多路元组", unit="℃", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "turbine.reheat_pressure": IndicatorDefinition(
            indicator_id="turbine.reheat_pressure",
            name="汽轮机再热蒸汽压力",
            inputs={
                "pzr": InputSpec(description="汽轮机中压缸进口再热蒸汽压力；单值或多路元组", unit="MPa", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "turbine.reheat_temperature": IndicatorDefinition(
            indicator_id="turbine.reheat_temperature",
            name="汽轮机再热蒸汽温度",
            inputs={
                "tzr": InputSpec(description="汽轮机中压缸进口再热蒸汽温度；单值或多路元组", unit="℃", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "turbine.reheat_pressure_loss": IndicatorDefinition(
            indicator_id="turbine.reheat_pressure_loss",
            name="再热蒸汽压损率",
            inputs={
                "plzr": InputSpec(description="高压缸排汽压力", unit="MPa"),
                "pzr": InputSpec(description="再热蒸汽压力", unit="MPa"),
            },
            readiness=Readiness.READY,
        ),
        "turbine.reheat_heat_consumption": IndicatorDefinition(
            indicator_id="turbine.reheat_heat_consumption",
            name="再热机组热耗量",
            inputs={
                "Dgs": InputSpec(description="最终给水流量", unit="kg/h"),
                "hgs": InputSpec(description="最终给水焓值", unit="kJ/kg"),
                "hzq": InputSpec(description="汽轮机主蒸汽焓值", unit="kJ/kg"),
                "Dbl": InputSpec(description="炉侧不明泄漏量", unit="kg/h", required=False, default=Decimal("0")),
                "Dml": InputSpec(description="锅炉明漏量", unit="kg/h", required=False, default=Decimal("0")),
                "Dsl": InputSpec(description="汽包水位变化当量", unit="kg/h", required=False, default=Decimal("0")),
                "Dgj": InputSpec(description="过热器减温水流量", unit="kg/h", required=False, default=Decimal("0")),
                "hgj": InputSpec(description="过热器减温水焓值", unit="kJ/kg", required=False, default=Decimal("0")),
                "Dlzr": InputSpec(description="冷再热蒸汽流量", unit="kg/h"),
                "hlzr": InputSpec(description="冷再热蒸汽焓值", unit="kJ/kg"),
                "hzr": InputSpec(description="汽轮机再热蒸汽焓值", unit="kJ/kg"),
                "Dzj": InputSpec(description="再热器减温水流量", unit="kg/h", required=False, default=Decimal("0")),
                "hzj": InputSpec(description="再热器减温水焓值", unit="kJ/kg", required=False, default=Decimal("0")),
                "Dgl": InputSpec(description="高压门杆漏汽量", unit="kg/h", required=False, default=Decimal("0")),
                "Dgn": InputSpec(description="高压缸前后轴封漏汽量", unit="kg/h", required=False, default=Decimal("0")),
                "Dhe": InputSpec(description="高压缸抽汽至高压加热器汽量", unit="kg/h", required=False, default=Decimal("0")),
                "Dx": InputSpec(description="高压缸漏至中压缸漏汽量", unit="kg/h", required=False, default=Decimal("0")),
                "Dzqt": InputSpec(description="冷段再热蒸汽供厂用抽汽等其他用汽量", unit="kg/h", required=False, default=Decimal("0")),
            },
            readiness=Readiness.READY,
        ),
        "turbine.final_feedwater_temp": IndicatorDefinition(
            indicator_id="turbine.final_feedwater_temp",
            name="最终给水温度",
            inputs={
                "tgs": InputSpec(description="汽轮机高压给水加热系统大旁路后的最终给水温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "turbine.final_feedwater_flow": IndicatorDefinition(
            indicator_id="turbine.final_feedwater_flow",
            name="最终给水流量",
            inputs={
                "Dgs": InputSpec(description="高压给水加热系统大旁路后主给水管道流量；单值或多路元组", unit="kg/h", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "turbine.condenser_vacuum": IndicatorDefinition(
            indicator_id="turbine.condenser_vacuum",
            name="凝汽器真空度",
            inputs={
                "pby": InputSpec(description="汽轮机背压（绝对压力）", unit="kPa"),
                "pdq": InputSpec(description="当地大气压", unit="kPa"),
            },
            readiness=Readiness.READY,
        ),
        "turbine.exhaust_temperature": IndicatorDefinition(
            indicator_id="turbine.exhaust_temperature",
            name="排汽温度",
            inputs={
                "tpx": InputSpec(description="通过凝汽器喉部的排汽温度；单值或多点元组", unit="℃", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "turbine.vacuum_seal": IndicatorDefinition(
            indicator_id="turbine.vacuum_seal",
            name="真空系统严密性",
            inputs={
                "vacuum_drop": InputSpec(description="后5min机组真空下降值", unit="Pa"),
                "test_time": InputSpec(description="真空下降试验时间；后5min平均时可取5min", unit="min"),
            },
            readiness=Readiness.READY,
        ),
        "turbine.average_load": IndicatorDefinition(
            indicator_id="turbine.average_load",
            name="机组平均负荷",
            inputs={
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
                "h": InputSpec(description="统计期内机组运行小时", unit="h"),
            },
            readiness=Readiness.READY,
        ),
        "turbine.steam_rate": IndicatorDefinition(
            indicator_id="turbine.steam_rate",
            name="汽耗率",
            inputs={
                "DL": InputSpec(description="统计期内主蒸汽流量累计值", unit="t"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "turbine.heat_rate": IndicatorDefinition(
            indicator_id="turbine.heat_rate",
            name="热耗率",
            inputs={
                "Qsr": InputSpec(description="汽轮发电机组热耗量", unit="kJ/h"),
                "Qgr": InputSpec(description="机组供热量", unit="kJ/h", required=False, default=Decimal("0")),
                "Pqj": InputSpec(description="出线端电功率", unit="kW"),
            },
            readiness=Readiness.READY,
        ),
        "turbine.thermal_efficiency": IndicatorDefinition(
            indicator_id="turbine.thermal_efficiency",
            name="汽轮发电机组热效率",
            inputs={
                "q": InputSpec(description="汽轮发电机组热耗率", unit="kJ/(kW·h)"),
            },
            readiness=Readiness.READY,
        ),
        # ===== Turbine auxiliary indicators (7.1, 7.3, 7.6-7.10) =====
        "turbine_aux.cond_pump": IndicatorDefinition(
            indicator_id="turbine_aux.cond_pump",
            name="凝结水泵耗电率",
            inputs={
                "Wnb": InputSpec(description="统计期内凝结水泵消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.circ_pump": IndicatorDefinition(
            indicator_id="turbine_aux.circ_pump",
            name="循环水泵耗电率",
            inputs={
                "Wxhb": InputSpec(description="循环水泵耗电量；母管制可按单台或系统口径汇总", unit="kW·h"),
                "Wf": InputSpec(description="机组发电量或共用母管制机组总发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.circ_temp_rise": IndicatorDefinition(
            indicator_id="turbine_aux.circ_temp_rise",
            name="循环水温升",
            inputs={
                "txhc": InputSpec(description="凝汽器出口循环水温度", unit="℃"),
                "txhj": InputSpec(description="凝汽器进口循环水温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.condenser_diff": IndicatorDefinition(
            indicator_id="turbine_aux.condenser_diff",
            name="凝汽器端差",
            inputs={
                "tbbh": InputSpec(description="汽轮机背压下饱和温度", unit="℃"),
                "txhc": InputSpec(description="凝汽器出口循环水温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.condensate_subcool": IndicatorDefinition(
            indicator_id="turbine_aux.condensate_subcool",
            name="凝结水过冷却度",
            inputs={
                "tbbh": InputSpec(description="汽轮机背压下饱和温度", unit="℃"),
                "trj": InputSpec(description="凝汽器热井水温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.rb_availability": IndicatorDefinition(
            indicator_id="turbine_aux.rb_availability",
            name="胶球清洗装置投入率",
            inputs={
                "Nzc": InputSpec(description="统计期内胶球清洗装置正常投入次数", unit="次"),
                "Nyc": InputSpec(description="统计期内胶球清洗装置应投入次数", unit="次"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.rb_recovery": IndicatorDefinition(
            indicator_id="turbine_aux.rb_recovery",
            name="胶球清洗装置收球率",
            inputs={
                "Nsh": InputSpec(description="实际收回胶球数", unit="个"),
                "Ntr": InputSpec(description="投入胶球数", unit="个"),
            },
            readiness=Readiness.READY,
        ),
        # ===== Turbine auxiliary 7.2 给水泵 =====
        "turbine_aux.fp_head": IndicatorDefinition(
            indicator_id="turbine_aux.fp_head",
            name="给水泵扬程",
            inputs={
                "p1": InputSpec(description="给水泵入口压力", unit="Pa"),
                "p2": InputSpec(description="给水泵出口压力", unit="Pa"),
                "rho1": InputSpec(description="给水泵入口给水密度", unit="kg/m³"),
                "rho2": InputSpec(description="给水泵出口给水密度", unit="kg/m³"),
                "Z1": InputSpec(description="给水泵入口水平面垂直高差", unit="m"),
                "Z2": InputSpec(description="给水泵出口水平面垂直高差", unit="m"),
                "g": InputSpec(description="重力加速度", unit="m/s²", required=False, default=Decimal("9.80665")),
                "v1": InputSpec(description="给水泵入口给水速度", unit="m/s"),
                "v2": InputSpec(description="给水泵出口给水速度", unit="m/s"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.fp_output": IndicatorDefinition(
            indicator_id="turbine_aux.fp_output",
            name="给水泵的输出功率",
            inputs={
                "Dck": InputSpec(description="给水泵出口给水质量流量", unit="kg/h"),
                "H": InputSpec(description="给水泵扬程", unit="m"),
                "Djc": InputSpec(description="给水泵中间抽头给水质量流量", unit="kg/h", required=False, default=Decimal("0")),
                "Hc": InputSpec(description="给水泵中间抽头扬程", unit="m", required=False, default=Decimal("0")),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.motor_fp_unit": IndicatorDefinition(
            indicator_id="turbine_aux.motor_fp_unit",
            name="电动给水泵单耗",
            inputs={
                "Wdb": InputSpec(description="统计期内电动给水泵消耗的电量", unit="kW·h"),
                "Ddb": InputSpec(description="统计期内电动给水泵出口流量累计值", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.motor_fp_rate_unit": IndicatorDefinition(
            indicator_id="turbine_aux.motor_fp_rate_unit",
            name="电动给水泵耗电率（单元制机组）",
            inputs={
                "Wdb": InputSpec(description="统计期内电动给水泵消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="单元机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.motor_fp_rate_header": IndicatorDefinition(
            indicator_id="turbine_aux.motor_fp_rate_header",
            name="电动给水泵耗电率（母管制机组）",
            inputs={
                "Wdb": InputSpec(description="统计期内电动给水泵消耗的电量合计", unit="kW·h"),
                "Wf": InputSpec(description="共用母管制给水系统机组总发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.turbine_pump_eff": IndicatorDefinition(
            indicator_id="turbine_aux.turbine_pump_eff",
            name="汽动给水泵组效率",
            inputs={
                "Psc": InputSpec(description="给水泵组有效输出功率", unit="kW"),
                "hqb": InputSpec(description="汽动泵汽轮机进汽焓值", unit="kJ/kg"),
                "hqp": InputSpec(description="汽动泵汽轮机排汽理想焓值", unit="kJ/kg"),
                "Dqb": InputSpec(description="汽动泵汽轮机进汽流量", unit="kg/h"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.turbine_pump_steam": IndicatorDefinition(
            indicator_id="turbine_aux.turbine_pump_steam",
            name="汽动给水泵组汽耗率",
            inputs={
                "Dqb": InputSpec(description="汽动泵汽轮机进汽流量", unit="kg/h"),
                "Psc": InputSpec(description="给水泵组输出功率", unit="kW"),
            },
            readiness=Readiness.READY,
        ),
        # ===== Turbine auxiliary 7.4 冷却塔 =====
        "turbine_aux.air_cool_rate": IndicatorDefinition(
            indicator_id="turbine_aux.air_cool_rate",
            name="空冷塔耗电率",
            inputs={
                "Wkl": InputSpec(description="统计期内空冷塔及其水泵风机耗电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内单元机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.mech_tower_rate": IndicatorDefinition(
            indicator_id="turbine_aux.mech_tower_rate",
            name="机力塔耗电率",
            inputs={
                "Wjl": InputSpec(description="统计期内全厂机力塔耗电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内全厂机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.cool_temp_drop": IndicatorDefinition(
            indicator_id="turbine_aux.cool_temp_drop",
            name="冷却塔水温降",
            inputs={
                "ttj": InputSpec(description="冷却塔入口水温", unit="℃"),
                "ttch": InputSpec(description="冷却塔出口水温", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.wet_tower_range": IndicatorDefinition(
            indicator_id="turbine_aux.wet_tower_range",
            name="湿冷塔冷却幅高",
            inputs={
                "ttch": InputSpec(description="湿冷塔出口水温", unit="℃"),
                "twb": InputSpec(description="大气湿球温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        # ===== Turbine auxiliary 7.5 加热器、凝汽器 =====
        "turbine_aux.heater_upper_diff": IndicatorDefinition(
            indicator_id="turbine_aux.heater_upper_diff",
            name="加热器上端差",
            inputs={
                "tbh": InputSpec(description="加热器进口蒸汽压力下饱和温度", unit="℃"),
                "tcs": InputSpec(description="加热器水侧出口温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.heater_lower_diff": IndicatorDefinition(
            indicator_id="turbine_aux.heater_lower_diff",
            name="加热器下端差",
            inputs={
                "tss": InputSpec(description="加热器疏水温度", unit="℃"),
                "tjs": InputSpec(description="加热器水侧进口温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.heater_temp_rise": IndicatorDefinition(
            indicator_id="turbine_aux.heater_temp_rise",
            name="加热器温升",
            inputs={
                "tcs": InputSpec(description="加热器水侧出口温度", unit="℃"),
                "tjs": InputSpec(description="加热器水侧进口温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "turbine_aux.hp_heater_avail": IndicatorDefinition(
            indicator_id="turbine_aux.hp_heater_avail",
            name="高压加热器投入率",
            inputs={
                "Nzc": InputSpec(description="统计期内高压加热器正常投入台时", unit="台时"),
                "Nyc": InputSpec(description="统计期内高压加热器应投入台时", unit="台时"),
            },
            readiness=Readiness.READY,
        ),
        # ===== Combined cycle 8.1 燃气轮机运行 =====
        "combined_cycle.ci_temp": IndicatorDefinition(
            indicator_id="combined_cycle.ci_temp",
            name="压气机进气温度",
            inputs={
                "T1": InputSpec(description="压气机进口空气温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.ci_pressure": IndicatorDefinition(
            indicator_id="combined_cycle.ci_pressure",
            name="压气机进气压力",
            inputs={
                "pyj": InputSpec(description="压气机进口空气绝对压力总压", unit="kPa"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.co_temp": IndicatorDefinition(
            indicator_id="combined_cycle.co_temp",
            name="压气机排气温度",
            inputs={
                "T2": InputSpec(description="压气机出口扩压器出口工质温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.co_pressure": IndicatorDefinition(
            indicator_id="combined_cycle.co_pressure",
            name="压气机排气压力",
            inputs={
                "pyp": InputSpec(description="压气机出口扩压器出口工质总压", unit="kPa"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.gt_out_temp": IndicatorDefinition(
            indicator_id="combined_cycle.gt_out_temp",
            name="燃气轮机排气温度",
            inputs={
                "Trj": InputSpec(description="燃气透平出口工质温度，多点测量取算术平均值", unit="℃", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.gt_out_pressure": IndicatorDefinition(
            indicator_id="combined_cycle.gt_out_pressure",
            name="燃气轮机排气压力",
            inputs={
                "prj": InputSpec(description="燃气透平出口法兰处工质总压", unit="kPa"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.compression_ratio": IndicatorDefinition(
            indicator_id="combined_cycle.compression_ratio",
            name="压气机压缩比",
            inputs={
                "pyp": InputSpec(description="压气机排气压力", unit="kPa"),
                "pyj": InputSpec(description="压气机进气压力", unit="kPa"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.fuel_flow": IndicatorDefinition(
            indicator_id="combined_cycle.fuel_flow",
            name="燃料流量",
            inputs={
                "Gf": InputSpec(description="实际供给燃气轮机的燃料流量", unit="kg/h 或 m³/h", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.fuel_temp": IndicatorDefinition(
            indicator_id="combined_cycle.fuel_temp",
            name="燃料温度",
            inputs={
                "Tf": InputSpec(description="进入燃气轮机的燃料温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.gt_heat_rate": IndicatorDefinition(
            indicator_id="combined_cycle.gt_heat_rate",
            name="燃气轮发电机组热耗率",
            inputs={
                "Gf": InputSpec(description="每小时加给燃气轮发电机组的燃料量", unit="kg/h"),
                "Qnet": InputSpec(description="燃料低位发热量", unit="kJ/kg"),
                "Prj": InputSpec(description="燃气轮发电机输出功率", unit="kW"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.gt_efficiency": IndicatorDefinition(
            indicator_id="combined_cycle.gt_efficiency",
            name="燃气轮发电机组热效率",
            inputs={
                "qrj": InputSpec(description="燃气轮发电机组热耗率", unit="kJ/(kW·h)"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.oil_system1": IndicatorDefinition(
            indicator_id="combined_cycle.oil_system1",
            name="燃油处理系统单耗",
            inputs={
                "Wyc": InputSpec(description="燃油处理系统消耗的电量", unit="kW·h"),
                "Gy": InputSpec(description="统计期内燃油处理系统流量累计值", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.oil_system2": IndicatorDefinition(
            indicator_id="combined_cycle.oil_system2",
            name="燃油处理系统耗电率",
            inputs={
                "Wyc": InputSpec(description="燃油处理系统消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.gas_boost1": IndicatorDefinition(
            indicator_id="combined_cycle.gas_boost1",
            name="气体燃料增压系统单耗",
            inputs={
                "Wqz": InputSpec(description="气体燃料增压系统消耗的电量", unit="kW·h"),
                "VL": InputSpec(description="标准状况下统计期内气体燃料流量累计值", unit="m³"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.gas_boost2": IndicatorDefinition(
            indicator_id="combined_cycle.gas_boost2",
            name="气体燃料增压系统耗电率",
            inputs={
                "Wqz": InputSpec(description="气体燃料增压系统消耗的电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        # ===== Combined cycle 8.2 余热锅炉 =====
        "combined_cycle.hrsg_flow": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_flow",
            name="余热锅炉主蒸汽流量",
            inputs={
                "D": InputSpec(description="余热锅炉末级高压过热器出口蒸汽流量；双压或三压可按多点流量逐项提供", unit="kg/h", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_pressure": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_pressure",
            name="余热锅炉主蒸汽压力",
            inputs={
                "P": InputSpec(description="余热锅炉末级高压过热器出口蒸汽压力；中低压压力可逐项提供", unit="MPa", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_temp": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_temp",
            name="余热锅炉主蒸汽温度",
            inputs={
                "T": InputSpec(description="余热锅炉末级高压过热器出口蒸汽温度；中低压可逐项提供", unit="℃", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_reheat_flow": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_reheat_flow",
            name="余热锅炉再热蒸汽流量",
            inputs={
                "Dzr": InputSpec(description="余热锅炉末级再热器出口蒸汽流量", unit="kg/h"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_reheat_pressure": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_reheat_pressure",
            name="余热锅炉再热蒸汽压力",
            inputs={
                "pzr": InputSpec(description="余热锅炉末级再热器出口再热蒸汽压力", unit="MPa"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_reheat_temp": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_reheat_temp",
            name="余热锅炉再热蒸汽温度",
            inputs={
                "tzr": InputSpec(description="余热锅炉末级再热器出口再热蒸汽温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_exhaust_temp": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_exhaust_temp",
            name="余热锅炉排烟温度",
            inputs={
                "tyc": InputSpec(description="余热锅炉末级受热面后的烟气温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_hot_diff": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_hot_diff",
            name="余热锅炉热端温差",
            inputs={
                "tyr": InputSpec(description="余热锅炉高压过热器入口烟气温度", unit="℃"),
                "tzz": InputSpec(description="余热锅炉高压过热器出口主蒸汽温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_pinched_diff": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_pinched_diff",
            name="余热锅炉节点温差",
            inputs={
                "tyz": InputSpec(description="余热锅炉蒸发器出口烟气温度", unit="℃", value_type=object),
                "tlbh": InputSpec(description="余热锅炉蒸发器被加热饱和温度", unit="℃", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_approach_diff": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_approach_diff",
            name="余热锅炉接近点温差",
            inputs={
                "tsc": InputSpec(description="余热锅炉省煤器出口水温", unit="℃"),
                "tsat": InputSpec(description="省煤器出口压力下饱和水温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_pressure_drop": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_pressure_drop",
            name="余热锅炉烟气侧压损",
            inputs={
                "pgt_in": InputSpec(description="余热锅炉入口烟气压力", unit="kPa"),
                "pgt_out": InputSpec(description="余热锅炉出口烟气压力", unit="kPa"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_efficiency": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_efficiency",
            name="余热锅炉热效率",
            inputs={
                "tyr": InputSpec(description="余热锅炉烟气入口温度", unit="℃"),
                "tyc": InputSpec(description="余热锅炉烟气出口温度", unit="℃"),
                "ta": InputSpec(description="环境空气温度", unit="℃"),
                "cpyr": InputSpec(description="烟气入口定压比热容", unit="kJ/(kg·K)"),
                "cpyc": InputSpec(description="烟气出口定压比热容", unit="kJ/(kg·K)"),
                "cpa": InputSpec(description="环境空气定压比热容", unit="kJ/(kg·K)"),
                "beta": InputSpec(description="考虑散热损失的保热系数", unit="1", required=False, default=Decimal("1")),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.hrsg_efficiency_approx": IndicatorDefinition(
            indicator_id="combined_cycle.hrsg_efficiency_approx",
            name="余热锅炉热效率近似",
            inputs={
                "tyr": InputSpec(description="余热锅炉烟气入口温度", unit="℃"),
                "tyc": InputSpec(description="余热锅炉烟气出口温度", unit="℃"),
                "ta": InputSpec(description="环境空气温度", unit="℃"),
            },
            readiness=Readiness.READY,
        ),
        # ===== Combined cycle 8.3 联合循环汽轮机 =====
        "combined_cycle.cc_stm_flow": IndicatorDefinition(
            indicator_id="combined_cycle.cc_stm_flow",
            name="联合循环汽轮机主蒸汽流量",
            inputs={
                "D": InputSpec(description="主蒸汽进入汽轮机流量；中低压可逐项提供", unit="kg/h", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.cc_stm_pressure": IndicatorDefinition(
            indicator_id="combined_cycle.cc_stm_pressure",
            name="联合循环汽轮机主蒸汽压力",
            inputs={
                "P": InputSpec(description="汽轮机进口主蒸汽压力；中低压可逐项提供", unit="MPa", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.cc_stm_temp": IndicatorDefinition(
            indicator_id="combined_cycle.cc_stm_temp",
            name="联合循环汽轮机主蒸汽温度",
            inputs={
                "T": InputSpec(description="汽轮机进口主蒸汽温度；中低压可逐项提供", unit="℃", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.cc_reheat_pressure": IndicatorDefinition(
            indicator_id="combined_cycle.cc_reheat_pressure",
            name="联合循环汽轮机再热蒸汽压力",
            inputs={
                "pzr": InputSpec(description="汽轮机中压缸进口再热蒸汽压力", unit="MPa", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.cc_reheat_temp": IndicatorDefinition(
            indicator_id="combined_cycle.cc_reheat_temp",
            name="联合循环汽轮机再热蒸汽温度",
            inputs={
                "tzr": InputSpec(description="汽轮机中压缸进口再热蒸汽温度", unit="℃", value_type=object),
            },
            readiness=Readiness.READY,
        ),
        # ===== Combined cycle 8.4 联合循环整体 =====
        "combined_cycle.cc_power": IndicatorDefinition(
            indicator_id="combined_cycle.cc_power",
            name="燃气—蒸汽联合循环功率",
            inputs={
                "Prj": InputSpec(description="燃气轮机出线端功率", unit="kW"),
                "Pqj": InputSpec(description="汽轮发电机出线端功率", unit="MW"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.cc_stm_gt_power": IndicatorDefinition(
            indicator_id="combined_cycle.cc_stm_gt_power",
            name="联合循环蒸燃功比",
            inputs={
                "Pqj": InputSpec(description="汽轮机输出功率", unit="kW"),
                "Prj": InputSpec(description="燃气轮机输出功率", unit="kW"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.cc_stm_power_pct": IndicatorDefinition(
            indicator_id="combined_cycle.cc_stm_power_pct",
            name="联合循环蒸功百分率",
            inputs={
                "Pqj": InputSpec(description="汽轮机输出功率", unit="kW"),
                "Plh": InputSpec(description="联合循环总功率", unit="kW"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.cc_availability": IndicatorDefinition(
            indicator_id="combined_cycle.cc_availability",
            name="联合循环投入率",
            inputs={
                "Thr": InputSpec(description="余热锅炉累计运行时间", unit="h"),
                "Tgt": InputSpec(description="燃气轮机累计运行时间", unit="h"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.cc_heat_rate": IndicatorDefinition(
            indicator_id="combined_cycle.cc_heat_rate",
            name="联合循环热耗率",
            inputs={
                "Qlh": InputSpec(description="联合循环机组发电热耗量", unit="kJ/h"),
                "Plh": InputSpec(description="联合循环输出功率", unit="kW"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.cc_efficiency": IndicatorDefinition(
            indicator_id="combined_cycle.cc_efficiency", name="燃气—蒸汽联合循环热效率",
            inputs={
                "Plh": InputSpec(description="燃气—蒸汽联合循环功率", unit="kW"),
                "Gf": InputSpec(description="每小时加入联合循环的燃料量", unit="kg/h"),
                "Qnet": InputSpec(description="燃料低位发热量", unit="kJ/kg"),
            },
            readiness=Readiness.READY,
        ),
        "combined_cycle.cc_efficiency2": IndicatorDefinition(
            indicator_id="combined_cycle.cc_efficiency2", name="燃气—蒸汽联合循环热效率",
            inputs={
                "eta_rj": InputSpec(description="燃气轮发电机组热效率", unit="%"),
                "eta_yg": InputSpec(description="余热锅炉热效率", unit="%"),
                "eta_q": InputSpec(description="汽轮发电机组热效率", unit="%"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.heat_ratio": IndicatorDefinition(
            indicator_id="integrated.heat_ratio",
            name="供热比",
            inputs={
                "Qgr": InputSpec(description="统计期内供热量", unit="GJ"),
                "Qsr": InputSpec(description="统计期内汽轮机热耗量", unit="GJ"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.heat_power_ratio": IndicatorDefinition(
            indicator_id="integrated.heat_power_ratio",
            name="热电比",
            inputs={
                "Qgr": InputSpec(description="统计期内供热量", unit="GJ"),
                "Wf": InputSpec(description="统计期内发电量", unit="MW·h"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.heating_quantity": IndicatorDefinition(
            indicator_id="integrated.heating_quantity",
            name="供热量",
            inputs={
                "Qgr1": InputSpec(description="统计期内直接供热量", unit="GJ"),
                "Qgr2": InputSpec(description="统计期内间接供热量", unit="GJ"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.heating_quantity_a": IndicatorDefinition(
            indicator_id="integrated.heating_quantity_a",
            name="直接供热量",
            inputs={
                "Di": InputSpec(description="统计期内供汽（水）量", unit="kg"),
                "hi": InputSpec(description="统计期内的供汽（水）的焓值", unit="kJ/kg"),
                "Dj": InputSpec(description="统计期内回水量", unit="kg"),
                "hj": InputSpec(description="统计期内的回水的焓值", unit="kJ/kg"),
                "Dk": InputSpec(description="统计期内的用于供热的补充水量", unit="kg"),
                "hk": InputSpec(description="统计期内的补充水的焓值", unit="kJ/kg"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.heating_quantity_b": IndicatorDefinition(
            indicator_id="integrated.heating_quantity_b",
            name="间接供热量",
            inputs={
                "Di": InputSpec(description="统计期内供汽（水）量", unit="kg"),
                "hi": InputSpec(description="统计期内的供汽（水）的焓值", unit="kJ/kg"),
                "Dj": InputSpec(description="统计期内回水量", unit="kg"),
                "hj": InputSpec(description="统计期内的回水的焓值", unit="kJ/kg"),
                "Dk": InputSpec(description="统计期内的用于供热的补充水量", unit="kg"),
                "hk": InputSpec(description="统计期内的补充水的焓值", unit="kJ/kg"),
                "eta_rw": InputSpec(description="统计期内热网加热器效率", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.pure_aux_rate": IndicatorDefinition(
            indicator_id="integrated.pure_aux_rate",
            name="纯凝汽电厂生产厂用电率",
            inputs={
                "Wf": InputSpec(description="统计期内发电量", unit="kW·h"),
                "Wcy": InputSpec(description="统计期内厂用电量", unit="kW·h"),
                "Wh": InputSpec(description="统计期内总耗用电量", unit="kW·h"),
                "Wkc": InputSpec(description="应扣除的电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.heat_aux_rate": IndicatorDefinition(
            indicator_id="integrated.heat_aux_rate",
            name="供热厂用电率",
            inputs={
                "alpha": InputSpec(description="供热厂用电量分摊系数", unit="％"),
                "Wcy": InputSpec(description="统计期内厂用电量", unit="kW·h"),
                "Wcf": InputSpec(description="纯发电用厂用电量", unit="kW·h"),
                "Wcr": InputSpec(description="纯热网用的厂用电量", unit="kW·h"),
                "Qgr": InputSpec(description="统计期内供热量之和", unit="GJ"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.generation_aux_rate": IndicatorDefinition(
            indicator_id="integrated.generation_aux_rate",
            name="发电厂用电率",
            inputs={
                "Wcy": InputSpec(description="统计期内厂用电量", unit="kW·h"),
                "Wkc": InputSpec(description="应扣除的厂用电量", unit="kW·h"),
                "Wr": InputSpec(description="供热耗用的厂用电量", unit="kW·h"),
                "Wf": InputSpec(description="统计期内发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.comprehensive_aux_rate": IndicatorDefinition(
            indicator_id="integrated.comprehensive_aux_rate",
            name="综合厂用电率",
            inputs={

                "Wf": InputSpec(description="全厂发电量", unit="kW·h"),
                "Wwg": InputSpec(description="全厂外购电量", unit="kW·h"),
                "Wgk": InputSpec(description="全厂关口电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.pipe_efficiency": IndicatorDefinition(
            indicator_id="integrated.pipe_efficiency",
            name="管道效率",
            inputs={
                "Qq": InputSpec(description="汽轮机从锅炉得到的热量", unit="GJ"),
                "Qg": InputSpec(description="锅炉输出热量", unit="GJ"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.plant_efficiency": IndicatorDefinition(
            indicator_id="integrated.plant_efficiency",
            name="电厂效率",
            inputs={
                "eta_g": InputSpec(description="锅炉热效率", unit="％"),
                "eta_q": InputSpec(description="汽轮发电机组热效率", unit="％"),
                "eta_gd": InputSpec(description="管道效率", unit="％"),
                "alpha": InputSpec(description="供热比", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.positive_standard_coal": IndicatorDefinition(
            indicator_id="integrated.positive_standard_coal",
            name="标准煤量（正平衡法）",
            inputs={
                "Bh": InputSpec(description="统计期内耗用燃料总量折至标准煤", unit="t"),
                "Bkc": InputSpec(description="应扣除的非生产用燃料量折至标准煤", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.reverse_standard_coal": IndicatorDefinition(
            indicator_id="integrated.reverse_standard_coal",
            name="标准煤量（反平衡法）",
            inputs={
                "sum_Q1": InputSpec(description="统计期内的锅炉输出热量总和", unit="GJ"),
                "eta_g": InputSpec(description="锅炉热效率", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.generation_coal_b": IndicatorDefinition(
            indicator_id="integrated.generation_coal_b",
            name="发电煤耗（b，电厂效率法）",
            inputs={
                "eta_c": InputSpec(description="电厂效率", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.generation_coal_a": IndicatorDefinition(
            indicator_id="integrated.generation_coal_a",
            name="发电煤耗（a，标准煤量法）",
            inputs={
                "Bb": InputSpec(description="统计期内耗用标准煤量", unit="t"),
                "Wf": InputSpec(description="统计期内发电量", unit="kW·h"),
                "alpha": InputSpec(description="供热比", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.heating_coal": IndicatorDefinition(
            indicator_id="integrated.heating_coal",
            name="供热煤耗",
            inputs={
                "Bb": InputSpec(description="统计期内耗用标准煤量", unit="t"),
                "alpha": InputSpec(description="供热标准煤量分配系数", unit="％"),
                "Qr": InputSpec(description="统计期内供热量", unit="GJ"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.supply_coal_consumption": IndicatorDefinition(
            indicator_id="integrated.supply_coal_consumption",
            name="供电煤耗",
            inputs={
                "bf": InputSpec(description="发电标准煤耗", unit="g/(kW·h)"),
                "Lfcy": InputSpec(description="发电厂用电率", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.comprehensive_supply_coal_a": IndicatorDefinition(
            indicator_id="integrated.comprehensive_supply_coal_a",
            name="综合供电煤耗（a，直接法）",
            inputs={
                "Bb": InputSpec(description="统计期内耗用标准煤量", unit="t"),
                "Wgk": InputSpec(description="全厂关口电量", unit="kW·h"),
                "Wwg": InputSpec(description="全厂外购电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.comprehensive_supply_coal_b": IndicatorDefinition(
            indicator_id="integrated.comprehensive_supply_coal_b",
            name="综合供电煤耗（b，换算法）",
            inputs={
                "bf": InputSpec(description="发电标准煤耗", unit="g/(kW·h)"),
                "Lzh": InputSpec(description="综合厂用电率", unit="％"),
                "alpha": InputSpec(description="供热比", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "integrated.load_factor": IndicatorDefinition(
            indicator_id="integrated.load_factor",
            name="负荷系数",
            inputs={
                "Ppj": InputSpec(description="机组平均负荷", unit="MW"),
                "Pe": InputSpec(description="机组额定容量", unit="MW"),
            },
            readiness=Readiness.READY,
        ),
        "other.plant_makeup_rate": IndicatorDefinition(
            indicator_id="other.plant_makeup_rate",
            name="全厂补水率",
            inputs={
                "Dqc": InputSpec(description="统计期内全厂补水总量", unit="t"),
                "Dzh": InputSpec(description="统计期内全厂锅炉实际总蒸发量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "other.production_makeup_rate": IndicatorDefinition(
            indicator_id="other.production_makeup_rate",
            name="生产补水率",
            inputs={
                "Lfd": InputSpec(description="发电补水率", unit="％"),
                "Lgr": InputSpec(description="供热（汽）补水率", unit="％"),
                "Lfg": InputSpec(description="非发电补水率", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "other.generation_makeup_rate": IndicatorDefinition(
            indicator_id="other.generation_makeup_rate",
            name="发电补水率",
            inputs={
                "Dfd": InputSpec(description="发电补水量", unit="t"),
                "Dzh": InputSpec(description="全厂锅炉实际总蒸发量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "other.steam_water_loss_rate": IndicatorDefinition(
            indicator_id="other.steam_water_loss_rate",
            name="汽水损失率",
            inputs={
                "Dfd": InputSpec(description="发电补水量", unit="t"),
                "Dwq": InputSpec(description="对外供汽量", unit="t"),
                "Dzy": InputSpec(description="热力设备及其系统自用汽（水）量", unit="t"),
                "Dws": InputSpec(description="对外供水量", unit="t"),
                "Dch": InputSpec(description="锅炉吹灰用汽量", unit="t"),
                "Dpw": InputSpec(description="锅炉排污水量", unit="t"),
                "Dhs": InputSpec(description="外部回到热力系统的水量", unit="t"),
                "Dzh": InputSpec(description="全厂锅炉实际总蒸发量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "other.air_cooling_makeup_rate": IndicatorDefinition(
            indicator_id="other.air_cooling_makeup_rate",
            name="空冷塔补水率",
            inputs={
                "Dkl": InputSpec(description="空冷塔补水量", unit="t"),
                "Dzh": InputSpec(description="全厂锅炉实际总蒸发量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "other.plant_self_use_quantity": IndicatorDefinition(
            indicator_id="other.plant_self_use_quantity",
            name="电厂自用汽（水）量",
            inputs={
                "Dzyq": InputSpec(description="自用汽未回收量", unit="t"),
                "Dzyw": InputSpec(description="自用水未回收量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "other.heat_makeup_rate": IndicatorDefinition(
            indicator_id="other.heat_makeup_rate",
            name="供热（汽）补水率",
            inputs={
                "Dgr": InputSpec(description="供热时凝结水损失量", unit="t"),
                "Dzh": InputSpec(description="锅炉实际总蒸发量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "other.non_generation_makeup_rate": IndicatorDefinition(
            indicator_id="other.non_generation_makeup_rate",
            name="非发电补水率",
            inputs={
                "Dfdq": InputSpec(description="不参加热力循环而直接排掉的除盐水量", unit="t"),
                "Dzh": InputSpec(description="全厂锅炉实际总蒸发量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "other.non_production_makeup_rate": IndicatorDefinition(
            indicator_id="other.non_production_makeup_rate",
            name="非生产补水率",
            inputs={
                "Dscq": InputSpec(description="厂区外非发电生产及生活用汽（水）补充量", unit="t"),
                "Dzh": InputSpec(description="全厂锅炉实际总蒸发量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "other.fresh_water_consumption": IndicatorDefinition(
            indicator_id="other.fresh_water_consumption",
            name="单位发电用新鲜水量（发电综合耗水率）",
            inputs={
                "Gxs": InputSpec(description="发电用新鲜水量", unit="kg"),
                "Wf": InputSpec(description="发电量", unit="kW·h"),
            },
            readiness=Readiness.READY,
        ),
        "other.reuse_water_rate": IndicatorDefinition(
            indicator_id="other.reuse_water_rate",
            name="水的重复利用率",
            inputs={
                "Dcf": InputSpec(description="生产过程中重复利用水量", unit="t"),
                "Dzs": InputSpec(description="电厂总用水量（新鲜水耗用量+重复利用量）", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "other.water_slag_ratio": IndicatorDefinition(
            indicator_id="other.water_slag_ratio",
            name="水灰比",
            inputs={
                "Gzls": InputSpec(description="水力输送灰、渣时的用水量", unit="t"),
                "Gzl": InputSpec(description="水力输送的灰、渣质量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "other.water_slag_mass": IndicatorDefinition(
            indicator_id="other.water_slag_mass",
            name="水力输送的灰、渣质量",
            inputs={
                "Aar": InputSpec(description="燃料收到基灰分质量分数", unit="％"),
                "Brl": InputSpec(description="入炉煤总量", unit="t"),
                "Cbar": InputSpec(description="灰渣中平均碳量与燃煤灰量之百分比", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "other.chemical_self_use_water_rate": IndicatorDefinition(
            indicator_id="other.chemical_self_use_water_rate",
            name="化学总自用水率",
            inputs={
                "Dys": InputSpec(description="进入化学预处理的原水量", unit="t"),
                "Dgj": InputSpec(description="供给机组及系统的除盐水和清水量合计", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.efficiency2": IndicatorDefinition(
            indicator_id="boiler.efficiency2",
            name="锅炉热效率（热损失法）",
            inputs={
                "q2": InputSpec(description="排烟热损失，％", unit="％"),
                "q3": InputSpec(description="可燃气体未完全燃烧热损失，％", unit="％"),
                "q4": InputSpec(description="固体未完全燃烧热损失，％", unit="％"),
                "q5": InputSpec(description="锅炉散热热损失，％", unit="％"),
                "q6": InputSpec(description="灰渣物理热损失，％", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.exhaust_heat_loss": IndicatorDefinition(
            indicator_id="boiler.exhaust_heat_loss",
            name="排烟热损失",
            inputs={
                "qnet_ar": InputSpec(description="入炉煤收到基低位发热量", unit="kJ/kg"),
                "tpy": InputSpec(description="排烟温度", unit="℃"),
                "tsf": InputSpec(description="送风温度", unit="℃"),
                "cp_py": InputSpec(description="干烟气的平均定压比热容", unit="kJ/(kg·K)", required=False, default=Decimal("1.38")),
                "cp_h2o": InputSpec(description="水蒸气的平均定压比热容", unit="kJ/(kg·K)", required=False, default=Decimal("1.51")),
                "fuel_type": InputSpec(description="燃料种类", unit="分类", required=False, value_type=str, default="烟煤"),
                "alpha_py": InputSpec(description="末级受热面出口的过量空气系数", unit="1"),
                "Har": InputSpec(description="燃料收到基氢含量", unit="％"),
                "Mar": InputSpec(description="燃料收到基水分含量", unit="％"),
                "dk": InputSpec(description="环境空气绝对湿度", unit="kg/kg", required=False, default=Decimal("0.01")),
            },
            readiness=Readiness.READY,
        ),
        "boiler.combustible_gas_heat_loss": IndicatorDefinition(
            indicator_id="boiler.combustible_gas_heat_loss",
            name="可燃气体未完全燃烧热损失",
            inputs={
                "qnet_ar": InputSpec(description="输入热量基准低位发热量", unit="kJ/kg"),
                "vgy": InputSpec(description="每千克燃料燃烧生成的实际干烟气体积", unit="m3/kg"),
                "CO": InputSpec(description="干烟气中一氧化碳容积含量百分率", unit="％"),
                "CH4": InputSpec(description="干烟气中甲烷容积含量百分率", unit="％"),
                "H2": InputSpec(description="干烟气中氢容积含量百分率", unit="％"),
                "CmHn": InputSpec(description="干烟气中 CmHn 容积含量百分率", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.solid_incomplete_combustion_loss": IndicatorDefinition(
            indicator_id="boiler.solid_incomplete_combustion_loss",
            name="固体未完全燃烧热损失",
            inputs={
                "qnet_ar": InputSpec(description="入炉煤收到基低位发热量", unit="kJ/kg"),
                "Aar": InputSpec(description="燃料收到基灰分含量", unit="％"),
                "alpha_lz": InputSpec(description="炉渣占燃煤总灰量的质量含量百分比", unit="％"),
                "Clz": InputSpec(description="炉渣中碳的质量百分比", unit="％"),
                "alpha_fh": InputSpec(description="飞灰灰量占燃煤总灰量的质量含量百分比", unit="％"),
                "Cfh": InputSpec(description="飞灰中碳的质量百分比", unit="％"),
                "Bsz": InputSpec(description="石子煤排放量", unit="t"),
                "BL": InputSpec(description="锅炉燃料累计消耗量", unit="t"),
                "Qnet_sz": InputSpec(description="石子煤低位发热量", unit="kJ/kg"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.radiation_heat_loss": IndicatorDefinition(
            indicator_id="boiler.radiation_heat_loss",
            name="锅炉散热热损失",
            inputs={
                "q5": InputSpec(description="锅炉散热热损失实测或选取值", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "boiler.ash_slag_physical_heat_loss": IndicatorDefinition(
            indicator_id="boiler.ash_slag_physical_heat_loss",
            name="灰渣物理热损失",
            inputs={
                "Aar": InputSpec(description="燃料收到基灰分含量", unit="％"),
                "qnet_ar": InputSpec(description="入炉煤收到基低位发热量", unit="kJ/kg"),
                "alpha_lz": InputSpec(description="炉渣占燃煤总灰量的质量含量百分比", unit="％"),
                "tlz": InputSpec(description="炉膛排出的炉渣温度", unit="℃", required=False, default=Decimal("800")),
                "tsf": InputSpec(description="送风温度", unit="℃"),
                "clz": InputSpec(description="炉渣比热容", unit="kJ/(kg·K)", required=False, default=Decimal("0.96")),
                "Clz": InputSpec(description="炉渣中碳的质量百分比", unit="％"),
                "alpha_fh": InputSpec(description="飞灰灰量占燃煤总灰量的质量含量百分比", unit="％"),
                "tpy": InputSpec(description="排烟温度", unit="℃"),
                "cfh": InputSpec(description="飞灰比热容", unit="kJ/(kg·K)", required=False, default=Decimal("0.82")),
                "Cfh": InputSpec(description="飞灰中碳的质量百分比", unit="％"),
            },
            readiness=Readiness.READY,
        ),
        "turbine.non_reheat_heat_consumption": IndicatorDefinition(
            indicator_id="turbine.non_reheat_heat_consumption",
            name="非再热机组热耗量",
            inputs={
                "Dgs": InputSpec(description="最终给水流量", unit="kg/h"),
                "hgs": InputSpec(description="最终给水焓值", unit="kJ/kg"),
                "hzq": InputSpec(description="汽轮机主蒸汽焓值", unit="kJ/kg"),
                "Dbl": InputSpec(description="炉侧不明泄漏量", unit="kg/h", required=False, default=Decimal("0")),
                "Dml": InputSpec(description="锅炉明漏量", unit="kg/h", required=False, default=Decimal("0")),
                "Dsl": InputSpec(description="汽包水位变化当量", unit="kg/h", required=False, default=Decimal("0")),
                "Dgj": InputSpec(description="过热器减温水流量", unit="kg/h", required=False, default=Decimal("0")),
                "hgj": InputSpec(description="过热器减温水焓值", unit="kJ/kg", required=False, default=Decimal("0")),
            },
            readiness=Readiness.READY,
        ),
    }
)


def get_definition(indicator_id: str) -> IndicatorDefinition:
    """Return an indicator definition; unknown identifiers raise KeyError."""

    return DEFINITIONS[indicator_id]
