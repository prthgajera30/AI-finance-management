# Technical Context - FinAgent

## Technology Stack

### Core Framework
- **Next.js**: 16.0.1 (latest at time of development)
- **React**: 19.2.0
- **TypeScript**: 5.9.3
- **Node.js**: 18+ required

### Styling & UI
- **Tailwind CSS**: 4.1.16 (v4 with new architecture)
- **shadcn/ui**: Latest components (installed via CLI)
- **next-themes**: For theme management
- **Lucide React**: Icon library

### Charts & Visualization
- **Recharts**: 3.3.0 (React charting library)
  - Used for line charts (portfolio performance)
  - Used for bar charts (trends visualization)

### State Management
- **React Context API**: For global state (language, theme)
- **Local State**: useState for page-specific state
- **localStorage**: For persisting user preferences

### Authentication (Structure Ready)
- **NextAuth.js**: 5.0.0-beta.30 (v5 beta)
  - Installed but not configured
  - Ready for provider setup

### Additional Libraries
- **sonner**: Toast notifications
- **class-variance-authority**: Component variants
- **clsx**: Conditional classNames
- **tailwind-merge**: Merge Tailwind classes
- **zustand**: 5.0.8 (installed, not actively used yet)

## Development Tools

### Package Manager
- **pnpm**: v10.18.1
- Chosen for speed and efficiency

### Build System
- **Turbopack**: Next.js 16 default (Turbo mode)
- Fast HMR and builds

### Linting & Formatting
- **ESLint**: 9.39.0
- **eslint-config-next**: 16.0.1
- TypeScript strict mode enabled

## Project Configuration

### tsconfig.json Key Settings
```json
{
  "compilerOptions": {
    "target": "ES2017",
    "lib": ["dom", "dom.iterable", "esnext"],
    "jsx": "preserve",
    "moduleResolution": "bundler",
    "paths": {
      "@/*": ["./src/*"]
    },
    "strict": true
  }
}
```

### Path Aliases
- `@/*` → `./src/*`
- Used consistently across the codebase

### Tailwind Configuration
- Version 4 with new CSS-first approach
- Located in `postcss.config.mjs`
- Custom CSS variables in `globals.css`

## Development Environment

### IDE Setup
- Visual Studio Code recommended
- Extensions:
  - ESLint
  - Prettier
  - Tailwind CSS IntelliSense
  - TypeScript

### Local Development
```bash
pnpm dev          # Runs on http://localhost:3000
pnpm build        # Production build
pnpm start        # Runs production build
pnpm lint         # ESLint check
```

### Environment Variables
Currently none required (all mock data). Future needs:
```env
NEXTAUTH_URL=
NEXTAUTH_SECRET=
DATABASE_URL=
API_BASE_URL=
```

## Technical Constraints

### Browser Support
- Modern browsers (ES2017+)
- Chrome 90+, Firefox 88+, Safari 14+, Edge 90+

### Performance Targets
- First Contentful Paint < 1.5s
- Time to Interactive < 3.5s
- Bundle size optimized with tree-shaking

### Accessibility
- WCAG 2.1 AA compliance target
- Keyboard navigation support
- Screen reader compatibility via shadcn/ui

## Dependency Management

### Key Dependencies
```json
{
  "next": "^16.0.1",
  "react": "^19.2.0",
  "react-dom": "^19.2.0",
  "next-auth": "^5.0.0-beta.30",
  "recharts": "^3.3.0",
  "zustand": "^5.0.8",
  "lucide-react": "latest"
}
```

### Dev Dependencies
```json
{
  "typescript": "^5.9.3",
  "@types/node": "^20.19.24",
  "@types/react": "^19.2.2",
  "@types/react-dom": "^19.2.2",
  "tailwindcss": "^4.1.16",
  "eslint": "^9.39.0",
  "eslint-config-next": "^16.0.1"
}
```

## API Architecture (Ready)

### API Client Wrapper
Location: `src/lib/api.ts`

Pattern:
```typescript
class ApiClient {
  private baseUrl: string;
  
  async request<T>(endpoint: string, options: RequestInit): Promise<T> {
    // Fetch with error handling
  }
  
  // Endpoint methods
  async getPortfolio() { }
  async optimizePortfolio(constraints) { }
  // ... more endpoints
}

export const api = new ApiClient();
```

### Future Backend Integration
- RESTful API expected
- JSON request/response format
- JWT authentication via NextAuth
- Error handling with proper status codes

## Component Library

### shadcn/ui Components Used
Installed via `pnpm dlx shadcn@latest add [component]`:
- accordion
- alert
- avatar
- breadcrumb
- button
- card
- dialog
- dropdown-menu
- form
- input
- label
- navigation-menu
- progress
- separator
- sheet
- sonner (toast)
- table
- tabs
- textarea
- tooltip

### Custom Components
Created in `src/components/`:
- `charts/PortfolioChart.tsx` - Line chart wrapper
- `charts/TrendsChart.tsx` - Bar chart wrapper
- `layout/Header.tsx` - App header
- `layout/Sidebar.tsx` - Navigation sidebar
- `theme-provider.tsx` - Theme wrapper

## Data Management

### Mock Data Structure
File: `src/lib/mockData.ts`

Interfaces:
- `Asset` - Portfolio holdings
- `PortfolioMetrics` - Performance metrics
- `ChartData` - Time series data
- `Report` - Analysis reports

### Type Safety
- All data structures typed with TypeScript interfaces
- Exported types used across components
- Strict type checking enabled

## Build & Deploy

### Build Output
```
Route (app)
├── / (redirect)
├── /auth/signin (static)
├── /auth/signup (static)
├── /dashboard (static)
├── /portfolio (static)
└── /reports (static)
```

### Production Optimizations
- Automatic code splitting
- Image optimization (Next.js Image component ready)
- Font optimization (Geist font family)
- CSS purging via Tailwind

### Deployment Options
Ready for:
- Vercel (optimal for Next.js)
- Netlify
- AWS Amplify
- Docker container
- Self-hosted Node.js

## Security Considerations

### Client-Side Security
- No sensitive data in client code
- Environment variables handled properly (when added)
- XSS prevention via React
- CSRF protection via NextAuth (when configured)

### Authentication Flow (To Implement)
1. User credentials → NextAuth API route
2. JWT token generation
3. Session management
4. Protected routes via middleware

## Performance Monitoring (Ready)

### Metrics to Track
- Core Web Vitals (LCP, FID, CLS)
- Bundle size
- API response times
- Error rates

### Monitoring Tools (To Add)
- Vercel Analytics
- Sentry for error tracking
- Google Analytics / Plausible
- Web Vitals reporting

## Development Workflow

### Git Workflow
Standard branch strategy:
- `main` - production
- `develop` - development
- `feature/*` - feature branches

### Code Quality
- TypeScript strict mode
- ESLint for code quality
- Pre-commit hooks (to add)
- Code review process

### Testing Strategy
Ready for:
- Jest for unit tests
- React Testing Library for component tests
- Playwright for E2E tests
- Vitest as alternative to Jest
