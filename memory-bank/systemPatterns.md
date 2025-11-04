# System Patterns - FinAgent Architecture

## Application Architecture

### Next.js 15 App Router Structure
```
finagent/
├── src/app/                    # App Router pages
│   ├── (dashboard)/           # Route group with layout
│   │   ├── layout.tsx         # Dashboard shell (Header + Sidebar)
│   │   ├── dashboard/         # Main dashboard
│   │   ├── portfolio/         # Portfolio management
│   │   └── reports/           # Reports & analysis
│   ├── auth/                  # Authentication pages (no layout)
│   │   ├── signin/
│   │   └── signup/
│   ├── layout.tsx             # Root layout (providers)
│   └── page.tsx               # Home (redirects to /dashboard)
├── src/components/
│   ├── ui/                    # shadcn/ui components
│   ├── charts/                # Chart components
│   └── layout/                # Layout components
├── src/contexts/              # React contexts
├── src/lib/                   # Utilities, data, API
└── public/                    # Static assets
```

### Layout Hierarchy
```
Root Layout (layout.tsx)
├── ThemeProvider (next-themes)
├── LanguageProvider (custom context)
└── Toaster (sonner notifications)
    │
    ├── Auth Pages (no additional layout)
    │   ├── /auth/signin
    │   └── /auth/signup
    │
    └── Dashboard Layout (dashboard)/layout.tsx
        ├── Header (fixed top)
        ├── Sidebar (fixed left)
        └── Main Content Area
            ├── /dashboard
            ├── /portfolio
            └── /reports
```

## Key Design Patterns

### 1. Component Composition Pattern
All UI built from shadcn/ui primitives:
```typescript
<Card>
  <CardHeader>
    <CardTitle>Title</CardTitle>
    <CardDescription>Description</CardDescription>
  </CardHeader>
  <CardContent>
    {/* Content */}
  </CardContent>
</Card>
```

### 2. Context-Based State Management
```typescript
// Language Context Pattern
const { t, language, setLanguage } = useLanguage();

// Usage in components
<h1>{t.dashboard.title}</h1>
```

### 3. Client Component Pattern
All interactive pages use `'use client'` directive:
```typescript
'use client';

import { useState } from 'react';
// Component logic...
```

### 4. Chart Integration Pattern
Charts wrapped in Cards with Recharts:
```typescript
<Card>
  <CardContent>
    <ResponsiveContainer width="100%" height={300}>
      <LineChart data={data}>
        {/* Chart config */}
      </LineChart>
    </ResponsiveContainer>
  </CardContent>
</Card>
```

### 5. Dialog Pattern for Actions
Dialogs for user actions (add asset, optimization):
```typescript
<Dialog open={isOpen} onOpenChange={setIsOpen}>
  <DialogContent>
    <DialogHeader>
      <DialogTitle>Title</DialogTitle>
      <DialogDescription>Description</DialogDescription>
    </DialogHeader>
    {/* Form content */}
    <DialogFooter>
      <Button>Action</Button>
    </DialogFooter>
  </DialogContent>
</Dialog>
```

## Component Relationships

### Header Component Dependencies
- `useTheme()` from next-themes
- `useLanguage()` from custom context
- shadcn/ui: Button, DropdownMenu, Avatar
- Icons from lucide-react

### Sidebar Component Dependencies
- `usePathname()` from Next.js navigation
- `useLanguage()` for translations
- Link component from Next.js
- shadcn/ui utilities (cn)

### Page Component Pattern
All dashboard pages follow this structure:
1. Import UI components from shadcn/ui
2. Import translations hook
3. Import mock data
4. Use state for interactive features
5. Render with consistent spacing (`space-y-6`)

## Data Flow

### Mock Data → Components
```
mockData.ts (source of truth)
    ↓
Import in page components
    ↓
Pass to child components (charts, tables)
    ↓
Render with shadcn/ui components
```

### API Integration Ready
```
Future: api.ts wrapper
    ↓
Replace mockData imports
    ↓
Same component structure
    ↓
Real-time data rendering
```

## Critical Implementation Paths

### Theme Switching Flow
1. User clicks sun/moon icon in Header
2. DropdownMenu opens with theme options
3. Click calls `setTheme()` from next-themes
4. CSS variables update via `data-theme` attribute
5. All components re-render with new theme

### Language Switching Flow
1. User clicks globe icon or language menu
2. Calls `setLanguage('en' | 'de')`
3. Context updates state
4. localStorage saves preference
5. All `t.*` references update across app

### Navigation Flow
1. User clicks sidebar link
2. Next.js Link navigates (client-side)
3. `usePathname()` updates active state
4. Sidebar highlights current page
5. Page component mounts with data

## Type Safety Patterns

### Translation Types
```typescript
export type TranslationKeys = typeof translations.en;
// Ensures both languages have same keys
```

### Mock Data Interfaces
```typescript
export interface Asset {
  id: string;
  symbol: string;
  // ... typed fields
}
// Used consistently across components
```

### Component Props
```typescript
interface ChartProps {
  data: ChartData[];
}
// Explicit prop types for all components
```

## Performance Considerations

### Code Splitting
- Route-based splitting via App Router
- Dynamic imports for heavy components (charts)
- Client components only where needed

### Bundle Optimization
- Recharts tree-shakeable imports
- Lucide-react individual icon imports
- shadcn/ui components imported separately

### State Management
- Context for global state (theme, language)
- Local state for page-specific data
- No unnecessary re-renders (proper memoization ready)

## Error Handling Patterns

### Form Validation
```typescript
if (!field || !value) {
  toast.error('Error message');
  return;
}
```

### API Error Handling (Ready)
```typescript
try {
  const data = await api.getPortfolio();
} catch (error) {
  toast.error('Failed to load data');
}
```

## Styling Patterns

### Tailwind Utilities Only
```typescript
className="flex items-center justify-between space-y-0 pb-2"
// No custom CSS classes
```

### Responsive Design
```typescript
className="grid gap-4 md:grid-cols-3"
// Mobile-first responsive utilities
```

### Theme-Aware Colors
```typescript
stroke="hsl(var(--primary))"
// Uses CSS variables for theme support
```

## Testing Strategy (Ready to Implement)

### Unit Tests
- Component rendering tests
- Hook functionality tests
- Utility function tests

### Integration Tests
- Page navigation flows
- Form submission flows
- Theme/language switching

### E2E Tests
- Complete user workflows
- Cross-browser compatibility
- Responsive behavior
