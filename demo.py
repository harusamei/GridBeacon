import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from gridbeacon.core.boiler import BoilerEfficiency

indicator = BoilerEfficiency()
result = indicator.calculate({
    "d": Decimal("1000000"),
    "hgq": Decimal("3400"),
    "dzr": Decimal("800000"),
    "hzr": Decimal("3200"),
    "dml": Decimal("50000"),
    "hml": Decimal("500"),
    "dgs": Decimal("900000"),
    "hgs": Decimal("800"),
    "dlzr": Decimal("800000"),
    "hlzr": Decimal("2900"),
    "dgj": Decimal("100000"),
    "hgj": Decimal("500"),
    "dzj": Decimal("50000"),
    "hzj": Decimal("500"),
    "dqt": Decimal("20000"),
    "hqt": Decimal("800"),
    "b": Decimal("300000"),
    "qnet_ar": Decimal("20000"),
})

print(result.status)
print(result.display_value)