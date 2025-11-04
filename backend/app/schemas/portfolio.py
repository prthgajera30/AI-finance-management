"""Portfolio schemas for request/response validation"""

from pydantic import BaseModel
from datetime import datetime
from uuid import UUID
from typing import List, Optional
from app.schemas.asset import AssetResponse

class PortfolioCreate(BaseModel):
    """Schema for creating a new portfolio"""
    name: str

class PortfolioUpdate(BaseModel):
    """Schema for updating a portfolio"""
    name: Optional[str] = None

class PortfolioResponse(BaseModel):
    """Schema for portfolio response"""
    id: UUID
    user_id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
    assets: List[AssetResponse] = []
    
    class Config:
        from_attributes = True
