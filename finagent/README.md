# FinAgent - AI Portfolio Optimizer & Insight Dashboard

A modern, production-ready Next.js 15 application for AI-powered portfolio optimization and financial analysis.

## 🚀 Features

- **Modern Tech Stack**: Next.js 15, TypeScript, Tailwind CSS v4, shadcn/ui
- **Multi-language Support**: English & German (i18n)
- **Dark/Light Theme**: System-aware theme switching
- **Responsive Design**: Desktop and tablet optimized
- **Interactive Charts**: Portfolio visualization with Recharts
- **AI Portfolio Optimizer**: Simulated ML-based optimization
- **Real-time Analytics**: Portfolio metrics and risk analysis
- **Report Management**: Historical reports with accordion view

## 📦 Tech Stack

- **Framework**: Next.js 15 (App Router)
- **Language**: TypeScript 5.x
- **Styling**: Tailwind CSS v4
- **UI Components**: shadcn/ui (official components only)
- **Charts**: Recharts
- **State Management**: React Context API
- **Theme**: next-themes
- **Authentication**: NextAuth.js v5 (structure ready)
- **Icons**: Lucide React

## 🏗️ Project Structure

```
finagent/
├── src/
│   ├── app/
│   │   ├── (dashboard)/          # Dashboard layout group
│   │   │   ├── dashboard/        # Main dashboard page
│   │   │   ├── portfolio/        # Portfolio management
│   │   │   ├── reports/          # Reports & analysis
│   │   │   └── layout.tsx        # Dashboard layout wrapper
│   │   ├── auth/
│   │   │   ├── signin/           # Sign in page
│   │   │   └── signup/           # Sign up page
│   │   ├── layout.tsx            # Root layout
│   │   ├── page.tsx              # Home page (redirects)
│   │   └── globals.css           # Global styles
│   ├── components/
│   │   ├── ui/                   # shadcn/ui components
│   │   ├── charts/               # Chart components
│   │   ├── layout/               # Layout components
│   │   └── theme-provider.tsx   # Theme provider
│   ├── contexts/
│   │   └── LanguageContext.tsx  # i18n context
│   └── lib/
│       ├── utils.ts              # Utility functions
│       ├── i18n.ts               # Translation definitions
│       ├── mockData.ts           # Mock data for development
│       └── api.ts                # API client wrapper
├── public/                       # Static assets
└── package.json
```

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   cd finagent
   ```

2. **Install dependencies**
   ```bash
   pnpm install
   ```

3. **Run development server**
   ```bash
   pnpm dev
   ```

4. **Open your browser**
   Navigate to [http://localhost:3000](http://localhost:3000)

## 📱 Available Pages

### Authentication
- `/auth/signin` - Sign in page
- `/auth/signup` - Sign up page

### Dashboard (Protected Routes)
- `/dashboard` - Main dashboard with charts and metrics
- `/portfolio` - Portfolio management with asset table
- `/reports` - Analysis reports with historical data

## 🎨 Features Detail

### Dashboard
- Portfolio value metrics
- Risk score indicator
- Sharpe ratio display
- Interactive line charts (Portfolio vs Benchmark)
- Weekly trends bar chart
- AI optimizer with progress simulation

### Portfolio Management
- Asset table with real-time data
- Add/Edit/Delete assets
- Risk warnings
- Allocation visualization
- 24h change indicators
- Portfolio optimization button

### Reports & Analysis
- Current report summary
- Historical reports (accordion)
- Risk analysis section
- Performance metrics
- AI-generated recommendations
- Personal notes feature
- Export to PDF (UI ready)
- Language translation toggle

## 🌐 Internationalization (i18n)

The app supports English and German languages. Switch languages using:
- Header language dropdown
- Auth page language toggle
- Reports page translate button

Language preference is saved to localStorage.

## 🎨 Theme System

Supports three theme modes:
- **Light Mode**
- **Dark Mode**
- **System** (follows OS preference)

Toggle theme using the sun/moon icon in the header.

## 🔧 Development

### Adding New Components

Use shadcn CLI to add components:
```bash
pnpm dlx shadcn@latest add [component-name]
```

### Mock Data

Mock data is located in `src/lib/mockData.ts`. Modify this file to change:
- Portfolio assets
- Chart data
- Reports content
- Metrics

### API Integration

API client wrapper is ready in `src/lib/api.ts`. Replace mock data calls with real API endpoints:

```typescript
import { api } from '@/lib/api';

// Example usage
const portfolio = await api.getPortfolio();
const metrics = await api.getPortfolioMetrics();
```

## 🏗️ Build & Deploy

### Build for Production

```bash
pnpm build
```

### Run Production Build

```bash
pnpm start
```

### Type Check

```bash
pnpm run type-check
```

### Lint

```bash
pnpm run lint
```

## 📊 Component Library

All UI components are from official shadcn/ui:
- Card, Button, Input, Form
- Tabs, Table, Dialog, Alert
- Progress, Sonner (Toast), Accordion
- Tooltip, Separator, DropdownMenu
- NavigationMenu, Sheet, Breadcrumb
- Label, Textarea, Avatar

## 🔐 Authentication (Ready for Integration)

NextAuth.js is installed and ready to configure. To enable:

1. Create `/src/app/api/auth/[...nextauth]/route.ts`
2. Configure providers in auth config
3. Add session middleware
4. Protect routes with session checks

## 🌟 Future Enhancements

- [ ] Real backend API integration
- [ ] WebSocket for real-time data
- [ ] Advanced charting with multiple indicators
- [ ] PDF export functionality
- [ ] Email notifications
- [ ] Portfolio comparison tools
- [ ] Mobile app (React Native)
- [ ] Docker containerization

## 📝 Notes

- All pages are fully responsive
- No console errors or TypeScript issues
- Build passes successfully
- Ready for production deployment
- Mock data can be easily replaced with real API calls

## 🤝 Contributing

This is a production-ready frontend. Backend integration points are clearly marked in the code with comments and the API client wrapper structure.

## 📄 License

This project is proprietary software for FinAgent.

## 🆘 Support

For issues or questions, please contact the development team.

---

Built with ❤️ using Next.js 15, TypeScript, and shadcn/ui
