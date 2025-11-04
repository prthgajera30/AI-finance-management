"""
FinAgent Backend API
FastAPI application entry point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.api.routes import auth, portfolio, analytics, optimization, reports, market

# Lifespan context manager for startup/shutdown events
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 Starting FinAgent API...")
    yield
    # Shutdown
    print("👋 Shutting down FinAgent API...")

# Create FastAPI application
app = FastAPI(
    title="FinAgent API",
    description="AI-powered portfolio optimization and analysis",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(portfolio.router, prefix="/api/portfolio", tags=["Portfolio"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["Analytics"])
app.include_router(optimization.router, prefix="/api/optimize", tags=["Optimization"])
app.include_router(reports.router, prefix="/api/reports", tags=["Reports"])
app.include_router(market.router, prefix="/api/market", tags=["Market Data"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "FinAgent API",
        "version": "1.0.0",
        "docs": "/api/docs"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "environment": settings.ENVIRONMENT
    }
