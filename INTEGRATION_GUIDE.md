# FinAgent - Frontend-Backend Integration Guide

**Last Updated**: November 1, 2025  
**Status**: Ready for Integration

---

## 📋 Overview

This guide walks you through integrating the FinAgent frontend with the backend API to create a fully functional full-stack application.

---

## ✅ Prerequisites

### Backend Setup
1. **PostgreSQL Database**
   ```bash
   # Install PostgreSQL
   # Create database
   createdb finagent
   ```

2. **Backend Dependencies**
   ```bash
   cd backend
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Mac/Linux
   pip install -r requirements.txt
   ```

3. **Environment Configuration**
   ```bash
   # Copy and configure .env
   copy .env.example .env  # Windows
   # cp .env.example .env  # Mac/Linux
   
   # Edit .env with your settings
   DATABASE_URL=postgresql://user:password@localhost:5432/finagent
   SECRET_KEY=your-secret-key-here
   ```

4. **Run Migrations**
   ```bash
   cd backend
   alembic upgrade head
   ```

5. **Start Backend**
   ```bash
   uvicorn app.main:app --reload --port 8000
   # API will be available at http://localhost:8000
   # API docs at http://localhost:8000/api/docs
   ```

### Frontend Setup
1. **Dependencies**
   ```bash
   cd finagent
   pnpm install
   ```

2. **Environment Configuration**
   ```bash
   # Copy environment file
   copy .env.local.example .env.local  # Windows
   # cp .env.local.example .env.local  # Mac/Linux
   
   # .env.local should contain:
   NEXT_PUBLIC_API_URL=http://localhost:8000/api
   ```

3. **Start Frontend**
   ```bash
   pnpm dev
   # App will be available at http://localhost:3000
   ```

---

## 🔄 Integration Steps

### Step 1: Verify Backend is Running

1. Start the backend server
2. Visit http://localhost:8000/api/docs
3. You should see the Swagger UI with all endpoints

### Step 2: Test API Endpoints

Using the Swagger UI, test:
1. **POST /api/auth/register** - Create a test user
2. **POST /api/auth/login** - Get authentication token
3. **GET /api/auth/me** - Verify authentication works

### Step 3: Configure Frontend

1. Ensure `.env.local` exists with correct API URL
2. Start frontend: `pnpm dev`
3. Open http://localhost:3000

### Step 4: Test Authentication Flow

1. Go to http://localhost:3000/auth/signup
2. Register a new user
3. Login with credentials
4. Verify redirect to dashboard

### Step 5: Test Core Features

1. **Dashboard**
   - View portfolio metrics
   - Check if data loads from backend
   
2. **Portfolio Management**
   - Create a new portfolio
   - Add assets (e.g., AAPL, GOOGL, MSFT)
   - View asset allocations
   
3. **Optimization**
   - Click "Run Optimization"
   - Wait for results
   - View optimal allocations

4. **Reports**
   - Generate a new report
   - View report details

---

## 🔧 Integration Points

### Authentication

**Frontend** (`finagent/src/lib/api.ts`):
```typescript
// Login
const response = await api.login(email, password);
// Token is automatically stored in localStorage

// Logout
api.logout();
```

**Backend** (`backend/app/api/routes/auth.py`):
- `POST /api/auth/login` - Returns JWT token
- `POST /api/auth/register` - Creates new user
- `GET /api/auth/me` - Returns current user

### Portfolio Management

**Frontend**:
```typescript
// Get portfolios
const portfolios = await api.getPortfolios();

// Create portfolio
const portfolio = await api.createPortfolio({
  name: "My Portfolio",
  description: "Test portfolio"
});

// Add asset
await api.addAsset(portfolioId, {
  symbol: "AAPL",
  quantity: 10,
  purchase_price: 150.00
});
```

**Backend**:
- All CRUD operations available
- Real-time price fetching via yfinance
- Automatic calculations

### Analytics & Optimization

**Frontend**:
```typescript
// Get metrics
const metrics = await api.getPortfolioMetrics(portfolioId);

// Run optimization
const result = await api.optimizePortfolio(portfolioId, 'sharpe');
```

**Backend**:
- Modern Portfolio Theory optimization
- Real risk calculations (VaR, CVaR, Sharpe)
- Market data integration

---

## 🐛 Troubleshooting

### CORS Errors

If you see CORS errors in the browser console:

1. **Check backend CORS settings** (`backend/app/main.py`):
   ```python
   app.add_middleware(
       CORSMiddleware,
       allow_origins=["http://localhost:3000"],  # Add your frontend URL
       allow_credentials=True,
       allow_methods=["*"],
       allow_headers=["*"],
   )
   ```

