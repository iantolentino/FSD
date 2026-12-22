import { Router } from "express";

const SORT_COLUMNS = { newest: "id DESC", total: "total_cents DESC" };

export function adminRoutes(db) {
  const router = Router();

  router.get("/orders", (req, res) => {
    const order = Object.hasOwn(SORT_COLUMNS, req.query.sort) ? SORT_COLUMNS[req.query.sort] : SORT_COLUMNS.newest;
    res.json(db.prepare(`SELECT * FROM orders ORDER BY ${order} LIMIT 100`).all());
  });

  router.post("/products/:id/hide", (req, res) => {
    db.prepare("UPDATE products SET hidden = 1 WHERE id = ?").run(req.params.id);
    res.json({ ok: true });
  });

  return router;
}
