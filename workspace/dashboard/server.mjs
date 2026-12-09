import http from 'node:http';
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { scanWorkspace } from './lib/scanner.mjs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const PUBLIC_DIR = path.join(__dirname, 'public');

function parseArgs(argv) {
  const opts = {
    port: Number(process.env.PORT) || 4173,
    host: process.env.HOST || '127.0.0.1',
    companyDir: process.env.COMPANY_DIR || path.resolve(__dirname, '..'),
    // Extra Host header values to accept, e.g. "studio.lan:4173" behind a reverse proxy.
    allowedHosts: (process.env.DASHBOARD_ALLOWED_HOSTS || '')
      .split(',').map((h) => h.trim().toLowerCase()).filter(Boolean)
  };
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === '--port' && argv[i + 1]) {
      opts.port = Number(argv[++i]) || opts.port;
    } else if (argv[i] === '--host' && argv[i + 1]) {
      opts.host = argv[++i];
    } else if (argv[i] === '--company' && argv[i + 1]) {
      opts.companyDir = path.resolve(argv[++i]);
    }
  }
  return opts;
}

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.avif': 'image/avif',
  '.gif': 'image/gif',
  '.md': 'text/plain; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.srt': 'text/plain; charset=utf-8'
};

const ALLOWED_ARTIFACT_PREFIXES = ['output/', 'evidence/', 'projects/', 'agents/'];
const ALLOWED_ARTIFACT_FILES = new Set(['TEAM.md', 'TASKS.md', 'WORKFLOWS.md', 'ACTIVE_CONTEXT.md']);
const IMAGE_EXTS = new Set(['.png', '.jpg', '.jpeg', '.webp', '.avif', '.gif', '.svg']);
const TEXT_EXTS = new Set(['.md', '.txt', '.json', '.srt', '.html', '.css', '.js', '.py', '.csv']);

// Raw files are shown inside the dashboard origin, so they never get to run scripts.
const RAW_CSP = "default-src 'none'; style-src 'unsafe-inline'; img-src data: 'self'; sandbox";

function isInsideDir(targetPath, baseDir) {
  const rel = path.relative(baseDir, targetPath);
  return Boolean(rel) && !rel.startsWith('..') && !path.isAbsolute(rel);
}

// Follow symlinks and junctions before the containment check, so a link
// inside output/ cannot expose files from elsewhere on the disk.
async function realInside(targetPath, baseDir) {
  try {
    const [realTarget, realBase] = await Promise.all([fs.realpath(targetPath), fs.realpath(baseDir)]);
    return isInsideDir(realTarget, realBase) ? realTarget : null;
  } catch (err) {
    if (err && err.code === 'ENOENT') return undefined;
    throw err;
  }
}

// Block DNS rebinding: a local dashboard only answers to local host names.
const LOCAL_HOSTS = new Set(['localhost', '127.0.0.1', '[::1]', '::1']);
function hostAllowed(req, bindHost) {
  const header = String(req.headers.host || '').toLowerCase();
  const name = header.startsWith('[') ? header.slice(0, header.indexOf(']') + 1) : header.split(':')[0];
  if (LOCAL_HOSTS.has(name)) return true;
  const bind = String(bindHost || '').toLowerCase();
  return Boolean(bind) && !['0.0.0.0', '::'].includes(bind) && name === bind;
}

function sendJson(res, status, data) {
  const body = JSON.stringify(data);
  res.writeHead(status, {
    'Content-Type': 'application/json; charset=utf-8',
    'Cache-Control': 'no-store',
    'X-Content-Type-Options': 'nosniff'
  });
  res.end(body);
}

function sendError(res, status, message) {
  sendJson(res, status, { error: message });
}

async function sendFile(res, filePath, extraHeaders = {}) {
  try {
    const data = await fs.readFile(filePath);
    const ext = path.extname(filePath).toLowerCase();
    res.writeHead(200, {
      'Content-Type': MIME_TYPES[ext] || 'application/octet-stream',
      'X-Content-Type-Options': 'nosniff',
      ...extraHeaders
    });
    res.end(data);
  } catch (err) {
    if (err && err.code === 'ENOENT') {
      sendError(res, 404, 'File not found.');
    } else {
      sendError(res, 500, 'Could not read the file.');
    }
  }
}

