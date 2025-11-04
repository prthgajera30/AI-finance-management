"""Asset schemas for request/response validation"""

from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime
from uuid import UUID
from typing import Optional

class AssetCreate(BaseModel):
    """Schema for creating a new asset"""
    symbol: str
    quantity: Decimal
    purchase_price: Decimal
    name: Optional[str] = None

class AssetUpdate(BaseModel):
    """Schema for updating an asset"""
    quantity: Optional[Decimal] = None
    purchase_price: Optional[Decimal] = None

class AssetResponse(BaseModel):
    """Schema for asset response"""
    id: UUID
    portfolio_id: UUID
    symbol: str
    name: Optional[str]
    quantity: Decimal
    purchase_price: Decimal
    created_at: datetime
    
    class Config:
        from_attributes = True
