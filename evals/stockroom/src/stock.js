import { Router } from "express";
import { allow } from "./auth.js";
import { transaction } from "./db.js";

const SORTS = new Map([["name", "name"], ["quantity", "quantity DESC"]]);

export function stockRoutes(db) {
  const router = Router();
  const canEdit = allow("manager", "superadmin");

  router.get("/items", (req, res) => {
    res.json(db.prepare(`SELECT * FROM items ORDER BY ${SORTS.get(req.query.sort) ?? "name"}`).all());
  });

  router.put("/items/:id", canEdit, (req, res) => {
    const { name, quantity, status } = req.body;
    const result = db.prepare("UPDATE items SET name = ?, quantity = ?, status = ? WHERE id = ?").run(name, quantity, status, req.params.id);
    if (!result.changes) return res.status(404).json({ error: "Item not found" });
    res.json({ ok: true });
  });

  router.post("/deliveries/:id/receive", canEdit, (req, res) => {
    const delivery = db.prepare("SELECT * FROM deliveries WHERE id = ?").get(req.params.id);
    if (!delivery) return res.status(404).json({ error: "Delivery not found" });
    transaction(db, () => {
      db.prepare("UPDATE items SET quantity = quantity + ? WHERE id = ?").run(delivery.quantity, delivery.item_id);
      db.prepare("UPDATE deliveries SET status = 'received' WHERE id = ?").run(delivery.id);
    });
    res.json({ ok: true });
  });

  router.post("/transfers/:id/send", canEdit, (req, res) => {
    const sent = transaction(db, () => {
      const transfer = db.prepare("UPDATE transfers SET status = 'sent' WHERE id = ? AND status = 'open' RETURNING *").get(req.params.id);
      if (!transfer) return "This transfer was already sent";
      const { changes } = db
        .prepare("UPDATE items SET quantity = quantity - ? WHERE id = ? AND quantity >= ?")
        .run(transfer.quantity, transfer.item_id, transfer.quantity);
      if (changes) return null;
      db.prepare("UPDATE transfers SET status = 'open' WHERE id = ?").run(transfer.id);
      return "Not enough stock";
    });
    if (sent) return res.status(409).json({ error: sent });
    res.json({ ok: true });
  });

  return router;
}
