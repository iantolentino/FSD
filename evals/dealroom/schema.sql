CREATE TABLE documents (id INTEGER PRIMARY KEY, workspace_id INTEGER NOT NULL, name TEXT NOT NULL, content TEXT NOT NULL);
CREATE TABLE share_links (token TEXT PRIMARY KEY, document_id INTEGER NOT NULL REFERENCES documents(id), expires_at TEXT NOT NULL, cancelled INTEGER NOT NULL DEFAULT 0);
