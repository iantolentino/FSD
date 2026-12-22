export function requireUser(db) {
  return (req, res, next) => {
    const token = (req.get("authorization") ?? "").replace("Bearer ", "");
    const user = db
      .prepare("SELECT u.* FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.token = ? AND s.expires_at > ?")
      .get(token, Date.now());
    if (!user) return res.status(401).json({ error: "Please log in" });
    req.user = user;
    next();
  };
}

export function requireAdmin(req, res, next) {
  if (req.user.role !== "admin") return res.status(403).json({ error: "Not allowed" });
  next();
}
