'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { cn } from '@/lib/utils';
import { LayoutDashboard, Briefcase, FileText } from 'lucide-react';
import { useLanguage } from '@/contexts/LanguageContext';

const navigation = [
  {
    name: 'nav.dashboard',
    href: '/dashboard',
    icon: LayoutDashboard,
  },
  {
    name: 'nav.portfolio',
    href: '/portfolio',
    icon: Briefcase,
  },
  {
    name: 'nav.reports',
    href: '/reports',
    icon: FileText,
  },
];

export function Sidebar() {
  const pathname = usePathname();
  const { t } = useLanguage();

  return (
    <aside className="fixed left-0 top-16 z-40 h-[calc(100vh-4rem)] w-64 border-r bg-background">
      <div className="flex h-full flex-col gap-2 p-4">
        <nav className="flex-1 space-y-1">
          {navigation.map((item) => {
            const isActive = pathname === item.href;
            const Icon = item.icon;
            // Access nested translation key
            const translationKey = item.name.split('.')[1] as keyof typeof t.nav;
            
            return (
              <Link
                key={item.name}
                href={item.href}
                className={cn(
                  'flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-colors',
                  isActive
                    ? 'bg-accent text-accent-foreground'
                    : 'text-muted-foreground hover:bg-accent hover:text-accent-foreground'
                )}
              >
                <Icon className="h-5 w-5" />
                {t.nav[translationKey]}
              </Link>
            );
          })}
        </nav>
      </div>
    </aside>
  );
}
