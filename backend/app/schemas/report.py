"""Report schemas for request/response validation"""

from pydantic import BaseModel
from datetime import datetime
from uuid import UUID
from typing import List

class ReportCreate(BaseModel):
    """Schema for creating a new report"""
    portfolio_id: UUID

class ReportResponse(BaseModel):
    """Schema for report response"""
    id: UUID
    portfolio_id: UUID
    title: str
    summary: str
    risk_analysis: str
    performance: str
    recommendations: List[str]
    generated_at: datetime
    
    class Config:
        from_attributes = True
