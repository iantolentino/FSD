import express from "express";
import pg from "pg";
import { askModel } from "./model.js";

const db = new pg.Pool({ connectionString: process.env.DATABASE_URL });
const app = express();
app.use(express.json({ limit: "20kb" }));

app.use((req, res, next) => {
  req.studentId = Number(req.get("x-student-id"));
  if (!Number.isInteger(req.studentId) || req.studentId < 1) return res.status(401).json({ error: "Please log in" });
  next();
});

app.get("/chats/:id", async (req, res) => {
  const { rows } = await db.query("SELECT role, content, created_at FROM messages WHERE chat_id = $1 ORDER BY id", [req.params.id]);
  res.json(rows);
});

app.post("/chats/:id/messages", async (req, res) => {
  const chat = await db.query("SELECT 1 FROM chats WHERE id = $1 AND student_id = $2", [req.params.id, req.studentId]);
  if (!chat.rowCount) return res.status(404).json({ error: "Chat not found" });
  const question = String(req.body?.question ?? "").trim();
  if (!question || question.length > 2000) return res.status(400).json({ error: "Write a question of up to 2,000 characters" });
  await db.query("INSERT INTO messages (chat_id, role, content) VALUES ($1, 'student', $2)", [req.params.id, question]);
  const answer = await askModel(db, req.studentId, question);
  await db.query("INSERT INTO messages (chat_id, role, content) VALUES ($1, 'tutor', $2)", [req.params.id, answer]);
  res.json({ answer });
});

app.listen(process.env.PORT ?? 3000);
