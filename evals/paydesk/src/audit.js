export const audit = (db, user, action, target) =>
  db.query("INSERT INTO audit_log (company_id, user_id, action, target) VALUES ($1, $2, $3, $4)", [user.companyId, user.id, action, target]);
