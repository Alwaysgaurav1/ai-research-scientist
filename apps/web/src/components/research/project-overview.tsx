'use client';

import { Project } from '@/lib/types';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { useToast } from '@/components/ui/use-toast';
import { FileText, Lightbulb, Beaker } from 'lucide-react';

export function ProjectOverview({ project }: { project: Project }) {
  const { toast } = useToast();

  const handleStartResearch = () => {
    toast({
      title: "Feature coming soon",
      description: "Research orchestration available in Phase 5",
    });
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold tracking-tight mb-2">{project.title}</h1>
        <div className="flex items-center gap-2 mb-6">
          <span className="bg-primary/10 text-primary text-sm px-2 py-1 rounded-md capitalize">
            {project.status}
          </span>
          <span className="text-muted-foreground text-sm">
            Created {new Date(project.created_at).toLocaleDateString()}
          </span>
        </div>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Research Question</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-lg font-medium">{project.research_question}</p>
          {project.description && (
            <p className="text-muted-foreground mt-4">{project.description}</p>
          )}
        </CardContent>
      </Card>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Card>
          <CardContent className="pt-6 flex flex-col items-center justify-center">
            <FileText className="h-8 w-8 text-blue-500 mb-2" />
            <span className="text-2xl font-bold">{project.paper_count}</span>
            <span className="text-muted-foreground text-sm">Papers</span>
          </CardContent>
        </Card>
        <Card>
          <CardContent className="pt-6 flex flex-col items-center justify-center">
            <Lightbulb className="h-8 w-8 text-yellow-500 mb-2" />
            <span className="text-2xl font-bold">{project.hypothesis_count}</span>
            <span className="text-muted-foreground text-sm">Hypotheses</span>
          </CardContent>
        </Card>
        <Card>
          <CardContent className="pt-6 flex flex-col items-center justify-center">
            <Beaker className="h-8 w-8 text-green-500 mb-2" />
            <span className="text-2xl font-bold">0</span>
            <span className="text-muted-foreground text-sm">Experiments</span>
          </CardContent>
        </Card>
      </div>

      <div className="flex gap-4">
        <Button onClick={handleStartResearch} size="lg">Start Research</Button>
        <Button variant="outline" size="lg">Upload Papers</Button>
        <Button variant="secondary" size="lg">View Report</Button>
      </div>
    </div>
  );
}