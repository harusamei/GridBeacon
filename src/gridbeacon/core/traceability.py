"""Original-document locations for GridBeacon indicators.

Source references are independent of calculation classes and shared data models.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import MappingProxyType


@dataclass(frozen=True)
class SourceRef:
    """Location of an indicator in DL/T 904-2004."""

    chapter: str                # 章节编号, e.g. "3.1"
    formula: int | None = None  # 公式编号


SOURCES = MappingProxyType(
    {
        "fuel.income": SourceRef("3.1"),
        "fuel.consumption": SourceRef("3.2"),
        "fuel.inventory": SourceRef("3.3"),
        "fuel.weighing": SourceRef("3.4"),
        "fuel.transport_loss": SourceRef("3.5"),
        "fuel.gain_quantity_and": SourceRef("3.6"),
        "fuel.loss_quantity_and": SourceRef("3.7"),
        "fuel.coal_yard_storage_loss": SourceRef("3.8"),
        "fuel.inventory_check": SourceRef("3.9"),
        "fuel.inventory_check_gain_loss": SourceRef("3.10"),
        "fuel.quality_check": SourceRef("3.11"),
        "fuel.quality_grade_mismatch": SourceRef("3.12"),
        "fuel.quality_acceptance": SourceRef("3.13"),
        "fuel.blended_coal_acceptance": SourceRef("3.14"),
        "fuel.tonnage_claim": SourceRef("3.15"),
        "fuel.card_claim": SourceRef("3.16"),
        "fuel.incoming_standard_coal_unit_price": SourceRef("3.17"),
        "fuel.incoming_to_furnace_coal_heat_difference": SourceRef("3.18"),
        "fuel.incoming_to_furnace_coal_moisture_difference": SourceRef("3.19"),
        "fuel.coal_oil_transport": SourceRef("3.20"),
        "fuel.mechanical_sampling_utilization": SourceRef("3.21"),
        "fuel.belt_scale_verification_acceptance": SourceRef("3.22"),
    }
)


def get_source(indicator_id: str) -> SourceRef:
    """Return source location; unknown identifiers raise KeyError."""

    return SOURCES[indicator_id]
