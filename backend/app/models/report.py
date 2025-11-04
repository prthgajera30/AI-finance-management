"""Report model"""

from sqlalchemy import Column, String, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

from app.core.database import Base
from app.core.types import GUID

class Report(Base):
    __tablename__ = "reports"
    
    id = Column(GUID, primary_key=True, default=uuid.uuid4)
    portfolio_id = Column(GUID, ForeignKey("portfolios.id"), nullable=False)
    title = Column(String, nullable=False)
    summary = Column(Text)
    risk_analysis = Column(Text)
    performance = Column(Text)
    recommendations = Column(JSON)  # Store as JSON array
    generated_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    portfolio = relationship("Portfolio", back_populates="reports")
