"""Indicator interface declarations.

This module plays a role similar to a C header file: it declares the input
and output contract of each indicator. It contains no calculation formula.
Indicator classes use ``definition`` to validate and describe their inputs.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from decimal import Decimal
from types import MappingProxyType
from typing import Any

from .models import Readiness


@dataclass(frozen=True)
class InputSpec:
    """Description of one named indicator input."""
    description: str
    unit: str
    required: bool = True
    value_type: type[Any] = Decimal
    default: Any | None = None


@dataclass(frozen=True)
class IndicatorDefinition:
    """Complete input and output contract for one indicator."""

    indicator_id: str
    name: str
    inputs: dict[str, InputSpec]
    readiness: Readiness = Readiness.FORMULA_PENDING

    def validate_inputs(self, inputs: Mapping[str, Any]) -> tuple[str, ...]:
        """Return missing required input names without performing a calculation."""
        missing = tuple(name for name, spec in self.inputs.items() if spec.required and name not in inputs)
        return missing
    

DEFINITIONS = MappingProxyType(
    {
        "fuel.income": IndicatorDefinition(
            indicator_id="fuel.income",
            name="燃料收入量",
            inputs={
                "bdh_quantity": InputSpec(
                    description="全国订货合同燃料到货量",
                    unit="t",
                ),
                "bzj_quantity": InputSpec(
                    description="国家增拨燃料到货量",
                    unit="t",
                ),
                "bdf_quantity": InputSpec(
                    description="地方供应合同燃料到货量",
                    unit="t",
                ),
                "bdl_quantity": InputSpec(
                    description="带料加工燃料到货量",
                    unit="t",
                ),
                "bsc_quantity": InputSpec(
                    description="市场采购燃料到货量",
                    unit="t",
                ),
                "bjw_quantity": InputSpec(
                    description="计划外燃料到货量",
                    unit="t",
                ),
                "bqt_quantity": InputSpec(
                    description="其他燃料到货量",
                    unit="t",
                )
            },
            readiness=Readiness.READY,
        ),
    }
)


def get_definition(indicator_id: str) -> IndicatorDefinition:
    """Return an indicator definition; unknown identifiers raise KeyError."""

    return DEFINITIONS[indicator_id]
