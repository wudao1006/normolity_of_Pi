#!/usr/bin/env node
// Inventory of scale-dependent arguments. This is not a Lean proof checker.
const { createHash } = require("node:crypto");
const { execFileSync } = require("node:child_process");
const fs = require("node:fs");
const path = require("node:path");

const commit = "d8a83e95f2784780115951f4e26343f0de305676";
const root = "lean/OAI/NumberTheory/Transcendence";
const cache = path.join(__dirname, "..", ".tools", "CurvePeriods", commit);
const modules = /^(Bridge|Core|Descent|Loop|Seed|Swap)\/[A-Za-z0-9]+\.lean$/;
const marker = /\bfast\b|Sublight|LightMask|little_light|light_little|filter_upwards|eventually_|Tendsto|∀ᶠ/;

function api(route, raw = false) {
  const accept = raw ? "application/vnd.github.raw+json" : "application/vnd.github+json";
  return execFileSync("gh", ["api", "--cache", "24h", "-H", `Accept: ${accept}`,
    `repos/openai/math/${route}`], { timeout: 60000, maxBuffer: 4 << 20 });
}

function blobId(contents) {
  return createHash("sha1").update(`blob ${contents.length}\0`).update(contents).digest("hex");
}

function source(entry) {
  const file = path.join(cache, entry.path);
  if (fs.existsSync(file)) {
    const local = fs.readFileSync(file);
    if (blobId(local) !== entry.sha) throw new Error(`Unexpected local contents: ${file}`);
    return local.toString("utf8");
  }
  // Reuse a cached GitHub response only when it matches the pinned tree.
  const route = `contents/${root}/CurvePeriods/${entry.path}`;
  let bytes = api(route, true);
  if (blobId(bytes) !== entry.sha) bytes = api(`${route}?ref=${commit}`, true);
  if (blobId(bytes) !== entry.sha) throw new Error(`Git blob mismatch: ${entry.path}`);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, bytes, { flag: "wx" });
  return bytes.toString("utf8");
}

function main() {
  const parent = JSON.parse(api(`contents/${root}?ref=${commit}`));
  const directory = parent.find(entry => entry.name === "CurvePeriods" && entry.type === "dir");
  if (!directory) throw new Error("CurvePeriods directory not found");
  const tree = JSON.parse(api(`git/trees/${directory.sha}?recursive=1`));
  if (tree.truncated || tree.sha !== directory.sha) throw new Error("Incomplete tree");
  const entries = tree.tree.filter(entry => entry.type === "blob" && modules.test(entry.path));
  if (entries.length !== 52) throw new Error(`Unexpected file count: ${entries.length}`);
  let marked = 0;
  for (const entry of entries) {
    const lines = source(entry).split("\n");
    const hits = [];
    lines.forEach((line, i) => {
      if (marker.test(line)) hits.push(i + 1);
    });
    if (hits.length) {
      marked++;
      console.log(`${entry.path}: ${hits.join(",")}`);
    }
  }
  console.log(`Verified ${entries.length} blobs in ${directory.sha}; ${marked} files match.`);
}

main();
