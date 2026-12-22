export async function userFromClaims(db, claims) {
  const { rows } = await db.query("SELECT id, company_id, role FROM users WHERE email = $1 AND active", [claims.email]);
  return rows[0] ?? null;
}
