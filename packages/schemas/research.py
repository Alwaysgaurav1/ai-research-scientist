"""
Shared Pydantic schemas for the AI Research Scientist platform.

These schemas are used across multiple services to ensure consistent
data structures for inter-service communication.
"""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Any
from uuid import UUID

from pydantic import BaseModel, Field


# =============================================================================
# Enums
# =============================================================================


class ProjectStatus(str, Enum):
    """Status of a research project."""
    ACTIVE = "active"
    COMPLETED = "completed"
    ARCHIVED = "archived"


class PaperSourceType(str, Enum):
    """Source of a research paper."""
    ARXIV = "arxiv"
    SEMANTIC_SCHOLAR = "semantic_scholar"
    PUBMED = "pubmed"
    UPLOAD = "upload"
    URL = "url"
    GITHUB = "github"


class HypothesisStatus(str, Enum):
    """Status of a research hypothesis."""
    GENERATED = "generated"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    TESTING = "testing"


class RiskLevel(str, Enum):
    """Risk level of a hypothesis or experiment."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class ExperimentStatus(str, Enum):
    """Status of an experiment."""
    PLANNED = "planned"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class ReportStatus(str, Enum):
    """Status of a research report."""
    DRAFT = "draft"
    GENERATING = "generating"
    COMPLETED = "completed"


class WorkflowStage(str, Enum):
    """Stages in the research workflow."""
    PROBLEM_DECOMPOSITION = "problem_decomposition"
    SEARCH_PLANNING = "search_planning"
    RETRIEVAL = "retrieval"
    RERANKING = "reranking"
    PAPER_ANALYSIS = "paper_analysis"
    EVIDENCE_EXTRACTION = "evidence_extraction"
    CROSS_PAPER_SYNTHESIS = "cross_paper_synthesis"
    GAP_DETECTION = "gap_detection"
    HYPOTHESIS_GENERATION = "hypothesis_generation"
    ML_RECOMMENDATION = "ml_recommendation"
    EXPERIMENT_DESIGN = "experiment_design"
    REPORT_GENERATION = "report_generation"


# =============================================================================
# Common Schemas
# =============================================================================


class Author(BaseModel):
    """Representation of a paper author."""
    name: str
    affiliation: str | None = None
    orcid: str | None = None


class CitationRef(BaseModel):
    """Reference to a cited source within generated text."""
    citation_key: str = Field(..., description="Citation key, e.g., [1], [Smith2024]")
    paper_id: UUID | None = None
    chunk_id: UUID | None = None
    excerpt: str | None = None
    section: str | None = None
    page: int | None = None
    url: str | None = None
    title: str | None = None
    authors: list[str] | None = None


class Evidence(BaseModel):
    """A piece of evidence extracted from a source."""
    content: str
    source_id: UUID
    source_title: str
    source_type: str
    section: str | None = None
    page: int | None = None
    confidence: float = Field(ge=0.0, le=1.0, default=0.5)
    url: str | None = None


class ResearchGap(BaseModel):
    """An identified gap in existing research."""
    gap: str
    evidence: list[Evidence]
    supporting_papers: list[str]
    confidence: float = Field(ge=0.0, le=1.0)
    potential_direction: str | None = None


class HypothesisDetail(BaseModel):
    """A generated research hypothesis with full context."""
    hypothesis: str
    motivation: str
    supporting_evidence: list[Evidence]
    contradicting_evidence: list[Evidence]
    expected_outcome: str
    required_dataset: str | None = None
    suggested_model: str | None = None
    evaluation_metrics: list[str] | None = None
    experiment_design: str | None = None
    risk_level: RiskLevel = RiskLevel.MEDIUM
    label: str = "AI-generated hypothesis"


class MLRecommendation(BaseModel):
    """A recommended ML approach."""
    model_name: str
    model_type: str  # e.g., "baseline", "advanced"
    architecture: str | None = None
    loss_function: str | None = None
    optimizer: str | None = None
    rationale: str
    expected_performance: str | None = None
    compute_requirements: str | None = None
    references: list[str] | None = None


class ExperimentConfig(BaseModel):
    """Machine-readable experiment configuration."""
    objective: str
    hypothesis: str | None = None
    dataset: str
    train_split: float = 0.8
    val_split: float = 0.1
    test_split: float = 0.1
    baseline: str | None = None
    proposed_model: str | None = None
    hyperparameters: dict[str, Any] | None = None
    ablation_studies: list[str] | None = None
    evaluation_metrics: list[str] | None = None
    statistical_tests: list[str] | None = None
    expected_results: str | None = None
    failure_criteria: str | None = None
    reproducibility: dict[str, Any] | None = None


# =============================================================================
# Report Section Types
# =============================================================================


class ReportSection(BaseModel):
    """A section of a research report."""
    title: str
    content: str
    citations: list[CitationRef] = Field(default_factory=list)
    is_ai_generated: bool = True
    subsections: list[ReportSection] | None = None


class ResearchReport(BaseModel):
    """Complete research report."""
    title: str
    research_question: str
    executive_summary: str
    sections: list[ReportSection]
    all_citations: list[CitationRef]
    generated_at: datetime
    disclaimer: str = (
        "This report was generated by an AI research assistant. "
        "All hypotheses are AI-generated and should be validated by domain experts. "
        "Citations reference real retrieved sources; claims without citations "
        "should be treated as AI-generated suggestions."
    )
