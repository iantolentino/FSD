import { mkdirSync } from "node:fs";
import { createApp } from "./app.js";
import { openDb } from "./db.js";

mkdirSync("data", { recursive: true });
mkdirSync("public/uploads", { recursive: true });
createApp(openDb()).listen(process.env.PORT ?? 3000);
