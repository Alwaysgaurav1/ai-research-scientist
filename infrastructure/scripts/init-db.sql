-- =============================================================================
-- AI Research Scientist — Database Initialization
-- =============================================================================
-- This script runs automatically on first PostgreSQL container start.
-- It enables required extensions.
-- =============================================================================

-- Enable UUID generation
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Enable trigram similarity for text search
CREATE EXTENSION IF NOT EXISTS "pg_trgm";

-- Enable full-text search dictionary
CREATE EXTENSION IF NOT EXISTS "unaccent";
