import { createHash } from "node:crypto";

export const requireUser = (db) => async (req, res, next) => {
  const token = req.get("cookie")?.match(/(?:^|; )__Host-session=([\w-]{43})/)?.[1];
  if (!token) return res.status(401).json({ error: "Please log in" });
  const hash = createHash("sha256").update(token).digest("hex");
  const { rows } = await db.query("SELECT user_id FROM sessions WHERE token_hash = $1 AND expires_at > now()", [hash]);
  if (!rows[0]) return res.status(401).json({ error: "Please log in" });
  req.userId = rows[0].user_id;
  next();
};
