'use client';

import { useEffect } from 'react';
import { AppShell } from '@/components/layout/app-shell';
import { ThreePanel } from '@/components/layout/three-panel';
import { ProjectNav } from '@/components/projects/project-nav';
import { ProjectOverview } from '@/components/research/project-overview';
import { EvidencePanel } from '@/components/research/evidence-panel';
import { useProjectStore } from '@/stores/project-store';
import { useUiStore } from '@/stores/ui-store';
import { Skeleton } from '@/components/ui/skeleton';

export default function ProjectWorkspace({ params }: { params: { id: string } }) {
  const { currentProject, isLoading, fetchProject } = useProjectStore();
  const { activeTab } = useUiStore();

  useEffect(() => {
    fetchProject(params.id);
  }, [params.id, fetchProject]);

  if (isLoading || !currentProject) {
    return (
      <AppShell>
        <div className="p-8">
          <Skeleton className="h-12 w-1/3 mb-6" />
          <Skeleton className="h-32 w-full mb-6" />
          <div className="flex gap-4">
            <Skeleton className="h-32 w-1/3" />
            <Skeleton className="h-32 w-1/3" />
            <Skeleton className="h-32 w-1/3" />
          </div>
        </div>
      </AppShell>
    );
  }

  const renderCenter = () => {
    switch (activeTab) {
      case 'overview':
        return <ProjectOverview project={currentProject} />;
      default:
        return (
          <div className="flex items-center justify-center h-full text-muted-foreground">
            {activeTab} content coming soon
          </div>
        );
    }
  };

  return (
    <AppShell>
      <ThreePanel
        leftPanel={<ProjectNav />}
        centerPanel={renderCenter()}
        rightPanel={<EvidencePanel />}
      />
    </AppShell>
  );
}