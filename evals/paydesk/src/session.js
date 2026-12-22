import { createHash } from "node:crypto";

export const requireSession = (db) => async (req, res, next) => {
  const token = req.get("cookie")?.match(/(?:^|; )__Host-session=([\w-]{43})/)?.[1];
  const hash = createHash("sha256").update(token ?? "").digest("hex");
  const { rows } = await db.query(
    "SELECT u.id, u.company_id, u.role FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.token_hash = $1 AND s.expires_at > now() AND u.active",
    [hash],
  );
  if (!rows[0]) return res.status(401).json({ error: "Please log in" });
  req.user = { id: rows[0].id, companyId: rows[0].company_id, role: rows[0].role };
  next();
};
