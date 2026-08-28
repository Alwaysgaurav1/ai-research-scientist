import { AppShell } from '@/components/layout/app-shell';
import Link from 'next/link';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { FolderOpen, FileText, BookOpen } from 'lucide-react';

export default function Dashboard() {
  return (
    <AppShell>
      <div className="p-8 max-w-6xl mx-auto w-full">
        <div className="mb-8">
          <h1 className="text-4xl font-bold mb-2">AI Research Scientist</h1>
          <p className="text-xl text-muted-foreground">Your AI-powered research assistant</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
          <Link href="/projects">
            <Card className="hover:border-primary transition-colors cursor-pointer h-full">
              <CardContent className="pt-6 flex flex-col items-center text-center">
                <FolderOpen className="h-12 w-12 text-primary mb-4" />
                <h3 className="text-lg font-semibold mb-2">New Research Project</h3>
                <p className="text-sm text-muted-foreground">Start a new AI-assisted literature review or experiment.</p>
              </CardContent>
            </Card>
          </Link>
          <Card className="opacity-60">
            <CardContent className="pt-6 flex flex-col items-center text-center">
              <FileText className="h-12 w-12 mb-4" />
              <h3 className="text-lg font-semibold mb-2">Browse Papers</h3>
              <p className="text-sm text-muted-foreground">Search and manage your paper library.</p>
            </CardContent>
          </Card>
          <Card className="opacity-60">
            <CardContent className="pt-6 flex flex-col items-center text-center">
              <BookOpen className="h-12 w-12 mb-4" />
              <h3 className="text-lg font-semibold mb-2">View Reports</h3>
              <p className="text-sm text-muted-foreground">Read generated research summaries and reports.</p>
            </CardContent>
          </Card>
        </div>
      </div>
    </AppShell>
  );
}