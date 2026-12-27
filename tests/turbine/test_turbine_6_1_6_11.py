from decimal import Decimal

from gridbeacon.core.turbine import (
    MainSteamFlow, MainSteamPressure, MainSteamTemperature,
    ReheatPressure, ReheatTemperature, ReheatPressureLoss,
    FinalFeedwaterTemperature, FinalFeedwaterFlow,
    CondenserVacuum, ExhaustTemperature, VacuumSeal,
)


def test_main_steam_measurements():
    assert MainSteamFlow().calculate({"Dzq": (Decimal("100"), Decimal("150"))}).value == Decimal("250")
    assert MainSteamPressure().calculate({"pzq": (Decimal("16"), Decimal("18"))}).value == Decimal("17")
    assert MainSteamTemperature().calculate({"tzq": (Decimal("535"), Decimal("545"))}).value == Decimal("540")


def test_reheat_and_feedwater():
    assert ReheatPressure().calculate({"pzr": (Decimal("3.4"), Decimal("3.6"))}).value == Decimal("3.5")
    assert ReheatTemperature().calculate({"tzr": (Decimal("535"), Decimal("545"))}).value == Decimal("540")
    assert ReheatPressureLoss().calculate({"plzr": Decimal("4"), "pzr": Decimal("3.6")}).value == Decimal("10")
    assert FinalFeedwaterTemperature().calculate({"tgs": Decimal("290")}).value == Decimal("290")
    assert FinalFeedwaterFlow().calculate({"Dgs": (Decimal("500"), Decimal("500"))}).value == Decimal("1000")


def test_vacuum_and_exhaust():
    assert CondenserVacuum().calculate({"pby": Decimal("5"), "pdq": Decimal("100")}).value == Decimal("95")
    assert ExhaustTemperature().calculate({"tpx": (Decimal("35"), Decimal("37"))}).value == Decimal("36")


def test_vacuum_seal():
    result = VacuumSeal().calculate({"vacuum_drop": Decimal("1500"), "test_time": Decimal("5")})
    assert result.value == Decimal("300")
