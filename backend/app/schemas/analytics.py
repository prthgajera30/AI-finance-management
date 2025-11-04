"""Analytics schemas for portfolio metrics and risk analysis"""

from pydantic import BaseModel
from decimal import Decimal
from typing import List

class PortfolioMetrics(BaseModel):
    """Schema for portfolio performance metrics"""
    total_value: Decimal
    expected_return: float
    risk_score: float
    sharpe_ratio: float
    beta: float
    volatility: float

class ChartData(BaseModel):
    """Schema for chart data points"""
    date: str
    value: float
    benchmark: float

class RiskAnalysis(BaseModel):
    """Schema for risk analysis metrics"""
    var_95: float  # Value at Risk at 95% confidence
    cvar_95: float  # Conditional Value at Risk
    volatility: float
    max_drawdown: float
    beta: float
    sharpe_ratio: float

class OptimizationResult(BaseModel):
    """Schema for portfolio optimization results"""
    optimal_weights: dict[str, float]
    expected_return: float
    expected_risk: float
    sharpe_ratio: float
    improvement_percentage: float
