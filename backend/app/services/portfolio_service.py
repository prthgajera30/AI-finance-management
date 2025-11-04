"""Portfolio business logic service"""

from sqlalchemy.orm import Session
from typing import List, Dict
from uuid import UUID
from decimal import Decimal

from app.models.portfolio import Portfolio
from app.models.asset import Asset
from app.services.analytics_service import AnalyticsService
from app.services.market_service import MarketDataService

class PortfolioService:
    """Service for portfolio business logic"""
    
    @staticmethod
    def calculate_portfolio_value(portfolio: Portfolio) -> Decimal:
        """Calculate total portfolio value based on current market prices"""
        total_value = Decimal("0")
        
        for asset in portfolio.assets:
            current_price = MarketDataService.get_current_price(asset.symbol)
            if current_price:
                asset_value = Decimal(str(current_price)) * asset.quantity
                total_value += asset_value
        
        return total_value
    
    @staticmethod
    def get_asset_allocation(portfolio: Portfolio) -> List[Dict]:
        """Calculate allocation percentage for each asset"""
        total_value = PortfolioService.calculate_portfolio_value(portfolio)
        
        if total_value == 0:
            return []
        
        allocations = []
        for asset in portfolio.assets:
            current_price = MarketDataService.get_current_price(asset.symbol)
            if current_price:
                asset_value = Decimal(str(current_price)) * asset.quantity
                percentage = float((asset_value / total_value) * 100)
                
                allocations.append({
                    "symbol": asset.symbol,
                    "name": asset.name or asset.symbol,
                    "value": float(asset_value),
                    "allocation": round(percentage, 2)
                })
        
        return allocations
    
    @staticmethod
    def get_portfolio_metrics(portfolio: Portfolio) -> Dict:
        """Get comprehensive portfolio metrics"""
        if not portfolio.assets:
            return AnalyticsService._get_default_metrics()
        
        # Get symbols and weights
        symbols = [asset.symbol for asset in portfolio.assets]
        total_value = PortfolioService.calculate_portfolio_value(portfolio)
        
        weights = {}
        for asset in portfolio.assets:
            current_price = MarketDataService.get_current_price(asset.symbol)
            if current_price and total_value > 0:
                asset_value = Decimal(str(current_price)) * asset.quantity
                weights[asset.symbol] = float(asset_value / total_value)
        
        # Calculate metrics
        return AnalyticsService.calculate_portfolio_metrics(
            symbols=symbols,
            weights=weights,
            period="1y"
        )
    
    @staticmethod
    def get_portfolio_performance(
        portfolio: Portfolio,
        period: str = "1y"
    ) -> List[Dict]:
        """Get historical performance data"""
        if not portfolio.assets:
            return []
        
        symbols = [asset.symbol for asset in portfolio.assets]
        data = MarketDataService.get_multiple_symbols(symbols, period)
        
        if not data:
            return []
        
        # Get current weights
        total_value = PortfolioService.calculate_portfolio_value(portfolio)
        weights = {}
        
        for asset in portfolio.assets:
            current_price = MarketDataService.get_current_price(asset.symbol)
            if current_price and total_value > 0:
                asset_value = Decimal(str(current_price)) * asset.quantity
                weights[asset.symbol] = float(asset_value / total_value)
        
        # Calculate weighted portfolio performance
        performance_data = []
        # This would need more sophisticated calculation with historical prices
        # For now, return empty list
        
        return performance_data
    
    @staticmethod
    def validate_asset_addition(
        portfolio: Portfolio,
        symbol: str,
        quantity: Decimal
    ) -> tuple[bool, str]:
        """
        Validate if adding an asset is appropriate
        
        Returns: (is_valid, message)
        """
        # Check if asset already exists
        existing = next(
            (asset for asset in portfolio.assets if asset.symbol == symbol),
            None
        )
        
        if existing:
            return False, f"Asset {symbol} already exists in portfolio"
        
        # Check if symbol is valid
        price = MarketDataService.get_current_price(symbol)
        if price is None:
            return False, f"Could not fetch price for symbol {symbol}"
        
        # Check quantity is positive
        if quantity <= 0:
            return False, "Quantity must be positive"
        
        return True, "Valid"
    
    @staticmethod
    def get_risk_warnings(portfolio: Portfolio) -> List[str]:
        """Generate risk warnings for portfolio"""
        warnings = []
        
        if not portfolio.assets:
            warnings.append("Portfolio is empty")
            return warnings
        
        # Check concentration risk
        allocations = PortfolioService.get_asset_allocation(portfolio)
        for alloc in allocations:
            if alloc['allocation'] > 30:
                warnings.append(
                    f"High concentration in {alloc['symbol']} ({alloc['allocation']:.1f}%)"
                )
        
        # Check portfolio metrics
        metrics = PortfolioService.get_portfolio_metrics(portfolio)
        
        if metrics['risk_score'] > 7:
            warnings.append("Portfolio has high risk score")
        
        if metrics['sharpe_ratio'] < 0.5:
            warnings.append("Low risk-adjusted returns (Sharpe ratio < 0.5)")
        
        if abs(metrics['max_drawdown']) > 20:
            warnings.append(
                f"Significant historical drawdown ({abs(metrics['max_drawdown']):.1f}%)"
            )
        
        return warnings
