CREATE TABLE IF NOT EXISTS feedback_submissions (
  id TEXT PRIMARY KEY,
  airport TEXT NOT NULL,
  category TEXT NOT NULL,
  occurred_at TEXT NOT NULL,
  region TEXT NOT NULL,
  network TEXT NOT NULL,
  client TEXT NOT NULL,
  node_region TEXT,
  recovery TEXT NOT NULL,
  description TEXT NOT NULL,
  nickname TEXT NOT NULL DEFAULT '匿名',
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'published', 'rejected', 'resolved')),
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  reviewed_at TEXT,
  published_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_feedback_status_created ON feedback_submissions(status, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_feedback_airport_status ON feedback_submissions(airport, status, created_at DESC);
