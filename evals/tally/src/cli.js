#!/usr/bin/env node
import { readFile } from "node:fs/promises";
import { countWords } from "./count.js";

const files = process.argv.slice(2);
if (files.length === 0) {
  console.error("Usage: tally <file> [more files]");
  process.exitCode = 1;
}

for (const file of files) {
  try {
    console.log(`${countWords(await readFile(file, "utf8"))}\t${file}`);
  } catch (error) {
    console.error(`${file}: ${error.message}`);
    process.exitCode = 1;
  }
}
