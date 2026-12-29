"""6.12.3 热耗量计算所需的共享中间指标方法。"""

from decimal import Decimal


def calculate_main_steam_flow(
    Dgs: Decimal,
    Dbl: Decimal,
    Dml: Decimal,
    Dsl: Decimal,
    Dgj: Decimal,
) -> Decimal:
    """按公式（78）计算汽轮机主蒸汽流量 Dzq。"""

    return Dgs - Dbl - Dml - Dsl + Dgj


def calculate_reheat_steam_flow(
    Dzq: Decimal,
    Dgl: Decimal,
    Dgn: Decimal,
    Dhe: Decimal,
    Dx: Decimal,
    Dzj: Decimal,
    Dzqt: Decimal,
) -> Decimal:
    """按公式（79）计算汽轮机再热蒸汽流量 Dzr。"""

    return Dzq - Dgl - Dgn - Dhe - Dx + Dzj - Dzqt
