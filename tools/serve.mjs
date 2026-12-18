#!/usr/bin/env node
// serve.mjs — preferred local static server for the Manual Studio (Windows-first).
// Node >= 14, zero dependencies, loopback-only, path-traversal protected.
//   node tools/serve.mjs [--port 8077] [--root /path/to/repo]
import http from "node:http";
import { promises as fs } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const args = process.argv.slice(2);
function arg(name, fallback) {
  const i = args.indexOf(name);
  return i >= 0 && i + 1 < args.length ? args[i + 1] : fallback;
}
const here = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(arg("--root", path.resolve(here, "..")));
const PORT = parseInt(arg("--port", "8077"), 10);

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".gif": "image/gif",
  ".ico": "image/x-icon",
  ".woff": "font/woff",
  ".woff2": "font/woff2",
  ".ttf": "font/ttf",
  ".otf": "font/otf",
  ".pdf": "application/pdf",
  ".wasm": "application/wasm",
  ".yaml": "text/yaml; charset=utf-8",
  ".md": "text/markdown; charset=utf-8",
};

function safePath(urlPath) {
  // decode + normalize; reject traversal outside the repository root
  let p;
  try {
    p = decodeURIComponent(urlPath.split("?")[0]);
  } catch {
    return null;
  }
  if (p.includes("\0")) return null;
  const full = path.resolve(ROOT, "." + path.posix.normalize("/" + p));
  if (full !== ROOT && !full.startsWith(ROOT + path.sep)) return null;
  // never serve dotfiles (.git*, .env*, .gitignore...) - keep local data private
  if (path.basename(full).startsWith(".")) return null;
  return full;
}

const server = http.createServer(async (req, res) => {
  let file = safePath(req.url || "/");
  if (!file) {
    res.writeHead(403, { "Content-Type": "text/plain; charset=utf-8" });
    return res.end("403 Forbidden");
  }
  let stat = await fs.stat(file).catch(() => null);
  if (stat && stat.isDirectory()) {
    file = path.join(file, "index.html");
    stat = await fs.stat(file).catch(() => null);
  }
  if (!stat || !stat.isFile()) {
    res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
    return res.end("404 Not Found");
  }
  const ext = path.extname(file).toLowerCase();
  res.writeHead(200, {
    "Content-Type": MIME[ext] || "application/octet-stream",
    "Content-Length": stat.size,
    "Cache-Control": "no-cache",
  });
  const stream = (await import("node:fs")).createReadStream(file);
  stream.on("error", () => res.destroy());
  stream.pipe(res);
});

server.on("error", (err) => {
  if (err.code === "EADDRINUSE") {
    console.error(`ERROR: port ${PORT} is already in use. Try: --port 8078`);
  } else {
    console.error(`Server error: ${err.message}`);
  }
  process.exit(1);
});

server.listen(PORT, "127.0.0.1", () => {
  console.log(`persian-graphic-designer local server`);
  console.log(`  root:   ${ROOT}`);
  console.log(`  studio: http://127.0.0.1:${PORT}/manual-studio/`);
  console.log(`  loopback-only — offline, non-AI, no telemetry. Ctrl+C to stop.`);
});

process.on("SIGINT", () => {
  server.close(() => process.exit(0));
  setTimeout(() => process.exit(0), 500);
});
