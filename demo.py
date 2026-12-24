import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from gridbeacon.core.boiler import BoilerEfficiencyReverse

indicator = BoilerEfficiencyReverse()
result = indicator.calculate({
    "qnet_ar": Decimal("20000"),
    "tpy": Decimal("150"),
    "tsf": Decimal("30"),
    "fuel_type": "无烟煤",
    "volatile_fraction_daf": Decimal("8"),
    "alpha_y": Decimal("1.2"),
    "Har": Decimal("2"),
    "Mar": Decimal("10"),
    "CO": Decimal("0.1"),
    "CH4": Decimal("0.1"),
    "H2": Decimal("0.1"),
    "CmHn": Decimal("0.1"),
    "BL": Decimal("100"),
    "Bsz": Decimal("1"),
    "Qnet_sz": Decimal("10000"),
    "Aar": Decimal("20"),
    "Clz": Decimal("5"),
    "Cfh": Decimal("5"),
    "lz_ratio": Decimal("10"),
    "fh_ratio": Decimal("90"),
    "q5": Decimal("0.3"),
})

print(result.status)
print(result.display_value)