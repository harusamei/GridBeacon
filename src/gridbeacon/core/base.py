"""Base class for all GridBeacon indicator classes."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping
from datetime import datetime
from decimal import Decimal

from .definitions import IndicatorDefinition, get_definition
from .models import (
    CalculationResult,
    DataQuality,
    ErrorCategory,
    Issue,
    Readiness,
    ResultStatus,
)

class BaseIndicator(ABC):
    """Common interface and shared validation behavior for indicators."""

    indicator_id: str
    iDef: IndicatorDefinition
    output: CalculationResult

    def __init__(self) -> None:
        
        self.iDef = get_definition(self.indicator_id)
        if not self.iDef:
            raise ValueError(f"Unknown indicator_id: {self.indicator_id}")

        # 创建指标输入属性，并设置默认值
        inputs = self.iDef.inputs
        for name, spec in inputs.items():
            val = spec.default if hasattr(spec, "default") else None
            setattr(self, name, val)
        

        self.output = CalculationResult(
            indicator_id=self.indicator_id,
            value=Decimal("NaN"),
            status=ResultStatus.PENDING_CONFIRMATION,
        )

    def __repr__(self):
        msg = f"<{self.__class__.__name__} indicator_id={self.indicator_id}>\n"
        msg += f"inputs:\n"
        for name,spec in self.iDef.inputs.items():
            desc = spec.description if hasattr(spec, "description") else ""
            req = "required" if spec.required else "optional"
            msg += f"  {name}: {desc} ({req})\n"
        return "======\n" + msg + "======\n"
    
    def validate_inputs(self, inputs: Mapping[str, object]) -> tuple[DataQuality, tuple[Issue, ...]]:
        """Return missing required input names without performing a calculation."""
        issues = []
        missing = self.iDef.validate_inputs(inputs)
        if missing:
            issues.append(Issue(category=ErrorCategory.MISSING_DATA, message=f"缺失必需输入{missing}"))
            return (DataQuality.INVALID, tuple(issues))
        
        for name, val in inputs.items():
            if name not in self.iDef.inputs:
                continue  # Ignore unknown inputs
            spec = self.iDef.inputs[name]
            # Check if the input value is of the expected type
            val_type = spec.value_type if hasattr(spec, "value_type") else Decimal
            if not isinstance(val, val_type):
                issues.append(Issue(category=ErrorCategory.INVALID_INSTRUMENT, message=f"Input '{name}' must be of type {val_type.__name__}, got {type(val).__name__}"))
            else:
                setattr(self, name, val)
        if issues:
            return (DataQuality.INVALID, tuple(issues))
        return (DataQuality.VALID, tuple())
    
    def calculate(
        self,
        inputs: Mapping[str, object],
        period_start: datetime | None = None,
        period_end: datetime | None = None,
    ) -> CalculationResult:
        """Perform the indicator calculation and return a result object."""
        self.output.period_start = period_start
        self.output.period_end = period_end
        
        """Check readiness and input validity before calling the concrete calculation method."""
        status = ResultStatus.UNSUPPORTED
        message = "指标当前不支持计算"
        if self.iDef.readiness is Readiness.FORMULA_PENDING:
            status = ResultStatus.PENDING_CONFIRMATION
            message = "指标公式待确认"
        if self.iDef.readiness is Readiness.POLICY_PENDING:
            status = ResultStatus.PENDING_CONFIRMATION
            message = "指标业务口径待确认"
        
        """ 指标未就绪，返回错误状态 """
        if self.iDef.readiness is not Readiness.READY:
            self.output.status = status
            self.output.issues = (Issue(category=ErrorCategory.NOT_APPLICABLE, message=message),)
            return self.output
        
        dataQ = self.validate_inputs(inputs)
        data_quality, issues = dataQ
        if data_quality != DataQuality.VALID:
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = issues
            return self.output
        
        return self._calculate()
        

    @abstractmethod
    def _calculate(self) -> CalculationResult:
        """Implement the indicator formula in the concrete indicator class."""

        raise NotImplementedError
