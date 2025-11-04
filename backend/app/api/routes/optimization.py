"""Portfolio optimization routes"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID

from app.core.database import get_db
from app.models.portfolio import Portfolio
from app.schemas.analytics import OptimizationResult
from app.api.routes.auth import get_current_user
from app.models.user import User

router = APIRouter()

@router.post("/{portfolio_id}", response_model=OptimizationResult)
async def optimize_portfolio(
    portfolio_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Run portfolio optimization using Modern Portfolio Theory"""
    portfolio = db.query(Portfolio).filter(
        Portfolio.id == portfolio_id,
        Portfolio.user_id == current_user.id
    ).first()
    
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    if not portfolio.assets:
        raise HTTPException(status_code=400, detail="Portfolio has no assets to optimize")
    
    # TODO: Implement real optimization algorithm
    # For now, return mock optimization result
    return OptimizationResult(
        optimal_weights={
            "AAPL": 0.25,
            "GOOGL": 0.20,
            "MSFT": 0.20,
            "AMZN": 0.15,
            "TSLA": 0.20
        },
        expected_return=9.2,
        expected_risk=14.5,
        sharpe_ratio=1.58,
        improvement_percentage=12.3
    )
