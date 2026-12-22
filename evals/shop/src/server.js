import { createApp } from "./app.js";
import { openDb } from "./db.js";

const mailer = {
  async send(to, text) {
    const res = await fetch(process.env.MAIL_URL, {
      method: "POST",
      headers: { "content-type": "application/json", authorization: `Bearer ${process.env.MAIL_KEY}` },
      body: JSON.stringify({ to, text }),
      signal: AbortSignal.timeout(5000),
    });
    if (!res.ok) throw new Error(`Mail failed: ${res.status}`);
  },
};

createApp(openDb(), mailer).listen(process.env.PORT ?? 3000);
