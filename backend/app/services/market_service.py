"""Market data service using yfinance"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Optional

class MarketDataService:
    """Service for fetching market data"""
    
    @staticmethod
    def get_current_price(symbol: str) -> Optional[float]:
        """Get current price for a symbol"""
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period="1d")
            if not data.empty:
                return float(data['Close'].iloc[-1])
            return None
        except Exception as e:
            print(f"Error fetching price for {symbol}: {e}")
            return None
    
    @staticmethod
    def get_historical_data(
        symbol: str,
        period: str = "1y"
    ) -> pd.DataFrame:
        """Get historical price data"""
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period=period)
            return data
        except Exception as e:
            print(f"Error fetching historical data for {symbol}: {e}")
            return pd.DataFrame()
    
    @staticmethod
    def get_multiple_symbols(
        symbols: List[str],
        period: str = "1y"
    ) -> Dict[str, pd.DataFrame]:
        """Get historical data for multiple symbols"""
        result = {}
        for symbol in symbols:
            data = MarketDataService.get_historical_data(symbol, period)
            if not data.empty:
                result[symbol] = data
        return result
    
    @staticmethod
    def get_returns(symbol: str, period: str = "1y") -> pd.Series:
        """Calculate returns for a symbol"""
        data = MarketDataService.get_historical_data(symbol, period)
        if data.empty:
            return pd.Series()
        
        returns = data['Close'].pct_change().dropna()
        return returns
    
    @staticmethod
    def get_symbol_info(symbol: str) -> Dict:
        """Get basic information about a symbol"""
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            return {
                "symbol": symbol,
                "name": info.get("longName", symbol),
                "sector": info.get("sector", "Unknown"),
                "industry": info.get("industry", "Unknown"),
                "market_cap": info.get("marketCap", 0),
                "currency": info.get("currency", "USD")
            }
        except Exception as e:
            print(f"Error fetching info for {symbol}: {e}")
            return {
                "symbol": symbol,
                "name": symbol,
                "sector": "Unknown",
                "industry": "Unknown",
                "market_cap": 0,
                "currency": "USD"
            }
