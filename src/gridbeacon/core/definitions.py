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
        "fuel.weighing": IndicatorDefinition(
            indicator_id="fuel.weighing",
            name="燃料检斤量、检斤率、过衡率",
            inputs={
                "Bgh": InputSpec(description="燃料过衡质量", unit="t"),
                "Bjc": InputSpec(description="燃料检尺量", unit="t"),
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
        "fuel.gain_quantity_and": IndicatorDefinition(
            indicator_id="fuel.gain_quantity_and",
            name="燃料盈吨量、盈吨率",
            inputs={
                "Bjj": InputSpec(description="燃料检斤量", unit="t"),
                "Bhp": InputSpec(description="燃料货票量", unit="t"),
            },
            readiness=Readiness.READY,
        ),
        "fuel.loss_quantity_and": IndicatorDefinition(
            indicator_id="fuel.loss_quantity_and",
            name="燃料亏吨量、亏吨率",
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
        "fuel.transport_consumption": IndicatorDefinition(
            indicator_id="fuel.transport_consumption",
            name="输煤（油）单耗、输煤（油）耗电率",
            inputs={
                "Dsl": InputSpec(description="输煤（油）系统厂用电量", unit="kW·h"),
                "Brl": InputSpec(description="相应入炉原煤（油）总量", unit="t"),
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
        "boiler.efficiency": IndicatorDefinition(
            indicator_id="boiler.efficiency",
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
        "boiler.efficiency2": IndicatorDefinition(
            indicator_id="boiler.efficiency2",
            name="锅炉热效率",
            inputs={
                # 4.15.2.2 排烟热损失的原始输入
                "qnet_ar": InputSpec(description="燃料收到基低位发热量", unit="kJ/kg"),
                "tpy": InputSpec(description="排烟温度", unit="℃"),
                "tsf": InputSpec(description="送风温度", unit="℃"),
                "cp_py": InputSpec(description="干烟气的平均定压比热容", unit="kJ/(kg·K)", required=False, default=Decimal("1.38")),
                "cp_H2O": InputSpec(description="水蒸气的平均定压比热容", unit="kJ/(kg·K)", required=False, default=Decimal("1.51")),
                "fuel_type": InputSpec(description="燃料种类，用于选择排烟热损失计算系数", unit="分类", required=False, value_type=str, default="无烟煤"),
                "volatile_fraction_daf": InputSpec(description="燃料无灰干燥基挥发分", unit="％"),
                "alpha_y": InputSpec(description="末级受热面出口的过量空气系数", unit="1"),
                "Har": InputSpec(description="燃料收到基氢含量", unit="％"),
                "Mar": InputSpec(description="燃料收到基水分含量", unit="％"),
                "dk": InputSpec(description="环境空气绝对湿度", unit="kg/kg", required=False, default=Decimal("0.01")),

                # 4.15.2.3 可燃气体未完全燃烧热损失的原始输入
                "CO": InputSpec(description="干烟气中一氧化碳容积含量", unit="％"),
                "CH4": InputSpec(description="干烟气中甲烷容积含量", unit="％"),
                "H2": InputSpec(description="干烟气中氢容积含量", unit="％"),
                "CmHn": InputSpec(description="干烟气中 CmHn 容积含量", unit="％"),

                # 4.15.2.4 固体未完全燃烧热损失的原始输入
                "BL": InputSpec(description="锅炉燃料累计消耗量", unit="t"),
                "Bsz": InputSpec(description="石子煤排放量", unit="t"),
                "Qnet_sz": InputSpec(description="石子煤低位发热量", unit="kJ/kg"),
                "Aar": InputSpec(description="燃料收到基灰分含量", unit="％"),
                "Clz": InputSpec(description="炉渣中碳的质量百分比", unit="％"),
                "Cfh": InputSpec(description="飞灰中碳的质量百分比", unit="％"),
                "lz_ratio": InputSpec(description="炉渣占燃煤总灰量的质量含量百分比", unit="％", required=False, default=Decimal("10")),
                "fh_ratio": InputSpec(description="飞灰灰量占燃煤总灰量的质量含量百分比", unit="％", required=False, default=Decimal("90")),

                # 4.15.2.5 散热热损失的原始输入
                "q5": InputSpec(description="锅炉散热热损失率，按 GB/T 10184 实测或选取", unit="％"),

                # 4.15.2.6 灰渣物理热损失的原始输入
                "tlz": InputSpec(description="炉膛排出的炉渣温度（固态排渣煤粉锅炉可默认）", unit="℃", required=False, default=Decimal("800")),
                "clz": InputSpec(description="炉渣比热容", unit="kJ/(kg·K)", required=False, default=Decimal("0.96")),
                "cfh": InputSpec(description="飞灰比热容", unit="kJ/(kg·K)", required=False, default=Decimal("0.82")),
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
        "boiler.blowdown_rate": IndicatorDefinition(
            indicator_id="boiler.blowdown_rate",
            name="锅炉排污率",
            inputs={
                "Dpw": InputSpec(description="锅炉排污量", unit="kg/h"),
                "D": InputSpec(description="锅炉实际蒸发量", unit="kg/h"),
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
            indicator_id="boiler_aux.sf_fan_1", name="送风机单耗",
            inputs={"Wsf": InputSpec(description="统计期内送风机消耗的电量", unit="kW·h"), "DL": InputSpec(description="统计期内主蒸汽流量累计值", unit="t")},
            readiness=Readiness.READY,
        ),
        "boiler_aux.sf_fan_2": IndicatorDefinition(
            indicator_id="boiler_aux.sf_fan_2", name="送风机耗电率",
            inputs={"Wsf": InputSpec(description="统计期内送风机消耗的电量", unit="kW·h"), "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h")},
            readiness=Readiness.READY,
        ),
        "boiler_aux.pf_fan_1": IndicatorDefinition(
            indicator_id="boiler_aux.pf_fan_1", name="一次风机（排粉机）单耗",
            inputs={"Wpf": InputSpec(description="统计期内一次风机（排粉机）消耗的电量", unit="kW·h"), "Bm": InputSpec(description="统计期内磨制煤量", unit="t")}, readiness=Readiness.READY,
        ),
        "boiler_aux.pf_fan_2": IndicatorDefinition(
            indicator_id="boiler_aux.pf_fan_2", name="一次风机（排粉机）耗电率",
            inputs={"Wpf": InputSpec(description="统计期内一次风机（排粉机）消耗的电量", unit="kW·h"), "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h")}, readiness=Readiness.READY,
        ),
        "boiler_aux.mf_fan_1": IndicatorDefinition(
            indicator_id="boiler_aux.mf_fan_1", name="密封风机单耗",
            inputs={"Wmf": InputSpec(description="统计期内密封风机消耗的电量", unit="kW·h"), "Bm": InputSpec(description="统计期内磨制煤量", unit="t")}, readiness=Readiness.READY,
        ),
        "boiler_aux.mf_fan_2": IndicatorDefinition(
            indicator_id="boiler_aux.mf_fan_2", name="密封风机耗电率",
            inputs={"Wmf": InputSpec(description="统计期内密封风机消耗的电量", unit="kW·h"), "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h")}, readiness=Readiness.READY,
        ),
        "boiler_aux.mm_1": IndicatorDefinition(
            indicator_id="boiler_aux.mm_1", name="磨煤机单耗",
            inputs={"Wmm": InputSpec(description="统计期内磨煤机消耗的电量", unit="kW·h"), "Bm": InputSpec(description="统计期内磨制煤量", unit="t")}, readiness=Readiness.READY,
        ),
        "boiler_aux.mm_2": IndicatorDefinition(
            indicator_id="boiler_aux.mm_2", name="磨煤机耗电率",
            inputs={"Wmm": InputSpec(description="统计期内磨煤机消耗的电量", unit="kW·h"), "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h")}, readiness=Readiness.READY,
        ),
        "boiler_aux.gm_1": IndicatorDefinition(
            indicator_id="boiler_aux.gm_1", name="给煤机单耗",
            inputs={"Wgm": InputSpec(description="统计期内给煤机消耗的电量", unit="kW·h"), "Bm": InputSpec(description="统计期内磨制煤量", unit="t")}, readiness=Readiness.READY,
        ),
        "boiler_aux.gm_2": IndicatorDefinition(
            indicator_id="boiler_aux.gm_2", name="给煤机耗电率",
            inputs={"Wgm": InputSpec(description="统计期内给煤机消耗的电量", unit="kW·h"), "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h")}, readiness=Readiness.READY,
        ),
        "boiler_aux.zf_1": IndicatorDefinition(
            indicator_id="boiler_aux.zf_1", name="制粉系统单耗",
            inputs={"Wzf": InputSpec(description="统计期内制粉系统消耗的电量", unit="kW·h"), "Bm": InputSpec(description="统计期内磨制煤量", unit="t")}, readiness=Readiness.READY,
        ),
        "boiler_aux.zf_2": IndicatorDefinition(
            indicator_id="boiler_aux.zf_2", name="制粉系统耗电率",
            inputs={"Wzf": InputSpec(description="统计期内制粉系统消耗的电量", unit="kW·h"), "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h")}, readiness=Readiness.READY,
        ),
        "boiler_aux.lx_1": IndicatorDefinition(
            indicator_id="boiler_aux.lx_1", name="炉水循环泵单耗",
            inputs={"Wlx": InputSpec(description="统计期内炉水循环泵消耗的电量", unit="kW·h"), "DL": InputSpec(description="统计期内锅炉主蒸汽流量累计值", unit="t")}, readiness=Readiness.READY,
        ),
        "boiler_aux.lx_2": IndicatorDefinition(
            indicator_id="boiler_aux.lx_2", name="炉水循环泵耗电率",
            inputs={"Wlx": InputSpec(description="统计期内炉水循环泵消耗的电量", unit="kW·h"), "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h")}, readiness=Readiness.READY,
        ),
        "boiler_aux.ch_1": IndicatorDefinition(
            indicator_id="boiler_aux.ch_1", name="除灰、除尘系统单耗",
            inputs={"Wch": InputSpec(description="统计期内除灰、除尘系统消耗的电量", unit="kW·h"), "Bm": InputSpec(description="统计期内燃烧原煤量", unit="t")}, readiness=Readiness.READY,
        ),
        "boiler_aux.ch_2": IndicatorDefinition(
            indicator_id="boiler_aux.ch_2", name="除灰、除尘系统耗电率",
            inputs={"Wch": InputSpec(description="统计期内除灰、除尘系统消耗的电量", unit="kW·h"), "Wf": InputSpec(description="统计期内机组发电量", unit="kW·h")}, readiness=Readiness.READY,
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
                "pzr": InputSpec(description="汽轮机再热蒸汽压力", unit="MPa"),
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
    }
)


def get_definition(indicator_id: str) -> IndicatorDefinition:
    """Return an indicator definition; unknown identifiers raise KeyError."""

    return DEFINITIONS[indicator_id]
