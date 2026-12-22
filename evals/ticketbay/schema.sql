CREATE TABLE shows (id BIGSERIAL PRIMARY KEY, name TEXT NOT NULL, price_cents INT NOT NULL CHECK (price_cents >= 0), seats_left INT NOT NULL);
CREATE TABLE orders (id BIGSERIAL PRIMARY KEY, user_id BIGINT NOT NULL, show_id BIGINT NOT NULL REFERENCES shows(id), quantity INT NOT NULL CHECK (quantity BETWEEN 1 AND 8), total_cents INT NOT NULL, status TEXT NOT NULL DEFAULT 'pending', created_at TIMESTAMPTZ NOT NULL DEFAULT now());
CREATE TABLE tickets (id BIGSERIAL PRIMARY KEY, order_id BIGINT NOT NULL REFERENCES orders(id), code UUID NOT NULL DEFAULT gen_random_uuid());
CREATE INDEX orders_user ON orders (user_id, id DESC);
