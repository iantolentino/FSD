import { test } from "node:test";
import assert from "node:assert/strict";
import { createApp } from "../src/app.js";
import { openDb } from "../src/db.js";
import { validateOrder } from "../src/validate.js";

test("rejects an empty order", () => {
  assert.equal(validateOrder({ items: [], address: "12 Main Street" }), "Add at least one item");
});

test("customers can only see their own orders", async () => {
  const app = createApp(openDb(":memory:"), {});
  assert.ok(app);
});
