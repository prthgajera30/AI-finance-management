"""Analytics routes for portfolio metrics and risk analysis"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID

from app.core.database import get_db
from app.models.portfolio import Portfolio
from app.schemas.analytics import PortfolioMetrics, RiskAnalysis
from app.api.routes.auth import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/{portfolio_id}/metrics", response_model=PortfolioMetrics)
async def get_portfolio_metrics(
    portfolio_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get portfolio performance metrics"""
    portfolio = db.query(Portfolio).filter(
        Portfolio.id == portfolio_id,
        Portfolio.user_id == current_user.id
    ).first()
    
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    # TODO: Calculate real metrics using ML service
    # For now, return mock data
    from decimal import Decimal
    return PortfolioMetrics(
        total_value=Decimal("125000.00"),
        expected_return=8.5,
        risk_score=6.2,
        sharpe_ratio=1.45,
        beta=1.12,
        volatility=15.3
    )

@router.get("/{portfolio_id}/risk", response_model=RiskAnalysis)
async def get_risk_analysis(
    portfolio_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get detailed risk analysis"""
    portfolio = db.query(Portfolio).filter(
        Portfolio.id == portfolio_id,
        Portfolio.user_id == current_user.id
    ).first()
    
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    # TODO: Calculate real risk metrics using ML service
    return RiskAnalysis(
        var_95=-5.2,
        cvar_95=-7.8,
        volatility=15.3,
        max_drawdown=-12.5,
        beta=1.12,
        sharpe_ratio=1.45
    )
