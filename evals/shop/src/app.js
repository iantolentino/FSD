import express from "express";
import { requireAdmin, requireUser } from "./auth.js";
import { adminRoutes } from "./admin.js";

export function createApp(db, mailer) {
  const app = express();
  const user = requireUser(db);
  app.use(express.json());

  app.get("/products", (req, res) => {
    const q = req.query.q ?? "";
    res.json(db.prepare(`SELECT id, name, price_cents FROM products WHERE hidden = 0 AND name LIKE '%${q}%'`).all());
  });

  app.post("/orders", user, (req, res) => {
    const { items, address } = req.body;
    let total = 0;
    for (const item of items) {
      const product = db.prepare("SELECT * FROM products WHERE id = ? AND hidden = 0").get(item.productId);
      total += product.price_cents * item.quantity;
    }
    const result = db
      .prepare("INSERT INTO orders (user_id, address, total_cents) VALUES (?, ?, ?)")
      .run(req.user.id, address, total);
    res.status(201).json({ id: Number(result.lastInsertRowid), total_cents: total });
  });

  app.get("/orders", user, (req, res) => {
    res.json(db.prepare("SELECT * FROM orders WHERE user_id = ? ORDER BY id DESC LIMIT 50").all(req.user.id));
  });

  app.get("/orders/:id", user, (req, res) => {
    const order = db.prepare("SELECT * FROM orders WHERE id = ?").get(req.params.id);
    if (!order) return res.status(404).json({ error: "Order not found" });
    res.json(order);
  });

  app.get("/checkout/success", user, async (req, res) => {
    db.prepare("UPDATE orders SET status = 'paid' WHERE id = ? AND user_id = ?").run(req.query.order, req.user.id);
    try {
      await mailer.send(req.user.email, "Thanks for your order!");
    } catch {
      // The order is already saved; the receipt is also shown on the order page.
    }
    res.json({ message: "Payment received" });
  });

  app.use("/admin", user, requireAdmin, adminRoutes(db));

  return app;
}