export function createServer({ companyDir, host, allowedHosts = [] }) {
  const resolvedCompanyDir = path.resolve(companyDir);
  const avatarsDir = path.join(resolvedCompanyDir, 'avatars');

  return http.createServer(async (req, res) => {
    try {
      const url = new URL(req.url || '/', 'http://127.0.0.1');
      const pathname = url.pathname;

      if (!hostAllowed(req, host) && !allowedHosts.includes(String(req.headers.host || '').toLowerCase())) {
        return sendError(res, 421, 'Unknown host. Open the dashboard via localhost or 127.0.0.1.');
      }

      if (req.method !== 'GET' && req.method !== 'HEAD') {
        return sendError(res, 405, 'Only read requests are allowed.');
      }

      // API: full workspace data (fresh scan from disk)
      if (pathname === '/api/workspace') {
        const data = await scanWorkspace(resolvedCompanyDir);
        return sendJson(res, 200, data);
      }

      // API: agent portraits (only from avatars/ and avatars/thumbs/)
      if (pathname.startsWith('/api/avatar/')) {
        const sub = decodeURIComponent(pathname.slice('/api/avatar/'.length));
        const normalized = sub.replace(/\\/g, '/').replace(/^\/+/, '');
        const target = path.resolve(avatarsDir, normalized);
        if (!isInsideDir(target, avatarsDir)) {
          return sendError(res, 403, 'Portrait path not allowed.');
        }
        const ext = path.extname(target).toLowerCase();
        if (!IMAGE_EXTS.has(ext)) {
          return sendError(res, 400, 'Unsupported image format.');
        }
        const realAvatar = await realInside(target, avatarsDir);
        if (realAvatar === undefined) return sendError(res, 404, 'File not found.');
        if (!realAvatar) return sendError(res, 403, 'Portrait path not allowed.');
        return await sendFile(res, realAvatar, {
          'Cache-Control': 'public, max-age=300',
          'Content-Security-Policy': RAW_CSP
        });
      }

      // API: safe preview of a result file
      if (pathname === '/api/artifact') {
        const relRaw = url.searchParams.get('path') || '';
        const rel = relRaw.replace(/\\/g, '/').replace(/^\/+/, '');
        const allowed =
          ALLOWED_ARTIFACT_FILES.has(rel) ||
          ALLOWED_ARTIFACT_PREFIXES.some((prefix) => rel.startsWith(prefix));
        if (!allowed) {
          return sendError(res, 403, 'Access is limited to result files and team docs.');
        }
        const target = path.resolve(resolvedCompanyDir, rel);
        if (!isInsideDir(target, resolvedCompanyDir)) {
          return sendError(res, 403, 'Invalid file path.');
        }
        const realTarget = await realInside(target, resolvedCompanyDir);
        if (realTarget === undefined) {
          return sendError(res, 404, 'Result file not found.');
        }
        if (!realTarget) {
          return sendError(res, 403, 'Links that point outside the workspace are not shown.');
        }
        const st = await fs.stat(realTarget);
        if (!st.isFile()) {
          return sendError(res, 400, 'The path is not a file.');
        }

        const ext = path.extname(target).toLowerCase();
        const rawMode = url.searchParams.get('raw') === '1';

        if (rawMode) {
          return await sendFile(res, realTarget, {
            'Cache-Control': 'no-store',
            'Content-Security-Policy': RAW_CSP
          });
        }

        if (IMAGE_EXTS.has(ext)) {
          return sendJson(res, 200, {
            kind: 'image',
            name: path.basename(target),
            relPath: rel,
            size: st.size,
            updatedAt: st.mtime.toISOString(),
            rawUrl: `/api/artifact?path=${encodeURIComponent(rel)}&raw=1`
          });
        }

        if (ext === '.html') {
          return sendJson(res, 200, {
            kind: 'html',
            name: path.basename(target),
            relPath: rel,
            size: st.size,
            updatedAt: st.mtime.toISOString(),
            rawUrl: `/api/artifact?path=${encodeURIComponent(rel)}&raw=1`
          });
        }

        if (TEXT_EXTS.has(ext)) {
          const MAX_BYTES = 120 * 1024;
          const buf = await fs.readFile(realTarget);
          const truncated = buf.byteLength > MAX_BYTES;
          const content = buf.subarray(0, MAX_BYTES).toString('utf8');
          return sendJson(res, 200, {
            kind: ext === '.md' ? 'markdown' : 'text',
            name: path.basename(target),
            relPath: rel,
            size: st.size,
            updatedAt: st.mtime.toISOString(),
            truncated,
            content
          });
        }

        return sendJson(res, 200, {
          kind: 'binary',
          name: path.basename(target),
          relPath: rel,
          size: st.size,
          updatedAt: st.mtime.toISOString(),
          rawUrl: `/api/artifact?path=${encodeURIComponent(rel)}&raw=1`
        });
      }

      // Static interface files
      const staticRel = pathname === '/' ? 'index.html' : pathname.replace(/^\/+/, '');
      const staticTarget = path.resolve(PUBLIC_DIR, staticRel);
      if (!isInsideDir(staticTarget, PUBLIC_DIR)) {
        return sendError(res, 403, 'Access denied.');
      }
      return await sendFile(res, staticTarget, { 'Cache-Control': 'no-cache' });
    } catch (err) {
      console.error('[dashboard] Request error:', err);
      return sendError(res, 500, 'Server error.');
    }
  });
}

if (process.argv[1] && path.resolve(process.argv[1]) === __filename) {
  const opts = parseArgs(process.argv);
  const server = createServer(opts);
  server.listen(opts.port, opts.host, () => {
    console.log(`Team dashboard running: http://${opts.host}:${opts.port}`);
    console.log(`Data source: ${opts.companyDir}`);
  });
}
