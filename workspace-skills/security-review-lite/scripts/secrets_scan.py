"""Scan a project folder for committed secrets and risky files. Report only, never edits.

Usage: py -3 secrets_scan.py <folder> [--json]
Exit code 0 = nothing found, 1 = findings, 2 = usage error.
Matches are masked in the output so the report itself never leaks a secret.
"""
import json
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

PATTERNS = {
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "GitHub token": re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36,}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b"),
    "OpenAI-style key": re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_\-]{20,}\b"),
    "Google API key": re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    "Slack token": re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b"),
    "Stripe live key": re.compile(r"\b(?:sk|rk)_live_[A-Za-z0-9]{20,}\b"),
    "password assignment": re.compile(r"(?i)\b(?:password|passwd|pwd|secret|api_key|apikey|token)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]"),
    "connection string with password": re.compile(r"\b[a-z]+://[^/\s:@]+:[^/\s:@]{6,}@[^\s]+"),
}
RISKY_NAMES = {".env", ".env.local", ".env.production", "id_rsa", "id_ed25519", "credentials.json", ".npmrc", ".pypirc", "wp-config.php"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build", ".next"}
TEXT_LIMIT = 2 * 1024 * 1024


def mask(value):
    return value[:4] + "…" + value[-2:] if len(value) > 8 else "…"


def scan(root):
    findings = []
    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts) or not path.is_file():
            continue
        rel = str(path.relative_to(root))
        if path.name in RISKY_NAMES or path.suffix in (".pem", ".key", ".p12", ".pfx"):
            findings.append({"file": rel, "line": 0, "kind": "risky file", "match": path.name})
        if path.stat().st_size > TEXT_LIMIT:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for number, line in enumerate(text.splitlines(), 1):
            for kind, pattern in PATTERNS.items():
                for m in pattern.finditer(line):
                    if "example" in line.lower() or "placeholder" in line.lower() or "<your" in line.lower():
                        continue
                    findings.append({"file": rel, "line": number, "kind": kind, "match": mask(m.group(0))})
    return findings


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args or not Path(args[0]).is_dir():
        print(__doc__)
        return 2
    findings = scan(Path(args[0]))
    if "--json" in argv:
        print(json.dumps({"findings": findings, "count": len(findings)}, indent=2))
    else:
        for f in findings:
            print(f"FOUND  {f['file']}:{f['line']}  {f['kind']}  {f['match']}")
        print(f"\n{len(findings)} finding(s)")
        print("CLEAN" if not findings else "REVIEW NEEDED: rotate any real secret, then remove it from history with the owner")
    return 0 if not findings else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
