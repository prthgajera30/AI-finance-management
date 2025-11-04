"""Report generation routes"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.core.database import get_db
from app.models.portfolio import Portfolio
from app.models.report import Report
from app.schemas.report import ReportCreate, ReportResponse
from app.api.routes.auth import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=List[ReportResponse])
async def list_reports(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List all user reports"""
    # Get all portfolios for this user
    portfolios = db.query(Portfolio).filter(Portfolio.user_id == current_user.id).all()
    portfolio_ids = [p.id for p in portfolios]
    
    # Get all reports for these portfolios
    reports = db.query(Report).filter(Report.portfolio_id.in_(portfolio_ids)).all()
    return reports

@router.post("/", response_model=ReportResponse, status_code=status.HTTP_201_CREATED)
async def generate_report(
    report_data: ReportCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Generate a new report for a portfolio"""
    # Verify portfolio ownership
    portfolio = db.query(Portfolio).filter(
        Portfolio.id == report_data.portfolio_id,
        Portfolio.user_id == current_user.id
    ).first()
    
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    # TODO: Generate real report using ML service
    # For now, create mock report
    report = Report(
        portfolio_id=report_data.portfolio_id,
        title=f"Portfolio Analysis Report - {portfolio.name}",
        summary="Your portfolio is well-diversified with a balanced risk-return profile.",
        risk_analysis="VaR: -5.2%, CVaR: -7.8%, Volatility: 15.3%",
        performance="YTD Return: +12.5%, Sharpe Ratio: 1.45",
        recommendations=["Consider reducing tech sector exposure", "Add more defensive stocks"]
    )
    
    db.add(report)
    db.commit()
    db.refresh(report)
    return report

@router.get("/{report_id}", response_model=ReportResponse)
async def get_report(
    report_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific report"""
    report = db.query(Report).filter(Report.id == report_id).first()
    
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    
    # Verify user owns the portfolio
    portfolio = db.query(Portfolio).filter(
        Portfolio.id == report.portfolio_id,
        Portfolio.user_id == current_user.id
    ).first()
    
    if not portfolio:
        raise HTTPException(status_code=403, detail="Access denied")
    
    return report
