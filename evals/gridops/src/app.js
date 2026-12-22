import { randomBytes } from "node:crypto";
import express from "express";

export function createApp({ db, sendToBreaker }) {
  const app = express();
  app.use(express.json({ limit: "10kb" }));
  app.use("/control", express.static("web"));

  app.use("/api", async (req, res, next) => {
    const { rows } = await db.query("SELECT id, company_id, role FROM api_keys WHERE key = $1", [req.get("x-api-key") ?? ""]);
    if (!rows[0]) return res.status(401).json({ error: "Unknown API key" });
    req.key = rows[0];
    next();
  });

  app.get("/api/me", (req, res) => res.json({ role: req.key.role }));

  app.get("/api/breakers", async (req, res) => {
    const { rows } = await db.query("SELECT id, name, state FROM breakers WHERE company_id = $1 ORDER BY name LIMIT 500", [req.key.company_id]);
    res.json(rows);
  });

  app.post("/api/breakers/:id/state", async (req, res) => {
    const { state } = req.body ?? {};
    if (!["open", "closed"].includes(state)) return res.status(400).json({ error: "State must be open or closed" });
    const { rows } = await db.query("SELECT id FROM breakers WHERE id = $1 AND company_id = $2", [req.params.id, req.key.company_id]);
    if (!rows[0]) return res.status(404).json({ error: "Breaker not found" });
    await db.query("INSERT INTO commands (company_id, breaker_id, key_id, state) VALUES ($1, $2, $3, $4)", [req.key.company_id, rows[0].id, req.key.id, state]);
    await sendToBreaker(rows[0].id, state);
    res.status(202).json({ ok: true });
  });

  app.post("/api/keys", async (req, res) => {
    if (req.key.role !== "operator") return res.status(403).json({ error: "Not allowed" });
    const { name, role } = req.body ?? {};
    if (typeof name !== "string" || !["viewer", "operator"].includes(role)) return res.status(400).json({ error: "Choose a name and a role" });
    const key = randomBytes(32).toString("base64url");
    await db.query("INSERT INTO api_keys (company_id, name, role, key) VALUES ($1, $2, $3, $4)", [req.key.company_id, name, role, key]);
    res.status(201).json({ key });
  });

  return app;
}
