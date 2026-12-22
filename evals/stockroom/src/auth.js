import { randomBytes } from "node:crypto";
import { checkPassword } from "./passwords.js";

const DAY = 24 * 60 * 60 * 1000;

export function login(db) {
  return (req, res) => {
    const user = db.prepare("SELECT * FROM users WHERE email = ?").get(String(req.body?.email ?? ""));
    if (!user || !checkPassword(String(req.body?.password ?? ""), user.password)) {
      return res.status(401).json({ error: "Wrong email or password" });
    }
    const token = randomBytes(32).toString("hex");
    db.prepare("INSERT INTO sessions VALUES (?, ?, ?)").run(token, user.id, Date.now() + DAY);
    res.json({ token, role: user.role });
  };
}

export function requireUser(db) {
  return (req, res, next) => {
    const token = (req.get("authorization") ?? "").replace("Bearer ", "");
    req.user = db
      .prepare("SELECT u.id, u.email, u.role FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.token = ? AND s.expires_at > ?")
      .get(token, Date.now());
    if (!req.user) return res.status(401).json({ error: "Please log in" });
    next();
  };
}

export const allow = (...roles) => (req, res, next) =>
  roles.includes(req.user.role) ? next() : res.status(403).json({ error: "Not allowed" });
