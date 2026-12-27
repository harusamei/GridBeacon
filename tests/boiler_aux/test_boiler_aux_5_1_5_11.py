from decimal import Decimal

from gridbeacon.core.boiler_aux import (
    InducedFan, ForcedDraftFan, PrimaryFan, SealAirFan, CoalMill,
    CoalFeeder, PulverizingSystem, FurnaceWaterCirculationPump,
    AshDustRemovalSystem, Desulfurization, Sootblower,
)


def test_induced_fan():
    r = InducedFan().calculate({"Wyf": Decimal("100"), "DL": Decimal("10"), "Wf": Decimal("1000")})
    assert r.value == Decimal("10")


def test_ratio_indicators():
    cases = [
        (ForcedDraftFan, {"Wsf": Decimal("100"), "DL": Decimal("10"), "Wf": Decimal("1000")}, "10"),
        (PrimaryFan, {"Wpf": Decimal("50"), "Bm": Decimal("10"), "Wf": Decimal("1000")}, "5"),
        (SealAirFan, {"Wmf": Decimal("20"), "Bm": Decimal("10"), "Wf": Decimal("1000")}, "2"),
        (CoalMill, {"Wmm": Decimal("30"), "Bm": Decimal("10"), "Wf": Decimal("1000")}, "3"),
        (CoalFeeder, {"Wgm": Decimal("40"), "Bm": Decimal("10"), "Wf": Decimal("1000")}, "4"),
        (PulverizingSystem, {"Wzf": Decimal("140"), "Bm": Decimal("10"), "Wf": Decimal("1000")}, "14"),
        (FurnaceWaterCirculationPump, {"Wlx": Decimal("25"), "DL": Decimal("10"), "Wf": Decimal("1000")}, "2.5"),
        (AshDustRemovalSystem, {"Wch": Decimal("60"), "Bm": Decimal("10"), "Wf": Decimal("1000")}, "6"),
    ]
    for cls, inputs, expected in cases:
        r = cls().calculate(inputs)
        assert r.value == Decimal(expected), (cls.__name__, r)


def test_power_rates_and_sootblower():
    from gridbeacon.core.boiler_aux import (
        InducedFanPowerRate, ForcedDraftFanPowerRate, PrimaryFanPowerRate,
        SealAirFanPowerRate, CoalMillPowerRate, CoalFeederPowerRate,
        PulverizingSystemPowerRate, FurnaceWaterCirculationPumpPowerRate,
        AshDustRemovalSystemPowerRate,
    )

    cases = [
        (InducedFanPowerRate, {"Wyf": Decimal("100"), "Wf": Decimal("1000")}, "10"),
        (ForcedDraftFanPowerRate, {"Wsf": Decimal("100"), "Wf": Decimal("1000")}, "10"),
        (PrimaryFanPowerRate, {"Wpf": Decimal("50"), "Wf": Decimal("1000")}, "5"),
        (SealAirFanPowerRate, {"Wmf": Decimal("20"), "Wf": Decimal("1000")}, "2"),
        (CoalMillPowerRate, {"Wmm": Decimal("30"), "Wf": Decimal("1000")}, "3"),
        (CoalFeederPowerRate, {"Wgm": Decimal("40"), "Wf": Decimal("1000")}, "4"),
        (PulverizingSystemPowerRate, {"Wzf": Decimal("140"), "Wf": Decimal("1000")}, "14"),
        (FurnaceWaterCirculationPumpPowerRate, {"Wlx": Decimal("25"), "Wf": Decimal("1000")}, "2.5"),
        (AshDustRemovalSystemPowerRate, {"Wch": Decimal("60"), "Wf": Decimal("1000")}, "6"),
    ]
    for cls, inputs, expected in cases:
        assert cls().calculate(inputs).value == Decimal(expected)

    assert Desulfurization().calculate({"Wtl": Decimal("80"), "Wf": Decimal("1000")}).value == Decimal("8")
    assert Sootblower().calculate({"Nzc": Decimal("90"), "Nyc": Decimal("100")}).value == Decimal("90")
