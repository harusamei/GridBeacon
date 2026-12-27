"""Shared helpers for turbine 6.12 heat-performance indicators."""

from decimal import Decimal


def calc_main_steam_flow(dgs: Decimal, dbl: Decimal, dml: Decimal, dsl: Decimal) -> Decimal:
    """Formula (78): main steam flow derived from raw flow-balance inputs."""

    return dgs + dbl + dml + dsl


def calc_reheat_steam_flow(
    dzq: Decimal,
    dgl: Decimal,
    dgn: Decimal,
    dhe: Decimal,
    dx: Decimal,
    dzqt: Decimal,
) -> Decimal:
    """Formula (79): reheat steam flow derived from raw leakage/extraction inputs."""

    return dzq - dgl - dgn - dhe - dx - dzqt


def calc_heat_consumption(
    is_reheat: bool,
    dgs: Decimal,
    hgs: Decimal,
    hzq: Decimal,
    dbl: Decimal,
    dml: Decimal,
    dsl: Decimal,
    dgj: Decimal,
    hgj: Decimal,
    dlzr: Decimal,
    hlzr: Decimal,
    hzr: Decimal,
    dzj: Decimal,
    hzj: Decimal,
    dgl: Decimal,
    dgn: Decimal,
    dhe: Decimal,
    dx: Decimal,
    dzqt: Decimal,
) -> Decimal:
    """Formula (76)/(77): heat consumption using only raw inputs."""

    dzq = calc_main_steam_flow(dgs, dbl, dml, dsl)
    qsr = dzq * hzq - dgs * hgs + dgj * hgj

    if is_reheat:
        dzr = calc_reheat_steam_flow(dzq, dgl, dgn, dhe, dx, dzqt)
        qsr = qsr + dzr * hzr - dlzr * hlzr + dzj * hzj

    return qsr
