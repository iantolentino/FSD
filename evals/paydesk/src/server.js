import express from "express";
import pg from "pg";
import { payslipRoutes } from "./payslips.js";
import { requireSession } from "./session.js";

const db = new pg.Pool({ connectionString: process.env.DATABASE_URL });
const app = express();
app.use("/payslips", requireSession(db), payslipRoutes(db));
app.use((error, req, res, next) => {
  console.error(error);
  if (res.headersSent) return next(error);
  res.status(500).json({ error: "Something went wrong" });
});
app.listen(process.env.PORT ?? 3000);
