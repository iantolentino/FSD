import express, { Router } from "express";
import { writeFileSync } from "node:fs";
import { join } from "node:path";
import { allow } from "./auth.js";

const ROLES = ["staff", "manager", "superadmin"];

export function adminRoutes(db, uploads = "public/uploads") {
  const router = Router();
  router.use(allow("superadmin"));

  router.put("/users/:id/role", (req, res) => {
    if (!ROLES.includes(req.body?.role)) return res.status(400).json({ error: "Unknown role" });
    db.prepare("UPDATE users SET role = ? WHERE id = ?").run(req.body.role, req.params.id);
    res.json({ ok: true });
  });

  router.post("/logo", express.raw({ type: () => true, limit: "20mb" }), (req, res) => {
    writeFileSync(join(uploads, req.query.name), req.body);
    res.json({ url: `/public/uploads/${req.query.name}` });
  });

  return router;
}
