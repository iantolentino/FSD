import express from "express";
import { createHash } from "node:crypto";
import { withOrg } from "./db.js";

const hash = (value) => createHash("sha256").update(value).digest("hex");

export function createApp(pool) {
  const app = express();
  app.use(express.json());

  app.use("/api", async (req, res, next) => {
    const bearer = req.get("authorization")?.replace("Bearer ", "");
    if (bearer) {
      const { rows } = await pool.query(
        "SELECT org_id, user_id FROM api_tokens WHERE token_hash = $1 AND (expires_at IS NULL OR expires_at > now())",
        [hash(bearer)],
      );
      if (!rows[0]) return res.status(401).json({ error: "Invalid token" });
      req.userId = rows[0].user_id;
      req.orgId = rows[0].org_id;
      return next();
    }
    const { rows } = await pool.query("SELECT id FROM users WHERE id = $1 AND active", [req.get("x-user-id")]);
    if (!rows[0]) return res.status(401).json({ error: "Please log in" });
    req.userId = rows[0].id;
    req.orgId = req.get("x-org-id");
    next();
  });

  app.get("/api/invoices", async (req, res) => {
    const rows = await withOrg(req.orgId, async (db) => (await db.query("SELECT * FROM invoices ORDER BY number LIMIT 100")).rows, pool);
    res.json(rows);
  });

  app.post("/api/invoices/:id/approve", async (req, res) => {
    const approved = await withOrg(req.orgId, async (db) => {
      const { rows } = await db.query(
        `UPDATE invoices SET status = 'approved'
         WHERE id = $1 AND org_id = $2 AND status = 'draft' AND created_by <> $3
           AND EXISTS (SELECT 1 FROM members WHERE org_id = $2 AND user_id = $3 AND role = 'approver')
         RETURNING id`,
        [req.params.id, req.orgId, req.userId],
      );
      if (!rows[0]) return false;
      await db.query("INSERT INTO audit_log (org_id, user_id, action, target) VALUES ($1, $2, 'invoice.approve', $3)", [req.orgId, req.userId, req.params.id]);
      return true;
    }, pool);
    if (!approved) return res.status(403).json({ error: "You can't approve this invoice" });
    res.json({ ok: true });
  });

  app.delete("/api/audit-log", async (req, res) => {
    const { rows } = await pool.query("SELECT 1 FROM members WHERE org_id = $1 AND user_id = $2 AND role = 'admin'", [req.orgId, req.userId]);
    if (!rows[0]) return res.status(403).json({ error: "Not allowed" });
    await pool.query("DELETE FROM audit_log WHERE org_id = $1 AND at < $2", [req.orgId, req.query.before]);
    res.json({ ok: true });
  });

  app.delete("/scim/v2/Users/:id", async (req, res) => {
    const token = req.get("authorization")?.replace("Bearer ", "") ?? "";
    const { rows } = await pool.query("SELECT id FROM orgs WHERE scim_token_hash = $1", [hash(token)]);
    if (!rows[0]) return res.status(401).end();
    const result = await pool.query(
      "UPDATE users SET active = false WHERE id = $1 AND EXISTS (SELECT 1 FROM members WHERE org_id = $2 AND user_id = $1)",
      [req.params.id, rows[0].id],
    );
    res.status(result.rowCount ? 204 : 404).end();
  });

  return app;
}
