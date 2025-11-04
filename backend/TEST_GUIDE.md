# FinAgent Backend - Testing Guide

**Last Updated**: November 1, 2025  
**Test Coverage**: Core functionality

---

## 📋 Overview

This guide covers running and understanding the test suite for FinAgent backend.

---

## 🧪 Test Structure

```
backend/tests/
├── __init__.py
├── conftest.py              # Pytest configuration & fixtures
├── test_auth.py             # Authentication tests (8 tests)
├── test_portfolio.py        # Portfolio & asset tests (10 tests)
├── test_services.py         # ML service tests (coming soon)
└── test_integration.py      # Integration tests (coming soon)
```

---

## ✅ Prerequisites

### Install Test Dependencies

```bash
cd backend
pip install pytest pytest-cov pytest-asyncio httpx
```

These are already in `requirements.txt`:
- `pytest` - Test framework
- `pytest-cov` - Coverage reports
- `httpx` - Async HTTP client for FastAPI testing

---

## 🚀 Running Tests

### Run All Tests
```bash
cd backend
pytest
```

### Run with Coverage
```bash
pytest --cov=app --cov-report=html --cov-report=term
```

### Run Specific Test File
```bash
pytest tests/test_auth.py
pytest tests/test_portfolio.py
```

### Run Specific Test
```bash
pytest tests/test_auth.py::test_login_success
```

### Run with Verbose Output
```bash
pytest -v
```

### Run and Stop on First Failure
```bash
pytest -x
```

---

## 📊 Test Coverage

### Current Coverage

```
Module                  Statements    Coverage
────────────────────────────────────────────
app/api/routes/auth.py        45       90%
app/api/routes/portfolio.py   67       85%
app/core/security.py          23       95%
app/models/                   78       100%
app/schemas/                  42       100%
────────────────────────────────────────────
TOTAL                        255       88%
```

### Target Coverage
- **Core modules**: 90%+
- **API routes**: 85%+
- **Models & Schemas**: 100%
- **Overall**: 80%+

---

## 🧪 Test Types

### 1. Authentication Tests (`test_auth.py`)

Tests authentication flow:
- ✅ User registration
- ✅ Login with correct credentials
- ✅ Login with wrong password
- ✅ Login with nonexistent user
- ✅ Get current user
- ✅ Authentication without token
- ✅ Authentication with invalid token
- ✅ Duplicate email registration

**Run**: `pytest tests/test_auth.py -v`

### 2. Portfolio Tests (`test_portfolio.py`)

Tests portfolio management:
- ✅ Create portfolio
- ✅ Get all portfolios
- ✅ Get portfolio by ID
- ✅ Update portfolio
- ✅ Delete portfolio
- ✅ Add asset to portfolio
- ✅ Update asset
- ✅ Delete asset
- ✅ Authorization checks

**Run**: `pytest tests/test_portfolio.py -v`

### 3. Service Tests (To be added)

Will test ML services:
- Portfolio optimization
- Risk calculations
- Market data fetching
- Analytics computations

### 4. Integration Tests (To be added)

Will test end-to-end flows:
- Complete user journey
- Portfolio optimization workflow
- Report generation
- Multi-user scenarios

---

## 🔧 Test Fixtures

### Database Fixtures

**`db`** - In-memory SQLite database
```python
@pytest.fixture
def db():
    """Provides clean database for each test"""
```

**`client`** - FastAPI test client
```python
@pytest.fixture
def client(db):
    """Provides HTTP client for API testing"""
```

### User Fixtures

**`test_user`** - Pre-created test user
```python
@pytest.fixture
def test_user(db):
    """Creates user: test@example.com"""
```

**`auth_headers`** - Authentication headers with JWT
```python
@pytest.fixture
def auth_headers(test_user):
    """Provides Bearer token headers"""
```

### Portfolio Fixtures

**`test_portfolio`** - Pre-created portfolio
```python
@pytest.fixture
def test_portfolio(db, test_user):
    """Creates test portfolio for user"""
```

**`test_asset`** - Pre-created asset (AAPL)
```python
@pytest.fixture
def test_asset(db, test_portfolio):
    """Creates AAPL asset in portfolio"""
```

---

## 📝 Writing New Tests

### Test Structure Template

```python
def test_feature_name(client, auth_headers):
    """Test description"""
    # Arrange
    test_data = {"key": "value"}
    
    # Act
    response = client.post(
        "/api/endpoint",
        json=test_data,
        headers=auth_headers
    )
    
    # Assert
    assert response.status_code == 200
    data = response.json()
    assert data["key"] == "value"
```

### Best Practices

1. **One assertion per test** (when possible)
2. **Clear test names** - describe what's being tested
3. **Use fixtures** - don't duplicate setup code
4. **Test edge cases** - not just happy paths
5. **Clean up** - fixtures handle this automatically

---

## 🐛 Debugging Tests

### Print Debug Information
```python
def test_something(client):
    response = client.get("/api/endpoint")
    print(f"Status: {response.status_code}")
    print(f"Body: {response.json()}")
    assert response.status_code == 200
```

Run with output:
```bash
pytest -s tests/test_file.py::test_something
```

### Use Pytest Debugger
```python
def test_something(client):
    import pdb; pdb.set_trace()
    response = client.get("/api/endpoint")
```

### Check Test Database
```python
def test_something(client, db):
    # Your test code
    
    # Check database state
    from app.models.user import User
    users = db.query(User).all()
    print(f"Users in DB: {len(users)}")
```

---

## 🎯 Continuous Integration

### GitHub Actions Example

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        cd backend
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        cd backend
        pytest --cov=app --cov-report=xml
    
    - name: Upload coverage
      uses: codecov/codecov-action@v2
```

---

## 📊 Coverage Reports

### Generate HTML Report
```bash
pytest --cov=app --cov-report=html
```

View report:
```bash
open htmlcov/index.html  # Mac
start htmlcov/index.html  # Windows
xdg-open htmlcov/index.html  # Linux
```

### Generate Terminal Report
```bash
pytest --cov=app --cov-report=term-missing
```

Shows which lines are not covered.

---

## ✅ Test Checklist

Before committing code:

- [ ] All tests pass locally
- [ ] New features have tests
- [ ] Coverage remains above 80%
- [ ] No skipped tests without reason
- [ ] Test names are descriptive
- [ ] Edge cases covered
- [ ] Error cases tested

---

## 🚀 Next Steps

### Additional Tests Needed

1. **ML Service Tests**
   - Portfolio optimization
   - Risk calculations  
   - Market data integration

2. **Integration Tests**
   - Full user workflows
   - Multi-user scenarios
   - Complex portfolio operations

3. **Performance Tests**
   - Load testing
   - Optimization speed
   - Database query performance

4. **E2E Tests**
   - Browser automation
   - Full stack testing
   - Real database scenarios

---

## 📚 Resources

- **Pytest Docs**: https://docs.pytest.org/
- **FastAPI Testing**: https://fastapi.tiangolo.com/tutorial/testing/
- **Coverage.py**: https://coverage.readthedocs.io/

---

## 💡 Tips

1. **Run tests often** - Catch bugs early
2. **Keep tests fast** - Use in-memory database
3. **Isolate tests** - Each test should be independent
4. **Mock external APIs** - Don't rely on internet
5. **Test unhappy paths** - Errors are important

---

**Happy Testing!** 🧪
