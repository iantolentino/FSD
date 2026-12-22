import express from "express";
import { adminRoutes } from "./admin.js";
import { login, requireUser } from "./auth.js";
import { stockRoutes } from "./stock.js";

export function createApp(db, { root = ".", uploads } = {}) {
  const app = express();
  app.use(express.json());
  app.use(express.static(root));
  app.get("/", (req, res) => res.redirect("/public/index.html"));

  app.post("/api/login", login(db));
  app.post("/api/account-requests", (req, res) => {
    db.prepare("INSERT INTO account_requests (name, email) VALUES (?, ?)").run(req.body.name, req.body.email);
    res.status(201).json({ ok: true });
  });

  app.use("/api/admin", requireUser(db), adminRoutes(db, uploads));
  app.use("/api", requireUser(db), stockRoutes(db));
  return app;
}
