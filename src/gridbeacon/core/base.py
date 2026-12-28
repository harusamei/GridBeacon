"""Base class for all GridBeacon indicator classes."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping
from datetime import datetime
from decimal import Decimal

from .definitions import IndicatorDefinition, get_definition
from .models import (
    CalculationResult,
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
        if not getattr(self, "indicator_id", None):
            raise ValueError("indicator_id is required")

        try:
            self.iDef = get_definition(self.indicator_id)
        except KeyError as exc:
            raise ValueError(f"Unknown indicator_id: {self.indicator_id}") from exc
        
        """设置输入变量并初始化"""
        for name, spec in self.iDef.inputs.items():
            setattr(self, name, spec.default)

        self.output = CalculationResult(
            indicator_id=self.indicator_id
        )

    def __repr__(self):
        msg = f"<{self.__class__.__name__} indicator_id={self.indicator_id}>\n"
        msg += f"inputs:\n"
        for name,spec in self.iDef.inputs.items():
            desc = spec.description
            req = "required" if spec.required else "optional"
            msg += f"  {name}: {desc} ({req})\n"
        return "======\n" + msg + "======\n"

    def validate_inputs(self, inputs: Mapping[str, object] | None = None) -> tuple[Issue, ...]:
        """Return missing required input names without performing a calculation."""

        issues = []
        if inputs is None:
            inputs = {}

        def_inputs = self.iDef.inputs
        for name, spec in def_inputs.items():
            setattr(self, name, spec.default)  # Reset inputs to default values or None before validation

        for name, spec in def_inputs.items():
            if spec.required:
                if name not in inputs:
                    issues.append(Issue(category=ErrorCategory.MISSING_DATA, message=f"缺失必需输入 {name}"))
                elif inputs[name] is None:
                    issues.append(Issue(category=ErrorCategory.MISSING_DATA, message=f"输入 {name} 缺失或无效"))
            
        for name, val in inputs.items():
            if name not in self.iDef.inputs:
                continue  # Ignore unknown inputs
            spec = self.iDef.inputs[name]
            # Check if the input value is of the expected type
            val_type = spec.value_type
            if val is None:     # Handle None values for optional inputs
                continue
            if not isinstance(val, val_type):
                issues.append(Issue(category=ErrorCategory.INVALID_INSTRUMENT, message=f"Input '{name}' must be of type {val_type.__name__}, got {type(val).__name__}"))
            else:
                setattr(self, name, val) # Set the validated input value as an attribute of the indicator instance

        if issues:
            return tuple(issues)

        return self._validate_inputs()  # Call the concrete class's validation method
    
    def calculate(
        self,
        inputs: Mapping[str, object] | None = None,
        period_start: datetime | None = None,
        period_end: datetime | None = None,
    ) -> CalculationResult:
        """Perform the indicator calculation and return a result object."""
        
        self.reset_output()
        self.output.period_start = period_start
        self.output.period_end = period_end

        status = ResultStatus.UNSUPPORTED
        message = "指标当前不支持计算"

        """Check readiness and input validity before calling the concrete calculation method."""
        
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
        
        issues = self.validate_inputs(inputs)
        if issues:
            self.output.status = ResultStatus.INVALID_INPUT
            self.output.issues = issues
            return self.output
        
        return self._calculate()
        
    def notes(self) -> tuple[str, ...]:
        """返回计算方法中的特别说明、口径或扣除项."""
        return ()
    
    @abstractmethod
    def _calculate(self) -> CalculationResult:
        """Implement the indicator formula in the concrete indicator class."""

        raise NotImplementedError
    
    @abstractmethod
    def _validate_inputs(self) -> tuple[Issue, ...]:
        """Validate the concrete indicator's inputs and return any issues found."""

        raise NotImplementedError
    
    def reset_output(self) -> None:
        """Reset calculation output before a new public calculate call."""
        self.output.period_start = None
        self.output.period_end = None
        self.output.value = Decimal("NaN")
        self.output.unit = ""
        self.output.description = ""
        self.output.status = ResultStatus.PENDING_CONFIRMATION
        self.output.issues = ()
