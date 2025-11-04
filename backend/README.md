# FinAgent Backend API

FastAPI-based backend for AI-powered portfolio optimization and financial analysis.

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- PostgreSQL 15+
- Redis 7+ (optional, for caching)

### Installation

1. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Mac/Linux
   source venv/bin/activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Run database migrations**
   ```bash
   alembic upgrade head
   ```

5. **Start the server**
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

   API will be available at:
   - **API**: http://localhost:8000
   - **Docs**: http://localhost:8000/api/docs
   - **ReDoc**: http://localhost:8000/api/redoc

## 📁 Project Structure

```
backend/
├── app/
│   ├── main.py                 # FastAPI application entry point
│   ├── core/
│   │   ├── config.py          # Configuration settings
│   │   ├── security.py        # Authentication & security
│   │   └── database.py        # Database connection
│   ├── models/                # SQLAlchemy models
│   │   ├── user.py
│   │   ├── portfolio.py
│   │   └── asset.py
│   ├── schemas/               # Pydantic schemas
│   │   ├── user.py
│   │   ├── portfolio.py
│   │   └── analytics.py
│   ├── api/
│   │   └── routes/           # API endpoints
│   │       ├── auth.py
│   │       ├── portfolio.py
│   │       ├── analytics.py
│   │       ├── optimization.py
│   │       ├── reports.py
│   │       └── market.py
│   ├── services/             # Business logic
│   │   ├── portfolio_service.py
│   │   ├── optimization_service.py
│   │   └── market_data_service.py
│   └── ml/                   # Machine learning
│       ├── optimizer.py
│       ├── risk_analyzer.py
│       └── forecaster.py
├── alembic/                  # Database migrations
├── tests/                    # Test files
├── requirements.txt
├── .env.example
└── README.md
```

## 🔌 API Endpoints

### Authentication
```
POST   /api/auth/register      - Register new user
POST   /api/auth/login         - Login user
POST   /api/auth/logout        - Logout user
GET    /api/auth/me            - Get current user
```

### Portfolio Management
```
GET    /api/portfolio          - List all portfolios
POST   /api/portfolio          - Create portfolio
GET    /api/portfolio/{id}     - Get portfolio details
PUT    /api/portfolio/{id}     - Update portfolio
DELETE /api/portfolio/{id}     - Delete portfolio
```

### Assets
```
POST   /api/portfolio/{id}/assets        - Add asset
PUT    /api/portfolio/{id}/assets/{aid}  - Update asset
DELETE /api/portfolio/{id}/assets/{aid}  - Remove asset
```

### Analytics
```
GET    /api/analytics/metrics   - Get portfolio metrics
GET    /api/analytics/history   - Get historical data
GET    /api/analytics/risk      - Get risk analysis
```

### Optimization
```
POST   /api/optimize           - Start optimization job
GET    /api/optimize/{id}      - Get optimization result
```

### Reports
```
GET    /api/reports            - List reports
POST   /api/reports/generate   - Generate new report
GET    /api/reports/{id}       - Get report details
GET    /api/reports/{id}/export - Export report as PDF
```

### Market Data
```
GET    /api/market/{symbol}           - Get current market data
GET    /api/market/{symbol}/history   - Get historical data
```

## 🤖 AI/ML Features

### Portfolio Optimization
- **Modern Portfolio Theory** (Markowitz optimization)
- **Efficient Frontier** calculation
- **Risk-Return** optimization
- **Constraints** handling (min/max allocations)

### Risk Analysis
- **Value at Risk** (VaR) calculation
- **Conditional VaR** (CVaR)
- **Beta** calculation
- **Sharpe Ratio** computation
- **Maximum Drawdown** analysis

### Forecasting
- **Time Series** analysis
- **Monte Carlo** simulation
- **Historical Performance** projection

## 🔐 Authentication

Uses JWT tokens for authentication. Include token in Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## 🗄️ Database Schema

### Users
```sql
users (
  id UUID PRIMARY KEY,
  email VARCHAR UNIQUE NOT NULL,
  password_hash VARCHAR NOT NULL,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
)
```

### Portfolios
```sql
portfolios (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  name VARCHAR NOT NULL,
  created_at TIMESTAMP,
  updated_at TIMESTAMP
)
```

### Assets
```sql
assets (
  id UUID PRIMARY KEY,
  portfolio_id UUID REFERENCES portfolios(id),
  symbol VARCHAR NOT NULL,
  quantity DECIMAL NOT NULL,
  purchase_price DECIMAL NOT NULL,
  created_at TIMESTAMP
)
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app tests/

# Run specific test file
pytest tests/test_portfolio.py
```

## 📦 Dependencies

### Core
- **FastAPI** - Modern web framework
- **SQLAlchemy** - ORM
- **Alembic** - Database migrations
- **Pydantic** - Data validation

### AI/ML
- **NumPy** - Numerical computing
- **SciPy** - Scientific computing
- **pandas** - Data analysis
- **scikit-learn** - Machine learning

### External Services
- **yfinance** - Market data
- **Redis** - Caching
- **Celery** - Background tasks

## 🚀 Deployment

### Docker
```bash
docker build -t finagent-api .
docker run -p 8000:8000 finagent-api
```

### Railway/Render
- Push to GitHub
- Connect repository
- Set environment variables
- Deploy

## 📝 Development Status

**Current Phase**: Backend Development (In Progress)

✅ Completed:
- [x] Project structure
- [x] Configuration system
- [x] Requirements defined

🔄 In Progress:
- [ ] Database models
- [ ] API endpoints
- [ ] Authentication system
- [ ] AI/ML algorithms

📋 TODO:
- [ ] Complete all API endpoints
- [ ] Implement optimization algorithms
- [ ] Add comprehensive tests
- [ ] API documentation
- [ ] Production deployment

## 🤝 Contributing

This is a production project for FinAgent. Contact the development team for contribution guidelines.

## 📄 License

Proprietary software for FinAgent.
