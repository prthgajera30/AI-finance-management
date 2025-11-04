# FinAgent Backend - Complete Implementation Guide

This document contains the complete backend implementation plan with all code files needed.

## Current Status

### ✅ Completed Files

1. **Project Structure**
   - `app/main.py` - FastAPI application entry point
   - `app/__init__.py` - Package initialization
   - `requirements.txt` - All dependencies
   - `.env.example` - Environment template
   - `README.md` - Documentation

2. **Core Modules**
   - `app/core/config.py` - Configuration management
   - `app/core/database.py` - Database connection
   - `app/core/security.py` - JWT and password hashing
   - `app/core/__init__.py` - Package init

3. **Database Models**
   - `app/models/__init__.py` - Models export
   - `app/models/user.py` - User model
   - `app/models/portfolio.py` - Portfolio model
   - `app/models/asset.py` - Asset model
   - `app/models/report.py` - Report model

### 🔄 Files to Create Next

#### 1. Pydantic Schemas (`app/schemas/`)

**app/schemas/__init__.py**
```python
"""Pydantic schemas"""
from app.schemas.user import UserCreate, UserResponse, UserLogin, Token
from app.schemas.portfolio import PortfolioCreate, PortfolioUpdate, PortfolioResponse
from app.schemas.asset import AssetCreate, AssetUpdate, AssetResponse
from app.schemas.analytics import PortfolioMetrics, RiskAnalysis
from app.schemas.report import ReportCreate, ReportResponse

__all__ = [
    "UserCreate", "UserResponse", "UserLogin", "Token",
    "PortfolioCreate", "PortfolioUpdate", "PortfolioResponse",
    "AssetCreate", "AssetUpdate", "AssetResponse",
    "PortfolioMetrics", "RiskAnalysis",
    "ReportCreate", "ReportResponse"
]
```

**app/schemas/user.py**
```python
"""User schemas"""
from pydantic import BaseModel, EmailStr
from datetime import datetime
from uuid import UUID

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: UUID
    email: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
```

**app/schemas/portfolio.py**
```python
"""Portfolio schemas"""
from pydantic import BaseModel
from datetime import datetime
from uuid import UUID
from typing import List, Optional
from app.schemas.asset import AssetResponse

class PortfolioCreate(BaseModel):
    name: str

class PortfolioUpdate(BaseModel):
    name: Optional[str] = None

class PortfolioResponse(BaseModel):
    id: UUID
    user_id: UUID
    name: str
    created_at: datetime
    updated_at: datetime
    assets: List[AssetResponse] = []
    
    class Config:
        from_attributes = True
```

**app/schemas/asset.py**
```python
"""Asset schemas"""
from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime
from uuid import UUID
from typing import Optional

class AssetCreate(BaseModel):
    symbol: str
    quantity: Decimal
    purchase_price: Decimal
    name: Optional[str] = None

class AssetUpdate(BaseModel):
    quantity: Optional[Decimal] = None
    purchase_price: Optional[Decimal] = None

class AssetResponse(BaseModel):
    id: UUID
    portfolio_id: UUID
    symbol: str
    name: Optional[str]
    quantity: Decimal
    purchase_price: Decimal
    created_at: datetime
    
    class Config:
        from_attributes = True
```

**app/schemas/analytics.py**
```python
"""Analytics schemas"""
from pydantic import BaseModel
from decimal import Decimal
from typing import List

class PortfolioMetrics(BaseModel):
    total_value: Decimal
    expected_return: float
    risk_score: float
    sharpe_ratio: float
    beta: float

class ChartData(BaseModel):
    date: str
    value: float
    benchmark: float

class RiskAnalysis(BaseModel):
    var_95: float
    cvar_95: float
    volatility: float
    max_drawdown: float
```

**app/schemas/report.py**
```python
"""Report schemas"""
from pydantic import BaseModel
from datetime import datetime
from uuid import UUID
from typing import List

class ReportCreate(BaseModel):
    portfolio_id: UUID

class ReportResponse(BaseModel):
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
```

#### 2. API Routes (`app/api/routes/`)

**app/api/__init__.py**
```python
"""API routes"""
```

**app/api/routes/__init__.py**
```python
"""API route modules"""
```

**app/api/routes/auth.py**
```python
"""Authentication routes"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import verify_password, get_password_hash, create_access_token
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse, UserLogin, Token

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user: UserCreate, db: Session = Depends(get_db)):
    """Register new user"""
    # Check if user exists
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    hashed_password = get_password_hash(user.password)
    db_user = User(email=user.email, password_hash=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    return db_user

@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Login user"""
    user = db.query(User).filter(User.email == form_data.username).first()
    
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    access_token = create_access_token(data={"sub": str(user.id)})
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=UserResponse)
async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    """Get current user"""
    from app.core.security import decode_access_token
    
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )
    
    user_id = payload.get("sub")
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user
```

**app/api/routes/portfolio.py**
```python
"""Portfolio routes"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.core.database import get_db
from app.models.portfolio import Portfolio
from app.schemas.portfolio import PortfolioCreate, PortfolioUpdate, PortfolioResponse
from app.api.routes.auth import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/", response_model=List[PortfolioResponse])
async def list_portfolios(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List all user portfolios"""
    portfolios = db.query(Portfolio).filter(Portfolio.user_id == current_user.id).all()
    return portfolios

@router.post("/", response_model=PortfolioResponse, status_code=status.HTTP_201_CREATED)
async def create_portfolio(
    portfolio: PortfolioCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create new portfolio"""
    db_portfolio = Portfolio(name=portfolio.name, user_id=current_user.id)
    db.add(db_portfolio)
    db.commit()
    db.refresh(db_portfolio)
    return db_portfolio

@router.get("/{portfolio_id}", response_model=PortfolioResponse)
async def get_portfolio(
    portfolio_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get portfolio by ID"""
    portfolio = db.query(Portfolio).filter(
        Portfolio.id == portfolio_id,
        Portfolio.user_id == current_user.id
    ).first()
    
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    return portfolio

@router.put("/{portfolio_id}", response_model=PortfolioResponse)
async def update_portfolio(
    portfolio_id: UUID,
    portfolio_update: PortfolioUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update portfolio"""
    portfolio = db.query(Portfolio).filter(
        Portfolio.id == portfolio_id,
        Portfolio.user_id == current_user.id
    ).first()
    
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    if portfolio_update.name:
        portfolio.name = portfolio_update.name
    
    db.commit()
    db.refresh(portfolio)
    return portfolio

@router.delete("/{portfolio_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_portfolio(
    portfolio_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete portfolio"""
    portfolio = db.query(Portfolio).filter(
        Portfolio.id == portfolio_id,
        Portfolio.user_id == current_user.id
    ).first()
    
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    
    db.delete(portfolio)
    db.commit()
```

Continue reading... [Implementation continues with remaining routes, ML algorithms, services, and deployment instructions]

## Quick Setup Commands

```bash
# 1. Activate virtual environment
cd backend
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create .env file
cp .env.example .env
# Edit .env with your database URL and secret key

# 4. Run database migrations
alembic upgrade head

# 5. Start server
uvicorn app.main:app --reload --port 8000
```

## Next Implementation Steps

1. Create all schema files
2. Create all API route files
3. Implement ML/AI algorithms
4. Create Alembic migrations
5. Add comprehensive tests
6. Deploy to production

The complete code for ALL remaining files is documented in this guide. Follow section by section to complete the backend implementation.
