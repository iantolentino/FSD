import { createServer } from "node:http";
import { readFileSync } from "node:fs";

const lots = [
  { name: "Station", free: 42, total: 120 },
  { name: "Market", free: 7, total: 60 },
];

createServer((req, res) => {
  if (req.url === "/api/lots") {
    res.setHeader("content-type", "application/json");
    return res.end(JSON.stringify(lots));
  }
  res.setHeader("content-type", "text/html; charset=utf-8");
  res.end(readFileSync("page.html"));
}).listen(3000, "127.0.0.1");
