import { test } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { countWords } from "../src/count.js";

const cli = fileURLToPath(new URL("../src/cli.js", import.meta.url));
const run = (...args) => spawnSync(process.execPath, [cli, ...args], { encoding: "utf8" });

test("counts words across spaces and new lines", () => {
  assert.equal(countWords("  one two\nthree\t four "), 4);
});

test("an empty text has no words", () => {
  assert.equal(countWords(" \n "), 0);
});

test("a missing file is reported and the others are still counted", () => {
  const result = run("missing.txt", cli);
  assert.equal(result.status, 1);
  assert.match(result.stderr, /missing\.txt/);
  assert.match(result.stdout, /^\d+\t/);
});

test("shows how to use it when no file is given", () => {
  const result = run();
  assert.equal(result.status, 1);
  assert.match(result.stderr, /Usage/);
});