2. **Restart backend** after changing CORS settings

### Authentication Issues

If authentication doesn't work:

1. Check token in browser localStorage:
   - Open DevTools → Application → Local Storage
   - Look for `auth_token`

2. Verify token format in network requests:
   - Open DevTools → Network tab
   - Check Authorization header: `Bearer <token>`

3. Test backend directly:
   ```bash
   curl -X POST http://localhost:8000/api/auth/login \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=test@example.com&password=password123"
   ```

### Database Connection Issues

If backend can't connect to database:

1. **Verify PostgreSQL is running**:
   ```bash
   psql -U postgres
   # Should connect without errors
   ```

2. **Check DATABASE_URL** in `.env`:
   ```
   DATABASE_URL=postgresql://username:password@localhost:5432/finagent
   ```

3. **Verify database exists**:
   ```sql
   \l  -- List databases
   -- Should see 'finagent' in the list
   ```

4. **Run migrations**:
   ```bash
   cd backend
   alembic upgrade head
   ```

### Market Data Issues

If market data isn't loading:

1. **Check internet connection** - yfinance needs internet access

2. **Verify symbols are valid**:
   - Use standard ticker symbols (AAPL, GOOGL, MSFT)
   - Avoid invalid or delisted symbols

3. **Check yfinance installation**:
   ```bash
   pip install --upgrade yfinance
   ```

---

## 📊 Verification Checklist

After integration, verify:

- [ ] Backend starts without errors
- [ ] Frontend starts without errors
- [ ] API docs accessible at http://localhost:8000/api/docs
- [ ] Frontend accessible at http://localhost:3000
- [ ] User registration works
- [ ] User login works
- [ ] Token stored in localStorage
- [ ] Dashboard loads data
- [ ] Can create portfolio
- [ ] Can add assets
- [ ] Market prices fetch correctly
- [ ] Portfolio optimization works
- [ ] Analytics calculations work
- [ ] Reports generation works

---

## 🚀 Production Deployment

### Backend Deployment (Railway/Render)

1. **Create production database**
   - Use managed PostgreSQL (Railway, Supabase, PlanetScale)
   
2. **Set environment variables**:
   ```
   DATABASE_URL=postgresql://...
   SECRET_KEY=<strong-random-key>
   CORS_ORIGINS=https://your-frontend.vercel.app
   ```

3. **Deploy**:
   ```bash
   # Railway
   railway up
   
   # Or Render
   # Connect GitHub repo and deploy
   ```

4. **Run migrations**:
   ```bash
   # Railway
   railway run alembic upgrade head
   
   # Or Render
   # Add build command: pip install -r requirements.txt && alembic upgrade head
   ```

### Frontend Deployment (Vercel)

1. **Push to GitHub**

2. **Import to Vercel**:
   - Connect GitHub repository
   - Set environment variables:
     ```
     NEXT_PUBLIC_API_URL=https://your-backend.railway.app/api
     ```

3. **Deploy**:
   ```bash
   vercel --prod
   ```

4. **Verify**:
   - Test all features in production
   - Check error logs
   - Monitor performance

---

## 🎯 Next Steps

After successful integration:

1. **Testing**
   - Add unit tests
   - Add integration tests
   - Add E2E tests

2. **Optimization**
   - Enable caching
   - Optimize database queries
   - Add CDN for static assets

3. **Monitoring**
   - Set up error tracking (Sentry)
   - Add analytics (PostHog/Mixpanel)
   - Monitor API performance

4. **Security**
   - Enable rate limiting
   - Add request validation
   - Implement CSRF protection
   - Regular security audits

---

## 📚 Additional Resources

- **Backend API Docs**: http://localhost:8000/api/docs
- **Backend README**: `backend/README.md`
- **Frontend README**: `finagent/README.md`
- **Implementation Guide**: `backend/IMPLEMENTATION_GUIDE.md`
- **Deployment Guide**: `backend/DEPLOYMENT_READY.md`

---

## 💡 Tips

1. **Use API Docs**: The Swagger UI is your friend for testing endpoints
2. **Check Browser Console**: Look for errors and network requests
3. **Monitor Backend Logs**: Watch terminal for backend errors
4. **Test Incrementally**: Test each feature one at a time
5. **Keep Both Running**: Always run both frontend and backend during development

---

**Happy Integrating!** 🎉

For questions or issues, refer to the documentation or check the implementation guides.
