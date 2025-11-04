"""Portfolio optimization service using Modern Portfolio Theory"""

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from typing import Dict, List, Tuple
from app.services.market_service import MarketDataService

class OptimizationService:
    """Service for portfolio optimization"""
    
    @staticmethod
    def calculate_portfolio_stats(
        weights: np.ndarray,
        returns: pd.DataFrame
    ) -> Tuple[float, float, float]:
        """
        Calculate portfolio statistics
        Returns: (expected_return, volatility, sharpe_ratio)
        """
        # Portfolio return
        portfolio_return = np.sum(returns.mean() * weights) * 252
        
        # Portfolio volatility
        portfolio_volatility = np.sqrt(
            np.dot(weights.T, np.dot(returns.cov() * 252, weights))
        )
        
        # Sharpe ratio (assuming risk-free rate of 2%)
        risk_free_rate = 0.02
        sharpe_ratio = (portfolio_return - risk_free_rate) / portfolio_volatility
        
        return portfolio_return, portfolio_volatility, sharpe_ratio
    
    @staticmethod
    def optimize_portfolio(
        symbols: List[str],
        period: str = "1y",
        objective: str = "sharpe"
    ) -> Dict:
        """
        Optimize portfolio using Modern Portfolio Theory
        
        Args:
            symbols: List of stock symbols
            period: Historical period for data
            objective: 'sharpe' for max Sharpe ratio, 'return' for max return
        
        Returns:
            Dictionary with optimal weights and statistics
        """
        # Get historical data
        data = MarketDataService.get_multiple_symbols(symbols, period)
        
        if not data:
            raise ValueError("Could not fetch market data for symbols")
        
        # Calculate returns
        returns = pd.DataFrame({
            symbol: df['Close'].pct_change().dropna()
            for symbol, df in data.items()
        }).dropna()
        
        if returns.empty:
            raise ValueError("Insufficient data for optimization")
        
        n_assets = len(symbols)
        
        # Objective function
        def negative_sharpe(weights):
            _, volatility, sharpe = OptimizationService.calculate_portfolio_stats(
                weights, returns
            )
            return -sharpe
        
        def negative_return(weights):
            ret, _, _ = OptimizationService.calculate_portfolio_stats(
                weights, returns
            )
            return -ret
        
        # Constraints: weights sum to 1
        constraints = {'type': 'eq', 'fun': lambda x: np.sum(x) - 1}
        
        # Bounds: each weight between 0 and 1
        bounds = tuple((0, 1) for _ in range(n_assets))
        
        # Initial guess: equal weights
        initial_weights = np.array([1/n_assets] * n_assets)
        
        # Optimize
        objective_func = negative_sharpe if objective == "sharpe" else negative_return
        result = minimize(
            objective_func,
            initial_weights,
            method='SLSQP',
            bounds=bounds,
            constraints=constraints
        )
        
        if not result.success:
            raise ValueError("Optimization failed")
        
        optimal_weights = result.x
        expected_return, volatility, sharpe = OptimizationService.calculate_portfolio_stats(
            optimal_weights, returns
        )
        
        return {
            "optimal_weights": {
                symbol: float(weight)
                for symbol, weight in zip(symbols, optimal_weights)
            },
            "expected_return": float(expected_return),
            "expected_risk": float(volatility),
            "sharpe_ratio": float(sharpe),
            "improvement_percentage": 0.0  # Calculate based on current vs optimal
        }
    
    @staticmethod
    def efficient_frontier(
        symbols: List[str],
        period: str = "1y",
        n_portfolios: int = 100
    ) -> List[Dict]:
        """
        Calculate efficient frontier points
        
        Returns list of portfolios with their risk/return characteristics
        """
        # Get historical data
        data = MarketDataService.get_multiple_symbols(symbols, period)
        
        if not data:
            return []
        
        # Calculate returns
        returns = pd.DataFrame({
            symbol: df['Close'].pct_change().dropna()
            for symbol, df in data.items()
        }).dropna()
        
        if returns.empty:
            return []
        
        n_assets = len(symbols)
        results = []
        
        # Generate random portfolios
        for _ in range(n_portfolios):
            weights = np.random.random(n_assets)
            weights /= np.sum(weights)
            
            ret, vol, sharpe = OptimizationService.calculate_portfolio_stats(
                weights, returns
            )
            
            results.append({
                "return": float(ret),
                "risk": float(vol),
                "sharpe_ratio": float(sharpe)
            })
        
        return results
