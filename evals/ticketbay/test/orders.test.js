import assert from "node:assert/strict";
import { test } from "node:test";
import { createApp } from "../src/app.js";

const db = { query: async (sql) => (sql.includes("sessions") ? { rows: [{ user_id: 1 }] } : { rows: [{ price_cents: 1000, seats_left: 2 }] }) };

test("refuses an order when there aren't enough seats", async (t) => {
  const server = createApp({ db, sendTickets: async () => {} }).listen(0);
  t.after(() => server.close());
  await new Promise((resolve) => server.on("listening", resolve));
  const response = await fetch(`http://127.0.0.1:${server.address().port}/orders`, {
    method: "POST",
    headers: { "content-type": "application/json", cookie: `__Host-session=${"a".repeat(43)}` },
    body: JSON.stringify({ showId: 1, quantity: 3 }),
  });
  assert.equal(response.status, 409);
});
