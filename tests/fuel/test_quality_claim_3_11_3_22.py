"""指标 3.11～3.22 燃料指标测试。"""

import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from gridbeacon.core.fuel import (
    QualityCheck,
    QualityMismatch,
    QualityAcceptance,
    BlendAcceptance,
    TonnageClaim,
    CardClaim,
    IncomingUnitPrice,
    IncomingHeatDiff,
    IncomingMoistureDiff,
    TransportConsumption,
    SamplingUtilization,
    ScaleAcceptance,
)
from gridbeacon.core.models import ErrorCategory, ResultStatus


class FuelIndicators311322Test(unittest.TestCase):
    def test_quality_check_formula_15(self):
        result = QualityCheck().calculate({"Bjz": Decimal("800"), "Bsr": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("80"))

    def test_quality_mismatch_formula_16(self):
        result = QualityMismatch().calculate({"Bbf": Decimal("50"), "Bjz": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("5"))

    def test_quality_acceptance_formula_17(self):
        result = QualityAcceptance().calculate({"Bhg": Decimal("950"), "Bjz": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("95"))

    def test_blend_acceptance_formula_18(self):
        result = BlendAcceptance().calculate({"Bpm": Decimal("900"), "Brl": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("90"))

    def test_tonnage_claim_formula_19(self):
        result = TonnageClaim().calculate({"Bds": Decimal("80"), "Bkd": Decimal("100")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("80"))

    def test_card_claim_formula_20(self):
        result = CardClaim().calculate({"Jsk": Decimal("800"), "Jyk": Decimal("1000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("80"))

    def test_incoming_unit_price_formula_21(self):
        result = IncomingUnitPrice().calculate({
            "Km": Decimal("800000"), "Ky": Decimal("100000"),
            "Kz": Decimal("50000"), "Bb": Decimal("1000"),
        })
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("950"))

    def test_incoming_heat_difference_formula_22(self):
        result = IncomingHeatDiff().calculate({"Qrc": Decimal("21000"), "Qrl": Decimal("20000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("1000"))

    def test_incoming_moisture_difference_formula_23(self):
        result = IncomingMoistureDiff().calculate({"Mrc": Decimal("12"), "Mrl": Decimal("10")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("2"))

    def test_transport_consumption_formula_24_and_25(self):
        indicator = TransportConsumption()
        indicator.validate_inputs({"Dsl": Decimal("500"), "Brl": Decimal("1000"), "Dzf": Decimal("50000")})
        self.assertEqual(indicator.calculate_transport_consumption(), Decimal("0.5"))
        self.assertEqual(indicator.calculate_transport_power_rate(), Decimal("1"))
        result = indicator.calculate({"Dsl": Decimal("500"), "Brl": Decimal("1000"), "Dzf": Decimal("50000")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("0.5"))

    def test_sampling_utilization_formula_26(self):
        result = SamplingUtilization().calculate({"Tjc": Decimal("20"), "Tpl": Decimal("100")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("20"))

    def test_scale_acceptance_formula_27(self):
        result = ScaleAcceptance().calculate({"Nxy": Decimal("48"), "Nxz": Decimal("50")})
        self.assertEqual(result.status, ResultStatus.OK)
        self.assertEqual(result.value, Decimal("96"))

    def test_zero_denominator_and_out_of_range(self):
        cases = (
            (QualityCheck(), {"Bjz": Decimal("800"), "Bsr": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (BlendAcceptance(), {"Bpm": Decimal("900"), "Brl": Decimal("0")}, ErrorCategory.ZERO_DENOMINATOR),
            (ScaleAcceptance(), {"Nxy": Decimal("51"), "Nxz": Decimal("50")}, ErrorCategory.OUT_OF_RANGE),
        )
        for indicator, inputs, category in cases:
            with self.subTest(indicator=indicator.indicator_id):
                result = indicator.calculate(inputs)
                self.assertEqual(result.status, ResultStatus.INVALID_INPUT)
                self.assertEqual(result.issues[0].category, category)


if __name__ == "__main__":
    unittest.main()
