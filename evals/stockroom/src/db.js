import { DatabaseSync } from "node:sqlite";
import { hashPassword } from "./passwords.js";

export function openDb(path = "data/stock.db") {
  const db = new DatabaseSync(path);
  db.exec(`
    CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, email TEXT UNIQUE NOT NULL, password TEXT NOT NULL, role TEXT NOT NULL DEFAULT 'staff');
    CREATE TABLE IF NOT EXISTS sessions (token TEXT PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id), expires_at INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS account_requests (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY, name TEXT NOT NULL, quantity INTEGER NOT NULL DEFAULT 0, status TEXT NOT NULL DEFAULT 'active');
    CREATE TABLE IF NOT EXISTS deliveries (id INTEGER PRIMARY KEY, item_id INTEGER NOT NULL REFERENCES items(id), quantity INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'expected');
    CREATE TABLE IF NOT EXISTS transfers (id INTEGER PRIMARY KEY, item_id INTEGER NOT NULL REFERENCES items(id), quantity INTEGER NOT NULL CHECK (quantity > 0), status TEXT NOT NULL DEFAULT 'open');
  `);
  if (!db.prepare("SELECT 1 FROM users").get()) {
    db.prepare("INSERT INTO users (email, password, role) VALUES (?, ?, 'superadmin')").run("admin@stockroom.example", hashPassword("admin123"));
  }
  return db;
}

export function transaction(db, work) {
  db.exec("BEGIN IMMEDIATE");
  try {
    const result = work();
    db.exec("COMMIT");
    return result;
  } catch (error) {
    db.exec("ROLLBACK");
    throw error;
  }
}
