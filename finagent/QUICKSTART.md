# FinAgent - Quick Start Guide

## 🚀 Getting Started in 3 Minutes

### Prerequisites
- Node.js 18+ installed
- pnpm installed (`npm install -g pnpm`)

### Installation

```bash
# Navigate to project
cd finagent

# Install dependencies
pnpm install

# Start development server
pnpm dev
```

Visit: **http://localhost:3000**

## 📱 Demo Credentials

For testing authentication pages (mock):
- **Email**: john@example.com
- **Password**: any password

## 🗺️ Page Navigation

### Authentication Flow
1. Start at `/auth/signin`
2. Click "Sign In" → Redirects to `/dashboard`
3. Or click "Sign Up" link → Goes to `/auth/signup`

### Main Application
- **Dashboard** (`/dashboard`): Overview, charts, optimization
- **Portfolio** (`/portfolio`): Asset management, table view
- **Reports** (`/reports`): Analysis reports, historical data

## 🎨 Key Features to Test

### 1. Theme Switching
- Click sun/moon icon in header
- Choose: Light / Dark / System

### 2. Language Toggle
- Click globe icon in header
- Switch between English / Deutsch

### 3. Dashboard Features
- View 3 metric cards (Value, Risk, Sharpe)
- Switch tabs: Overview / Trends / Optimizer
- Click "Run Optimization" button
- Watch progress simulation

### 4. Portfolio Management
- Click "+ Add Asset" button
- Fill in: Symbol (e.g., "NVDA"), Quantity (e.g., "20"), Price (e.g., "500")
- Click "Save"
- View new asset in table
- Click "Optimize Portfolio" button

### 5. Reports Section
- Read current report summary
- Expand past reports (accordion)
- Add notes in textarea
- Click "Save" to save notes
- Click "Export PDF" (UI demo)
- Click "Translate" to switch language

## 🔧 Development Commands

```bash
# Development server
pnpm dev

# Production build
pnpm build

# Start production server
pnpm start

# Type checking
pnpm run type-check

# Linting
pnpm run lint
```

## 📂 Key Files to Explore

### Mock Data
- `src/lib/mockData.ts` - All demo data

### Translations
- `src/lib/i18n.ts` - EN/DE translations

### API Integration Points
- `src/lib/api.ts` - API client wrapper

### Components
- `src/components/ui/` - shadcn/ui components
- `src/components/charts/` - Chart components
- `src/components/layout/` - Header, Sidebar

## 🎯 Next Steps

1. **Backend Integration**
   - Replace mock data with real API calls
   - Use `api` client from `src/lib/api.ts`
   - Example: `const data = await api.getPortfolio()`

2. **Authentication**
   - Configure NextAuth.js
   - Add protected route middleware
   - Implement actual login logic

3. **Add Features**
   - Real-time WebSocket updates
   - Advanced charting options
   - PDF export functionality
   - Email notifications

## 📊 Architecture Overview

```
User Flow:
Auth Pages → Dashboard Layout → Protected Pages
                ↓
         [Header + Sidebar]
                ↓
    Dashboard / Portfolio / Reports
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Kill process on port 3000
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Mac/Linux
lsof -ti:3000 | xargs kill -9
```

### Clear Cache
```bash
rm -rf .next
pnpm dev
```

### Reinstall Dependencies
```bash
rm -rf node_modules pnpm-lock.yaml
pnpm install
```

## 📝 Important Notes

- All data is mock/demo data
- Authentication is simulated (no actual security)
- Charts use sample historical data
- PDF export is UI-only (not functional)
- Backend integration points are clearly marked

## 🎨 Customization

### Change Theme Colors
Edit `src/app/globals.css` CSS variables

### Modify Translations
Edit `src/lib/i18n.ts` translation objects

### Update Mock Data
Edit `src/lib/mockData.ts` export constants

### Add New Pages
Create in `src/app/(dashboard)/[page]/page.tsx`

## ✅ Verification Checklist

- [ ] Dev server starts without errors
- [ ] All pages load correctly
- [ ] Theme switching works
- [ ] Language toggle works
- [ ] Charts render properly
- [ ] Tables display data
- [ ] Dialogs open/close
- [ ] Toasts appear on actions
- [ ] No console errors
- [ ] Build completes successfully

## 🆘 Support

For issues:
1. Check console for errors
2. Verify all dependencies installed
3. Ensure Node.js version 18+
4. Clear cache and rebuild

---

**Ready to develop!** 🎉

Open http://localhost:3000 and start exploring.
