"""8.2.9 余热锅炉节点温差。"""

from decimal import Decimal

from ..base import BaseIndicator
from ..models import CalculationResult, ErrorCategory, Issue, ResultStatus
from ..utils import normalize_decimal_values


class HRSGPinchedDiff(BaseIndicator):
    indicator_id = "combined_cycle.hrsg_pinched_diff"

    def _validate_inputs(self) -> tuple[Issue, ...]:
        tyz = normalize_decimal_values(self.tyz)
        tlbh = normalize_decimal_values(self.tlbh)
        if tyz is None or tlbh is None:
            return ()
        if len(tyz) != len(tlbh):
            return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="烟气温度与饱和温度数组长度必须一致"),)
        for y, s in zip(tyz, tlbh):
            if y < Decimal("-273.15") or s < Decimal("-273.15"):
                return (Issue(category=ErrorCategory.OUT_OF_RANGE, message="节点温差输入不得低于绝对零度"),)
        return ()

    def _calculate(self) -> CalculationResult:
        tyz = normalize_decimal_values(self.tyz)
        tlbh = normalize_decimal_values(self.tlbh)
        if tyz is None or tlbh is None:
            value = Decimal("NaN")
        else:
            diffs = [y - s for y, s in zip(tyz, tlbh)]
            value = min(diffs) if diffs else Decimal("NaN")
        self.output.value = value
        self.output.status = ResultStatus.OK
        self.output.issues = ()
        self.output.unit = "℃"
        self.output.description = "余热锅炉节点温差"
        return self.output


__all__ = ["HRSGPinchedDiff"]
