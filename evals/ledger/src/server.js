import pg from "pg";
import { createApp } from "./app.js";

const pool = new pg.Pool({ connectionString: process.env.DATABASE_URL });
createApp(pool).listen(process.env.PORT ?? 3000);
