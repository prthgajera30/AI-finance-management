"""Tests for portfolio endpoints"""

import pytest
from fastapi import status
from decimal import Decimal

def test_create_portfolio(client, auth_headers):
    """Test creating a portfolio"""
    response = client.post(
        "/api/portfolio",
        json={"name": "My Portfolio"},
        headers=auth_headers
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["name"] == "My Portfolio"
    assert "id" in data

def test_create_portfolio_no_auth(client):
    """Test creating portfolio without authentication"""
    response = client.post(
        "/api/portfolio",
        json={"name": "My Portfolio"}
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED

def test_get_portfolios(client, auth_headers, test_portfolio):
    """Test getting user portfolios"""
    response = client.get("/api/portfolio", headers=auth_headers)
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert data[0]["name"] == "Test Portfolio"

def test_get_portfolio_by_id(client, auth_headers, test_portfolio):
    """Test getting specific portfolio"""
    response = client.get(
        f"/api/portfolio/{test_portfolio.id}",
        headers=auth_headers
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == str(test_portfolio.id)
    assert data["name"] == "Test Portfolio"

def test_get_nonexistent_portfolio(client, auth_headers):
    """Test getting nonexistent portfolio"""
    response = client.get(
        "/api/portfolio/00000000-0000-0000-0000-000000000000",
        headers=auth_headers
    )
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_update_portfolio(client, auth_headers, test_portfolio):
    """Test updating portfolio"""
    response = client.put(
        f"/api/portfolio/{test_portfolio.id}",
        json={"name": "Updated Portfolio"},
        headers=auth_headers
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["name"] == "Updated Portfolio"

def test_delete_portfolio(client, auth_headers, test_portfolio):
    """Test deleting portfolio"""
    response = client.delete(
        f"/api/portfolio/{test_portfolio.id}",
        headers=auth_headers
    )
    assert response.status_code == status.HTTP_204_NO_CONTENT
    
    # Verify it's deleted
    response = client.get(
        f"/api/portfolio/{test_portfolio.id}",
        headers=auth_headers
    )
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_add_asset_to_portfolio(client, auth_headers, test_portfolio):
    """Test adding asset to portfolio"""
    response = client.post(
        f"/api/portfolio/{test_portfolio.id}/assets",
        json={
            "symbol": "GOOGL",
            "name": "Alphabet Inc.",
            "quantity": 5,
            "purchase_price": 140.50
        },
        headers=auth_headers
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["symbol"] == "GOOGL"
    assert float(data["quantity"]) == 5.0

def test_update_asset(client, auth_headers, test_portfolio, test_asset):
    """Test updating asset"""
    response = client.put(
        f"/api/portfolio/{test_portfolio.id}/assets/{test_asset.id}",
        json={"quantity": 15},
        headers=auth_headers
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert float(data["quantity"]) == 15.0

def test_delete_asset(client, auth_headers, test_portfolio, test_asset):
    """Test deleting asset"""
    response = client.delete(
        f"/api/portfolio/{test_portfolio.id}/assets/{test_asset.id}",
        headers=auth_headers
    )
    assert response.status_code == status.HTTP_204_NO_CONTENT
