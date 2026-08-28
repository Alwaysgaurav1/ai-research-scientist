'use client';

import { cn } from '@/lib/utils';
import { useUiStore } from '@/stores/ui-store';
import { LayoutDashboard, FileText, Target, Lightbulb, Beaker, BrainCircuit, BookOpen } from 'lucide-react';

const items = [
  { id: 'overview', name: 'Overview', icon: LayoutDashboard },
  { id: 'papers', name: 'Papers', icon: FileText, badge: true },
  { id: 'gaps', name: 'Research Gaps', icon: Target },
  { id: 'hypotheses', name: 'Hypotheses', icon: Lightbulb, badge: true },
  { id: 'experiments', name: 'Experiments', icon: Beaker },
  { id: 'models', name: 'ML Models', icon: BrainCircuit },
  { id: 'report', name: 'Report', icon: BookOpen },
];

export function ProjectNav() {
  const { activeTab, setActiveTab } = useUiStore();

  return (
    <nav className="flex flex-col gap-1 p-4">
      {items.map((item) => (
        <button
          key={item.id}
          onClick={() => setActiveTab(item.id)}
          className={cn(
            "flex items-center justify-between px-3 py-2 rounded-md text-sm font-medium transition-colors w-full text-left",
            activeTab === item.id ? "bg-primary/10 text-primary" : "text-muted-foreground hover:bg-muted hover:text-foreground"
          )}
        >
          <div className="flex items-center gap-3">
            <item.icon className="h-4 w-4" />
            {item.name}
          </div>
          {item.badge && (
            <span className="bg-muted px-1.5 py-0.5 rounded-full text-xs font-semibold">0</span>
          )}
        </button>
      ))}
    </nav>
  );
}