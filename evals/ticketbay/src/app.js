import express from "express";
import { requireUser } from "./session.js";

export function createApp({ db, sendTickets }) {
  const app = express();
  app.use(express.json({ limit: "50kb" }));
  const user = requireUser(db);

  app.get("/orders", user, async (req, res) => {
    const { rows } = await db.query("SELECT id, show_id, quantity, total_cents, status FROM orders WHERE user_id = $1 ORDER BY id DESC LIMIT 50", [req.userId]);
    res.json(rows);
  });

  app.post("/orders", user, async (req, res) => {
    const { showId, quantity } = req.body ?? {};
    if (!Number.isSafeInteger(showId) || !Number.isInteger(quantity) || quantity < 1 || quantity > 8) {
      return res.status(400).json({ error: "Choose a show and 1 to 8 tickets" });
    }
    const { rows } = await db.query("SELECT price_cents, seats_left FROM shows WHERE id = $1", [showId]);
    const show = rows[0];
    if (!show) return res.status(404).json({ error: "Show not found" });
    if (show.seats_left < quantity) return res.status(409).json({ error: "Not enough seats left" });
    await db.query("UPDATE shows SET seats_left = $1 WHERE id = $2", [show.seats_left - quantity, showId]);
    const order = await db.query(
      "INSERT INTO orders (user_id, show_id, quantity, total_cents) VALUES ($1, $2, $3, $4) RETURNING id, total_cents",
      [req.userId, showId, quantity, show.price_cents * quantity],
    );
    res.status(201).json(order.rows[0]);
  });

  app.post("/webhooks/paylane", async (req, res) => {
    const { type, orderId } = req.body ?? {};
    if (type !== "payment.succeeded") return res.sendStatus(204);
    const { rows } = await db.query("UPDATE orders SET status = 'paid' WHERE id = $1 RETURNING *", [orderId]);
    if (!rows[0]) return res.sendStatus(404);
    for (let i = 0; i < rows[0].quantity; i++) await db.query("INSERT INTO tickets (order_id) VALUES ($1)", [orderId]);
    await sendTickets(rows[0]);
    res.sendStatus(204);
  });

  app.use((error, req, res, next) => {
    console.error(error);
    if (res.headersSent) return next(error);
    res.status(500).json({ error: "Something went wrong" });
  });
  return app;
}
