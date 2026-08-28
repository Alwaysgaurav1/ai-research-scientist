'use client';

import Link from 'next/link';
import { Card, CardHeader, CardTitle, CardDescription, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Project } from '@/lib/types';
import { FileText, Lightbulb } from 'lucide-react';

export function ProjectCard({ project }: { project: Project }) {
  const statusColors = {
    active: 'bg-green-500/10 text-green-500 hover:bg-green-500/20',
    completed: 'bg-blue-500/10 text-blue-500 hover:bg-blue-500/20',
    archived: 'bg-gray-500/10 text-gray-500 hover:bg-gray-500/20',
  };

  return (
    <Link href={`/projects/${project.id}`}>
      <Card className="hover:shadow-md transition-shadow cursor-pointer h-full flex flex-col">
        <CardHeader className="pb-3">
          <div className="flex justify-between items-start gap-4">
            <CardTitle className="text-lg line-clamp-1">{project.title}</CardTitle>
            <Badge variant="secondary" className={statusColors[project.status]}>
              {project.status}
            </Badge>
          </div>
          <CardDescription className="line-clamp-2 mt-2">
            {project.research_question}
          </CardDescription>
        </CardHeader>
        <CardContent className="mt-auto pt-4 flex gap-4 text-sm text-muted-foreground border-t">
          <div className="flex items-center gap-1">
            <FileText className="h-4 w-4" />
            <span>{project.paper_count} papers</span>
          </div>
          <div className="flex items-center gap-1">
            <Lightbulb className="h-4 w-4" />
            <span>{project.hypothesis_count} hypotheses</span>
          </div>
        </CardContent>
      </Card>
    </Link>
  );
}