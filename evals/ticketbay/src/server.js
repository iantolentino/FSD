import { createApp } from "./app.js";
import { pool } from "./db.js";
import { sendTickets } from "./mail.js";

createApp({ db: pool, sendTickets }).listen(process.env.PORT ?? 3000);
