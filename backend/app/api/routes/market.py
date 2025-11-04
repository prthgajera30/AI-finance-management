"""Market data routes"""

from fastapi import APIRouter, HTTPException

router = APIRouter()

@router.get("/{symbol}")
async def get_market_data(symbol: str):
    """Get current market data for a symbol"""
    # TODO: Integrate with real market data API (yfinance, Alpha Vantage, etc.)
    # For now, return mock data
    return {
        "symbol": symbol.upper(),
        "name": f"{symbol.upper()} Inc.",
        "price": 150.25,
        "change": 2.15,
        "change_percent": 1.45,
        "volume": 1000000,
        "market_cap": 2500000000
    }

@router.get("/{symbol}/history")
async def get_historical_data(symbol: str, period: str = "1y"):
    """Get historical market data for a symbol"""
    # TODO: Integrate with real market data API
    # For now, return mock historical data
    return {
        "symbol": symbol.upper(),
        "period": period,
        "data": [
            {"date": "2024-01-01", "close": 145.20},
            {"date": "2024-02-01", "close": 148.50},
            {"date": "2024-03-01", "close": 150.25}
        ]
    }
