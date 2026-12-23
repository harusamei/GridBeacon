"""Shared data models for the GridBeacon package.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Any


class ErrorCategory(str, Enum):
    """Business-data error categories agreed for calculation results."""

    ZERO_DENOMINATOR = "分母为零"
    MISSING_DATA = "缺失数据"
    NEGATIVE_VALUE = "负值"
    INVALID_INSTRUMENT = "仪表无效"
    OUT_OF_RANGE = "超限值"
    NOT_APPLICABLE = "不适用"


class ResultStatus(str, Enum):
    """Overall outcome of an indicator calculation."""

    OK = "ok"
    INVALID_INPUT = "无效输入"
    PENDING_CONFIRMATION = "待确认"
    UNSUPPORTED = "不支持"
    INTERNAL_ERROR = "内部错误"


class Readiness(str, Enum):
    """Whether an indicator's formula and required policy are ready to run."""

    READY = "已就绪"
    FORMULA_PENDING = "公式待确认"
    POLICY_PENDING = "业务口径待确认"
    UNSUPPORTED = "不支持"


class DataQuality(str, Enum):
    """Quality state supplied by the upstream instrument or data source."""

    VALID = "有效"
    INVALID = "无效"
    MISSING = "缺失"


class Granularity(str, Enum):
    """Supported source-data granularities."""

    HOURLY = "小时"
    DAILY = "日"


@dataclass(frozen=True)
class Issue:
    """A validation or calculation issue with optional input-field context."""

    category: ErrorCategory | None
    message: str
    

@dataclass
class CalculationResult:
    """Common result returned by indicator calculations."""

    indicator_id: str
    value: Decimal = Decimal("NaN")
    unit: str = ""
    description: str | None = None
    status: ResultStatus = ResultStatus.PENDING_CONFIRMATION
    issues: tuple[Issue, ...] = ()
    period_start: datetime | None = None
    period_end: datetime | None = None

    @property
    def display_value(self) -> str:
        """Format the value to two decimal places, or return ``NaN``."""

        if self.value.is_nan():
            return "NaN"
        return format(self.value, ".2f")
