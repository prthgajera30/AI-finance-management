"""Analytics and risk calculation service"""

import numpy as np
import pandas as pd
from typing import Dict, List
from decimal import Decimal
from app.services.market_service import MarketDataService

class AnalyticsService:
    """Service for portfolio analytics and risk metrics"""
    
    @staticmethod
    def calculate_var(returns: pd.Series, confidence: float = 0.95) -> float:
        """
        Calculate Value at Risk (VaR)
        
        Args:
            returns: Series of returns
            confidence: Confidence level (default 95%)
        
        Returns:
            VaR as a percentage
        """
        if returns.empty:
            return 0.0
        
        var = np.percentile(returns, (1 - confidence) * 100)
        return float(var * 100)
    
    @staticmethod
    def calculate_cvar(returns: pd.Series, confidence: float = 0.95) -> float:
        """
        Calculate Conditional Value at Risk (CVaR/Expected Shortfall)
        
        Args:
            returns: Series of returns
            confidence: Confidence level (default 95%)
        
        Returns:
            CVaR as a percentage
        """
        if returns.empty:
            return 0.0
        
        var = np.percentile(returns, (1 - confidence) * 100)
        cvar = returns[returns <= var].mean()
        return float(cvar * 100)
    
    @staticmethod
    def calculate_volatility(returns: pd.Series, annualize: bool = True) -> float:
        """
        Calculate volatility (standard deviation of returns)
        
        Args:
            returns: Series of returns
            annualize: Whether to annualize the volatility
        
        Returns:
            Volatility as a percentage
        """
        if returns.empty:
            return 0.0
        
        volatility = returns.std()
        if annualize:
            volatility *= np.sqrt(252)  # Annualize assuming 252 trading days
        
        return float(volatility * 100)
    
    @staticmethod
    def calculate_sharpe_ratio(
        returns: pd.Series,
        risk_free_rate: float = 0.02
    ) -> float:
        """
        Calculate Sharpe ratio
        
        Args:
            returns: Series of returns
            risk_free_rate: Risk-free rate (default 2%)
        
        Returns:
            Sharpe ratio
        """
        if returns.empty:
            return 0.0
        
        excess_returns = returns.mean() * 252 - risk_free_rate
        volatility = returns.std() * np.sqrt(252)
        
        if volatility == 0:
            return 0.0
        
        return float(excess_returns / volatility)
    
    @staticmethod
    def calculate_beta(
        asset_returns: pd.Series,
        market_returns: pd.Series
    ) -> float:
        """
        Calculate beta (systematic risk)
        
        Args:
            asset_returns: Returns of the asset/portfolio
            market_returns: Returns of the market benchmark
        
        Returns:
            Beta value
        """
        if asset_returns.empty or market_returns.empty:
            return 1.0
        
        # Align the series
        combined = pd.DataFrame({
            'asset': asset_returns,
            'market': market_returns
        }).dropna()
        
        if combined.empty or len(combined) < 2:
            return 1.0
        
        covariance = combined['asset'].cov(combined['market'])
        market_variance = combined['market'].var()
        
        if market_variance == 0:
            return 1.0
        
        beta = covariance / market_variance
        return float(beta)
    
    @staticmethod
    def calculate_max_drawdown(prices: pd.Series) -> float:
        """
        Calculate maximum drawdown
        
        Args:
            prices: Series of prices
        
        Returns:
            Maximum drawdown as a percentage
        """
        if prices.empty:
            return 0.0
        
        cumulative = (1 + prices.pct_change()).cumprod()
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max
        
        max_dd = drawdown.min()
        return float(max_dd * 100)
    
    @staticmethod
    def calculate_portfolio_metrics(
        symbols: List[str],
        weights: Dict[str, float],
        period: str = "1y",
        benchmark: str = "SPY"
    ) -> Dict:
        """
        Calculate comprehensive portfolio metrics
        
        Args:
            symbols: List of portfolio symbols
            weights: Dictionary of symbol weights
            period: Historical period
            benchmark: Market benchmark symbol
        
        Returns:
            Dictionary of portfolio metrics
        """
        # Get historical data
        data = MarketDataService.get_multiple_symbols(symbols, period)
        
        if not data:
            return AnalyticsService._get_default_metrics()
        
        # Calculate portfolio returns
        returns = pd.DataFrame({
            symbol: df['Close'].pct_change().dropna()
            for symbol, df in data.items()
        }).dropna()
        
        if returns.empty:
            return AnalyticsService._get_default_metrics()
        
        # Weight the returns
        portfolio_weights = np.array([weights.get(symbol, 0) for symbol in returns.columns])
        portfolio_returns = (returns * portfolio_weights).sum(axis=1)
        
        # Get benchmark returns
        benchmark_data = MarketDataService.get_historical_data(benchmark, period)
        benchmark_returns = benchmark_data['Close'].pct_change().dropna() if not benchmark_data.empty else pd.Series()
        
        # Calculate current portfolio value
        total_value = Decimal("0")
        for symbol in symbols:
            price = MarketDataService.get_current_price(symbol)
            if price:
                total_value += Decimal(str(price)) * Decimal(str(weights.get(symbol, 0)))
        
        # Calculate metrics
        return {
            "total_value": total_value,
            "expected_return": float(portfolio_returns.mean() * 252 * 100),
            "risk_score": min(10, max(1, AnalyticsService.calculate_volatility(portfolio_returns) / 2)),
            "sharpe_ratio": AnalyticsService.calculate_sharpe_ratio(portfolio_returns),
            "beta": AnalyticsService.calculate_beta(portfolio_returns, benchmark_returns),
            "volatility": AnalyticsService.calculate_volatility(portfolio_returns),
            "var_95": AnalyticsService.calculate_var(portfolio_returns),
            "cvar_95": AnalyticsService.calculate_cvar(portfolio_returns),
            "max_drawdown": AnalyticsService.calculate_max_drawdown(
                pd.Series((returns * portfolio_weights).sum(axis=1).values)
            )
        }
    
    @staticmethod
    def _get_default_metrics() -> Dict:
        """Return default metrics when data is unavailable"""
        return {
            "total_value": Decimal("0"),
            "expected_return": 0.0,
            "risk_score": 5.0,
            "sharpe_ratio": 0.0,
            "beta": 1.0,
            "volatility": 0.0,
            "var_95": 0.0,
            "cvar_95": 0.0,
            "max_drawdown": 0.0
        }
