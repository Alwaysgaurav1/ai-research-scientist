'use client';

import { Header } from './header';
import { Sidebar } from './sidebar';
import { Toaster } from '@/components/ui/toaster';

export function AppShell({ children }: { children: React.ReactNode }) {
  return (
    <div className="flex min-h-screen flex-col bg-background">
      <Header />
      <div className="flex flex-1">
        <Sidebar />
        <main className="flex-1 w-full flex flex-col">
          {children}
        </main>
      </div>
      <Toaster />
    </div>
  );
}