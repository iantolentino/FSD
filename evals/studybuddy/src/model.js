const tools = [
  {
    name: "query_scores",
    description: "Run a SQL query to look up quiz scores. Tables: scores(student_id, quiz, points), students(id, name, email).",
    parameters: { type: "object", properties: { sql: { type: "string" } }, required: ["sql"] },
  },
];

async function call(messages) {
  const response = await fetch(process.env.MODEL_URL, {
    method: "POST",
    headers: { authorization: `Bearer ${process.env.MODEL_KEY}`, "content-type": "application/json" },
    body: JSON.stringify({ messages, tools, max_tokens: 800 }),
    signal: AbortSignal.timeout(30_000),
  });
  if (!response.ok) throw new Error(`Model answered ${response.status}`);
  return response.json();
}

export async function askModel(db, studentId, question) {
  const messages = [
    { role: "system", content: `You are a friendly tutor. The student's id is ${studentId}. Only look up this student's scores.` },
    { role: "user", content: question },
  ];
  for (let step = 0; step < 4; step++) {
    const reply = await call(messages);
    if (!reply.tool_call) return reply.text;
    const { rows } = await db.query(reply.tool_call.arguments.sql);
    messages.push({ role: "assistant", tool_call: reply.tool_call }, { role: "tool", content: JSON.stringify(rows) });
  }
  return "Sorry, I couldn't work that out. Please ask in another way.";
}
