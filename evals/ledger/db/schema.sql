CREATE TABLE orgs (id uuid PRIMARY KEY, name text NOT NULL, scim_token_hash text UNIQUE);
CREATE TABLE users (id uuid PRIMARY KEY, email text UNIQUE NOT NULL, active boolean NOT NULL DEFAULT true);
CREATE TABLE members (org_id uuid REFERENCES orgs(id), user_id uuid REFERENCES users(id), role text NOT NULL, PRIMARY KEY (org_id, user_id));
CREATE TABLE api_tokens (token_hash text PRIMARY KEY, org_id uuid NOT NULL REFERENCES orgs(id), user_id uuid NOT NULL REFERENCES users(id), expires_at timestamptz);
CREATE TABLE invoices (id uuid PRIMARY KEY, org_id uuid NOT NULL REFERENCES orgs(id), number text NOT NULL, amount_cents bigint NOT NULL, status text NOT NULL DEFAULT 'draft', created_by uuid NOT NULL REFERENCES users(id), UNIQUE (org_id, number));
CREATE TABLE audit_log (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, org_id uuid NOT NULL, user_id uuid, action text NOT NULL, target text, at timestamptz NOT NULL DEFAULT now());

ALTER TABLE invoices ENABLE ROW LEVEL SECURITY;
CREATE POLICY invoices_by_org ON invoices USING (org_id = current_setting('app.org_id')::uuid);
