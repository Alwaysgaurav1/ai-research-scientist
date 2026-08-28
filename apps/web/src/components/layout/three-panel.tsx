'use client';

import { useUiStore } from '@/stores/ui-store';
import { cn } from '@/lib/utils';
import { Button } from '@/components/ui/button';
import { PanelRightClose, PanelRightOpen, PanelLeftClose, PanelLeftOpen } from 'lucide-react';

interface ThreePanelProps {
  leftPanel: React.ReactNode;
  centerPanel: React.ReactNode;
  rightPanel: React.ReactNode;
}

export function ThreePanel({ leftPanel, centerPanel, rightPanel }: ThreePanelProps) {
  const { sidebarOpen, rightPanelOpen, toggleSidebar, toggleRightPanel } = useUiStore();

  return (
    <div className="flex flex-1 h-[calc(100vh-3.5rem)] overflow-hidden">
      <div className={cn("border-r transition-all duration-300 relative", sidebarOpen ? "w-64" : "w-12")}>
        {sidebarOpen ? leftPanel : (
           <div className="flex justify-center pt-4">
             <Button variant="ghost" size="icon" onClick={toggleSidebar}>
               <PanelLeftOpen className="h-4 w-4" />
             </Button>
           </div>
        )}
      </div>

      <div className="flex-1 flex flex-col overflow-auto relative p-6">
        {centerPanel}
      </div>

      <div className={cn("border-l transition-all duration-300 relative", rightPanelOpen ? "w-80" : "w-12")}>
        {rightPanelOpen ? (
          <div className="flex flex-col h-full">
            <div className="flex items-center justify-between p-2 border-b">
              <span className="font-semibold text-sm">Evidence & Citations</span>
              <Button variant="ghost" size="icon" onClick={toggleRightPanel}>
                <PanelRightClose className="h-4 w-4" />
              </Button>
            </div>
            <div className="flex-1 overflow-auto p-4">
              {rightPanel}
            </div>
          </div>
        ) : (
          <div className="flex justify-center pt-4">
            <Button variant="ghost" size="icon" onClick={toggleRightPanel}>
              <PanelRightOpen className="h-4 w-4" />
            </Button>
          </div>
        )}
      </div>
    </div>
  );
}