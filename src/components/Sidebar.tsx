import {
  BarChart3,
  BookOpen,
  ClipboardList,
  Compass,
  FileCode2,
  Home,
  X,
} from 'lucide-react';
import type { ModelMetrics, PageRoute } from '../types/career';

interface SidebarProps {
  activePage: PageRoute;
  onNavigate: (page: PageRoute) => void;
  hasPrediction: boolean;
  metrics: ModelMetrics;
  mobileOpen: boolean;
  onCloseMobile: () => void;
}

const NAV_ITEMS: Array<{ id: PageRoute; label: string; icon: typeof Home }> = [
  { id: 'home', label: 'Home', icon: Home },
  { id: 'assessment', label: 'Student Assessment', icon: ClipboardList },
  { id: 'recommendations', label: 'Recommendations', icon: BarChart3 },
  { id: 'details', label: 'Career Details', icon: BookOpen },
  { id: 'about', label: 'About Project', icon: FileCode2 },
];

export function Sidebar({
  activePage,
  onNavigate,
  hasPrediction,
  metrics,
  mobileOpen,
  onCloseMobile,
}: SidebarProps) {
  const handleSelect = (page: PageRoute) => {
    onNavigate(page);
    onCloseMobile();
  };

  const navContent = (
    <div className="flex h-full flex-col bg-[#0B132B] text-slate-100">
      <div className="flex items-center justify-between px-6 py-5 border-b border-white/10">
        <button
          type="button"
          onClick={() => handleSelect('home')}
          className="flex items-center gap-2.5 text-left focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-purple-400 rounded-md"
        >
          <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-[#6D28D9] text-white shrink-0">
            <Compass className="h-4 w-4" />
          </span>
          <span className="font-display text-base font-bold tracking-tight text-white whitespace-nowrap">
            CareerML
          </span>
        </button>
        <button
          type="button"
          onClick={onCloseMobile}
          aria-label="Close navigation"
          className="lg:hidden rounded-md p-1.5 text-slate-300 hover:bg-white/10 hover:text-white"
        >
          <X className="h-5 w-5" />
        </button>
      </div>

      <nav className="flex-1 px-3 py-5 space-y-1" aria-label="Main navigation">
        {NAV_ITEMS.map((item) => {
          const Icon = item.icon;
          const isActive = activePage === item.id;
          return (
            <button
              key={item.id}
              type="button"
              onClick={() => handleSelect(item.id)}
              className={`w-full flex items-center justify-between gap-3 px-3.5 py-2.5 rounded-lg text-sm font-medium transition-colors whitespace-nowrap focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-purple-400 ${
                isActive
                  ? 'bg-[#6D28D9] text-white'
                  : 'text-slate-300 hover:bg-white/8 hover:text-white'
              }`}
            >
              <span className="flex items-center gap-3 min-w-0">
                <Icon className="h-4 w-4 shrink-0" />
                <span className="truncate">{item.label}</span>
              </span>
              {item.id === 'recommendations' && hasPrediction && (
                <span className="text-[11px] font-mono tabular-nums text-purple-200">
                  Ready
                </span>
              )}
            </button>
          );
        })}
      </nav>

      <div className="px-6 py-5 border-t border-white/10 text-xs text-slate-300 space-y-2">
        <p className="font-medium text-slate-100">Trained ML Model</p>
        <div className="space-y-1 text-slate-400">
          <p className="flex items-center justify-between gap-2">
            <span>Classifier</span>
            <span className="font-mono text-slate-200">Random Forest</span>
          </p>
          <p className="flex items-center justify-between gap-2">
            <span>Test Accuracy</span>
            <span className="font-mono tabular-nums text-purple-300 font-medium">
              {(metrics.accuracy * 100).toFixed(1)}%
            </span>
          </p>
          <p className="flex items-center justify-between gap-2">
            <span>Weighted F1</span>
            <span className="font-mono tabular-nums text-slate-200">
              {(metrics.f1_weighted * 100).toFixed(1)}%
            </span>
          </p>
          <p className="flex items-center justify-between gap-2">
            <span>Estimators</span>
            <span className="font-mono tabular-nums text-slate-200">
              {metrics.n_estimators} trees
            </span>
          </p>
        </div>
      </div>
    </div>
  );

  return (
    <>
      <aside className="hidden lg:fixed lg:inset-y-0 lg:left-0 lg:z-30 lg:block lg:w-64">
        {navContent}
      </aside>

      {mobileOpen && (
        <div className="fixed inset-0 z-50 lg:hidden">
          <div
            className="fixed inset-0 bg-slate-950/60 backdrop-blur-xs"
            onClick={onCloseMobile}
            aria-hidden="true"
          />
          <aside className="fixed inset-y-0 left-0 w-72 max-w-[85vw] shadow-xl">
            {navContent}
          </aside>
        </div>
      )}
    </>
  );
}
