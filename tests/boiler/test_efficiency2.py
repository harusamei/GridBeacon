"""4.15.2.1～4.15.2.6 热损失法指标独立计算测试。"""

import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.boiler import (
    BoilerEfficiencyReverse1,
    BoilerEfficiencyReverse2,
    BoilerEfficiencyReverse3,
    BoilerEfficiencyReverse4,
    BoilerEfficiencyReverse5,
    BoilerEfficiencyReverse6,
)
from gridbeacon.core.models import ResultStatus


class BoilerEfficiencyReverseSubIndicatorsTest(unittest.TestCase):
    def test_efficiency2(self):
        result = BoilerEfficiencyReverse1().calculate({"q2": Decimal("5"), "q3": Decimal("1"), "q4": Decimal("2"), "q5": Decimal("0.5"), "q6": Decimal("1.5")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("90"))

    def test_efficiency2_2(self):
        result = BoilerEfficiencyReverse2().calculate({
            "qnet_ar": Decimal("20000"), "tpy": Decimal("150"), "tsf": Decimal("30"),
            "alpha_py": Decimal("1.2"), "Har": Decimal("2"), "Mar": Decimal("10"),
        })
        self.assertEqual(result.status, ResultStatus.OK)

    def test_efficiency2_3(self):
        result = BoilerEfficiencyReverse3().calculate({
            "qnet_ar": Decimal("20000"), "vgy": Decimal("8"),
            "CO": Decimal("0"), "CH4": Decimal("0"), "H2": Decimal("0"), "CmHn": Decimal("0"),
        })
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("0"))

    def test_efficiency2_4(self):
        result = BoilerEfficiencyReverse4().calculate({
            "qnet_ar": Decimal("20000"), "Aar": Decimal("20"),
            "alpha_lz": Decimal("10"), "Clz": Decimal("5"),
            "alpha_fh": Decimal("90"), "Cfh": Decimal("5"),
            "Bsz": Decimal("1"), "BL": Decimal("100"), "Qnet_sz": Decimal("10000"),
        })
        self.assertEqual(result.status, ResultStatus.OK)

    def test_efficiency2_5(self):
        result = BoilerEfficiencyReverse5().calculate({"q5": Decimal("0.3")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("0.3"))

    def test_efficiency2_6(self):
        result = BoilerEfficiencyReverse6().calculate({
            "Aar": Decimal("20"), "qnet_ar": Decimal("20000"),
            "alpha_lz": Decimal("10"), "tlz": Decimal("800"), "tsf": Decimal("30"),
            "clz": Decimal("0.96"), "Clz": Decimal("5"),
            "alpha_fh": Decimal("90"), "tpy": Decimal("150"),
            "cfh": Decimal("0.82"), "Cfh": Decimal("5"),
        })
        self.assertEqual(result.status, ResultStatus.OK)


if __name__ == "__main__":
    unittest.main()
