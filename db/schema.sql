-- Beautify / SkinIQ standalone PostgreSQL 17 schema (replaces managed Supabase dependency)
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS skiniq_sessions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL,
  skin_type TEXT NOT NULL CHECK (skin_type IN ('oily', 'dry', 'combination', 'normal', 'sensitive')),
  concerns TEXT[] NOT NULL,
  age INTEGER NOT NULL CHECK (age BETWEEN 13 AND 120),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS skiniq_results (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  session_id UUID NOT NULL REFERENCES skiniq_sessions(id) ON DELETE CASCADE,
  summary TEXT NOT NULL,
  recommendations JSONB NOT NULL DEFAULT '[]'::jsonb,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_skiniq_sessions_user ON skiniq_sessions (user_id, created_at DESC);
