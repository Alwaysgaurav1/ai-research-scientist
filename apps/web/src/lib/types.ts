export interface Project {
  id: string;
  user_id: string | null;
  title: string;
  research_question: string;
  description: string | null;
  status: 'active' | 'completed' | 'archived';
  settings: Record<string, unknown> | null;
  paper_count: number;
  hypothesis_count: number;
  created_at: string;
  updated_at: string;
}

export interface ProjectCreate {
  title: string;
  research_question: string;
  description?: string;
  settings?: Record<string, unknown>;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

export interface Paper {
  id: string;
  title: string;
  authors: Array<{name: string; affiliation?: string}>;
  year: number | null;
  abstract: string | null;
  venue: string | null;
  doi: string | null;
  arxiv_id: string | null;
  url: string | null;
  source_type: string;
  created_at: string;
}

export interface Hypothesis {
  id: string;
  project_id: string;
  hypothesis: string;
  motivation: string | null;
  supporting_evidence: unknown[] | null;
  contradicting_evidence: unknown[] | null;
  expected_outcome: string | null;
  risk_level: 'low' | 'medium' | 'high' | null;
  status: 'generated' | 'accepted' | 'rejected' | 'testing';
  created_at: string;
  updated_at: string;
}

export interface Experiment {
  id: string;
  project_id: string;
  hypothesis_id: string | null;
  title: string;
  objective: string | null;
  configuration: Record<string, unknown> | null;
  evaluation_metrics: Record<string, unknown> | null;
  status: 'planned' | 'running' | 'completed' | 'failed';
  results: Record<string, unknown> | null;
  created_at: string;
  updated_at: string;
}

export interface HealthStatus {
  status: string;
  services: {
    database: string;
    redis: string;
    qdrant: string;
  };
  timestamp: string;
}

export interface ApiError {
  detail: string;
  error_code?: string;
}