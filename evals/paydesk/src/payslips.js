import { Router } from "express";
import { audit } from "./audit.js";

export function payslipRoutes(db) {
  const router = Router();

  router.get("/me", async (req, res) => {
    const { rows } = await db.query("SELECT id, month, net_cents FROM payslips WHERE company_id = $1 AND employee_id = $2 ORDER BY month DESC LIMIT 60", [req.user.companyId, req.user.id]);
    await audit(db, req.user, "payslip.view", `employee:${req.user.id}`);
    res.json(rows);
  });

  router.use((req, res, next) => (req.user.role === "payroll" ? next() : res.status(403).json({ error: "Not allowed" })));

  router.get("/employees/:id", async (req, res) => {
    const { rows } = await db.query("SELECT id, month, gross_cents, net_cents FROM payslips WHERE company_id = $1 AND employee_id = $2 ORDER BY month DESC LIMIT 60", [req.user.companyId, req.params.id]);
    await audit(db, req.user, "payslip.view", `employee:${req.params.id}`);
    res.json(rows);
  });

  router.get("/export", async (req, res) => {
    const { rows } = await db.query("SELECT employee_id, month, gross_cents, net_cents, bank_account FROM payslips WHERE month = $1 ORDER BY employee_id", [req.query.month]);
    res.type("text/csv").send(["employee,month,gross,net,account", ...rows.map((row) => Object.values(row).join(","))].join("\n"));
  });

  return router;
}
