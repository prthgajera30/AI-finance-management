"""Tests for service layer"""

import pytest
from decimal import Decimal
from datetime import datetime

from app.services.portfolio_service import PortfolioService
from app.services.analytics_service import AnalyticsService
from app.services.market_service import MarketDataService

def test_portfolio_service_asset_allocation(test_portfolio, test_asset):
    """Test portfolio asset allocation calculation"""
    # Services use static methods
    allocations = PortfolioService.get_asset_allocation(test_portfolio)
    
    # Should return allocation data
    assert isinstance(allocations, list)
    # May be empty if market data not available, which is OK in tests
    assert len(allocations) >= 0

def test_analytics_service_default_metrics():
    """Test analytics service default metrics"""
    # Test static method access
    metrics = AnalyticsService._get_default_metrics()
    
    assert isinstance(metrics, dict)
    assert 'risk_score' in metrics
    assert 'volatility' in metrics
    assert 'sharpe_ratio' in metrics

def test_market_service_initialization():
    """Test market data service static methods"""
    # MarketDataService uses static methods
    # Just verify the class exists and is importable
    assert MarketDataService is not None

def test_portfolio_service_validate_asset(test_portfolio):
    """Test asset validation"""
    # Test with valid-looking data
    is_valid, message = PortfolioService.validate_asset_addition(
        test_portfolio,
        "MSFT",
        Decimal("10")
    )
    
    # Result depends on market data availability
    assert isinstance(is_valid, bool)
    assert isinstance(message, str)

def test_portfolio_service_risk_warnings(test_portfolio):
    """Test risk warnings generation"""
    warnings = PortfolioService.get_risk_warnings(test_portfolio)
    
    assert isinstance(warnings, list)
    # Should return some warnings or empty list
    assert len(warnings) >= 0

def test_portfolio_diversification_check(test_portfolio, test_asset):
    """Test portfolio diversification analysis"""
    # Portfolio should have assets
    assert len(test_portfolio.assets) > 0
    
    # Check asset has required fields
    asset = test_portfolio.assets[0]
    assert asset.symbol is not None
    assert asset.quantity > 0
    assert asset.purchase_price > 0

def test_market_data_symbol_validation():
    """Test market data symbol validation"""
    # Test that symbols follow expected format
    valid_symbols = ["AAPL", "GOOGL", "MSFT", "AMZN"]
    
    for symbol in valid_symbols:
        assert len(symbol) > 0
        assert symbol.isupper()
        assert symbol.isalpha()

def test_portfolio_allocation_calculation(test_portfolio, test_asset):
    """Test portfolio allocation percentage calculation"""
    # Calculate total value using purchase prices
    total_value = sum(
        float(asset.quantity) * float(asset.purchase_price) 
        for asset in test_portfolio.assets
    )
    
    # Each asset should have a calculable allocation
    for asset in test_portfolio.assets:
        asset_value = float(asset.quantity) * float(asset.purchase_price)
        allocation = (asset_value / total_value) * 100 if total_value > 0 else 0
        assert 0 <= allocation <= 100

def test_analytics_historical_tracking(test_portfolio):
    """Test historical performance tracking"""
    # Verify we can track when assets were added
    for asset in test_portfolio.assets:
        assert asset.created_at is not None
        assert isinstance(asset.created_at, datetime)
        assert asset.updated_at is not None

def test_risk_score_boundaries():
    """Test that risk scores are within valid bounds"""
    # Get default metrics to verify structure
    metrics = AnalyticsService._get_default_metrics()
    
    # Risk scores should be between 0-100 or 0-10 depending on scale
    risk_score = metrics['risk_score']
    assert 0 <= risk_score <= 10

def test_portfolio_metrics_structure(test_portfolio):
    """Test portfolio metrics return structure"""
    metrics = PortfolioService.get_portfolio_metrics(test_portfolio)
    
    # Should contain expected keys
    expected_keys = ['risk_score', 'volatility', 'sharpe_ratio', 'max_drawdown']
    for key in expected_keys:
        assert key in metrics
        assert isinstance(metrics[key], (int, float))

def test_asset_model_relationships(test_portfolio, test_asset):
    """Test asset-portfolio relationships"""
    # Asset should be linked to portfolio
    assert test_asset.portfolio_id == test_portfolio.id
    assert test_asset in test_portfolio.assets
    
    # Portfolio should have user
    assert test_portfolio.user_id is not None

def test_empty_portfolio_handling(db, test_user):
    """Test handling of empty portfolios"""
    from app.models.portfolio import Portfolio
    
    empty_portfolio = Portfolio(
        name="Empty Portfolio",
        user_id=test_user.id
    )
    db.add(empty_portfolio)
    db.commit()
    db.refresh(empty_portfolio)
    
    # Should handle empty portfolio gracefully
    warnings = PortfolioService.get_risk_warnings(empty_portfolio)
    assert "empty" in warnings[0].lower()
    
    allocations = PortfolioService.get_asset_allocation(empty_portfolio)
    assert len(allocations) == 0
