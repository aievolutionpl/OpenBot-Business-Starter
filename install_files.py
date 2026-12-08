"""Validate OpenBot Business Starter and install jarvis-workspace files idempotently."""
import argparse
import errno
import json
import os
import re
from pathlib import Path
from tempfile import NamedTemporaryFile

PACKAGE = Path(__file__).resolve().parent
ROLES = {
    "jarvis", "atlas", "nova", "pixel", "vega", "orion", "athena",
    "echo", "sentinel", "hermes", "motion", "pulse", "design-3d", "content-planner",
}
CHANNEL_ROLES = ROLES - {"design-3d", "content-planner"}
IMAGE_TOOLS = {"image-gemini": "antigravity", "image-gpt": "codex"}
QUALITY_SCANNERS = {"humanizer-pl", "design-anti-slop", "video-pro"}
REQUIRED_WORKSPACE_FILES = {
    ".gitignore", "AGENTS.md", "CLAUDE.md", "GEMINI.md", "ACTIVE_CONTEXT.md",
    "START_HERE.md", "TASKS.md", "TEAM.md", "TASK_PROTOCOL.md", "WORKFLOWS.md",
    "SECURITY.md", "INTEGRATIONS.md", "OPTIONAL_AGENT.md", "PROJECT_MEMORY.md",
    "ROUTER.md", "SKILL_MAP.md", "SKILL_CATALOG.md", "GUIDE.md", "BOOTSTRAP.md",
    "team.json", "registry.json",
    "memory/FACTS.md", "memory/DECISIONS.md", "memory/SOP.md", "memory/ACTIVITY.json",
    "projects/README.md", "output/README.md", "evidence/README.md",
    "approvals/README.md", "workflows/README.md", "reports/README.md", "learning/README.md",
    "3d/README.md",
    "tools/check.py", "tools/fact.py", "tools/index.py", "tools/publish_lock.py",
    "tools/receipt.py", "tools/review.py", "tools/route.py", "tools/task.py", "tools/team_route.py",
    "dashboard/package.json", "dashboard/server.mjs", "dashboard/lib/scanner.mjs",
}
SKIP_DIRS = {"__pycache__", ".git", ".pytest_cache", "node_modules", "local"}
SKIP_SUFFIXES = {".pyc", ".pyo"}
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)


def is_link_or_junction(path):
    """Return True if path is a symlink or Windows junction (Python 3.10+ compatible)."""
    if path.is_symlink():
        return True
    isj = getattr(os.path, "isjunction", None)
    return bool(isj and isj(path))


def checked_path(base, path):
    """Reject symlinks and Windows junctions along any segment of path."""
    if is_link_or_junction(base):
        raise ValueError(f"Dowiązanie: {base}")
    current = base
    for name in Path(path).parts:
        current = current / name
        if is_link_or_junction(current):
            raise ValueError(f"Dowiązanie: {current}")
    return current


def parse_frontmatter(text, expected_name):
    """Verify Agent Skills YAML frontmatter contains expected name and non-empty description."""
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError(f"Brak nagłówka YAML w skillu: {expected_name}")
    block = match.group(1)
    name_m = re.search(r"(?m)^name:\s*(.+?)\s*$", block)
    desc_m = re.search(r"(?m)^description:\s*(.+?)\s*$", block)
    if not name_m or not desc_m:
        raise ValueError(f"Brak pola name lub description w skillu: {expected_name}")
    actual_name = name_m.group(1).strip().strip("\"'")
    actual_desc = desc_m.group(1).strip().strip("\"'")
    if actual_name != expected_name or not actual_desc:
        raise ValueError(f"Niezgodna nazwa lub opis w skillu: {expected_name}")


def iter_tree_files(source_root):
    """Yield (relative_posix_path, absolute_path) skipping caches and links."""
    if not source_root.is_dir() or is_link_or_junction(source_root):
        raise ValueError(f"Brak wymaganego katalogu w pakiecie: {source_root}")
    for root, dirs, names in os.walk(source_root):
        root_path = Path(root)
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not is_link_or_junction(root_path / d))
        for name in sorted(names):
            file_path = root_path / name
            if file_path.suffix.lower() in SKIP_SUFFIXES:
                continue
            if is_link_or_junction(file_path):
                raise ValueError(f"Dowiązanie w pakiecie: {file_path}")
            yield file_path.relative_to(source_root).as_posix(), file_path


def validate(include_claude=False):
    manifest_path = checked_path(PACKAGE, "manifest.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if (manifest["schema"], manifest["package"], manifest["directory"]) != (
        2, "jarvis-workspace", "jarvis-workspace"
    ):
        raise ValueError("Niezgodny manifest")

    root_skill = checked_path(PACKAGE, "SKILL.md").read_text(encoding="utf-8")
    parse_frontmatter(root_skill, "openbot-business-starter")

    ws_skills_root = checked_path(PACKAGE, manifest["workspaceSkillsDir"])
    workspace_skill_names = sorted(
        p.name for p in ws_skills_root.iterdir()
        if p.is_dir() and not is_link_or_junction(p) and p.name not in SKIP_DIRS
    )
    if not QUALITY_SCANNERS.issubset(workspace_skill_names):
        raise ValueError("Brak wymaganych skanerów jakości w workspace-skills")
    if set(manifest["qualityScanners"]) != QUALITY_SCANNERS:
        raise ValueError("Niezgodna lista qualityScanners w manifeście")
    for ws_name in workspace_skill_names:
        skill_md = checked_path(ws_skills_root, f"{ws_name}/SKILL.md")
        if not skill_md.is_file():
            raise ValueError(f"Brak SKILL.md w {ws_name}")
        parse_frontmatter(skill_md.read_text(encoding="utf-8"), ws_name)

    roles = manifest["agents"]
    expected_ids = ROLES | IMAGE_TOOLS.keys()
    if len(roles) != len(expected_ids) or {role["id"] for role in roles} != expected_ids:
        raise ValueError("Niekompletny lub powielony skład zespołu")
    if len({role["name"] for role in roles}) != len(expected_ids) or manifest["lead"] != "jarvis":
        raise ValueError("Niejednoznaczne nazwy lub koordynator")
    members = manifest["channelMembers"]
    if len(members) != len(CHANNEL_ROLES) or set(members) != CHANNEL_ROLES:
        raise ValueError("Niezgodny skład kanału Sztab")

    images = set()
    file_map = {}
    for role in roles:
        skill = f"jarvis-{role['id']}"
        marker = f"[jarvis-workspace:{role['id']}]"
        if role["skill"] != skill or role["marker"] != marker:
            raise ValueError(f"Niezgodny identyfikator roli: {role['id']}")
        if bool(role.get("inChannel")) != (role["id"] in CHANNEL_ROLES):
            raise ValueError(f"Niezgodne pole inChannel: {role['id']}")
        if not role["description"].startswith(marker) or len(role["description"]) > 2000:
            raise ValueError(f"Niezgodny opis: {role['id']}")
        for rec in role.get("recommendedSkills", []):
            if rec not in workspace_skill_names:
                raise ValueError(f"Nieznany recommendedSkill '{rec}' w roli {role['id']}")
        skill_file = checked_path(PACKAGE, f"skills/{skill}/SKILL.md")
        parse_frontmatter(skill_file.read_text(encoding="utf-8"), skill)
        provider = IMAGE_TOOLS.get(role["id"])
        if role["kind"] != ("image-tool" if provider else "team") or role.get("providerHint") != provider:
            raise ValueError(f"Niezgodny rodzaj roli: {role['id']}")
        avatar_rel = f"assets/avatars/{role['id']}.png"
        if role["avatar"] != avatar_rel:
            raise ValueError(f"Niezgodna ścieżka awatara: {role['id']}")
        avatar_bytes = checked_path(PACKAGE, avatar_rel).read_bytes()
        if not avatar_bytes.startswith(b"\x89PNG\r\n\x1a\n") or len(avatar_bytes) > 512 * 1024 or avatar_bytes in images:
            raise ValueError(f"Awatar jest nieprawidłowy lub powtórzony: {role['id']}")
        images.add(avatar_bytes)
        file_map[f"avatars/{role['id']}.png"] = avatar_bytes

    backdrop = manifest["backdrop"]
    for key in ("video", "image", "guide"):
        b_path = checked_path(PACKAGE, backdrop[key])
        if not b_path.is_file():
            raise ValueError(f"Brak pliku tła: {backdrop[key]}")
        file_map[f"appearance/{b_path.name}"] = b_path.read_bytes()

    ws_root = checked_path(PACKAGE, "workspace")
    ws_files = dict(iter_tree_files(ws_root))
    missing_ws = REQUIRED_WORKSPACE_FILES - set(ws_files)
    if missing_ws:
        raise ValueError(f"Brak wymaganych plików workspace/: {sorted(missing_ws)}")
    for rel, src_path in ws_files.items():
        file_map[rel] = src_path.read_bytes()

    role_skills_root = checked_path(PACKAGE, manifest["roleSkillsDir"])
    for rel, src_path in iter_tree_files(role_skills_root):
        file_map[f"skills/{rel}"] = src_path.read_bytes()

    for rel, src_path in iter_tree_files(ws_skills_root):
        data = src_path.read_bytes()
        file_map[f".agents/skills/{rel}"] = data
        if include_claude:
            file_map[f".claude/skills/{rel}"] = data

    meta = {
        "roles": len(ROLES),
        "imageTools": len(IMAGE_TOOLS),
        "roleSkills": len(roles),
        "workspaceSkills": len(workspace_skill_names),
        "qualityScanners": len(QUALITY_SCANNERS),
        "avatars": len(images),
        "totalFiles": len(file_map),
    }
    return file_map, meta


def place_file(target, content):
    """Publish a complete file atomically without overwriting an existing file."""
    temporary = None
    try:
        with NamedTemporaryFile(dir=target.parent, delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(content)
        try:
            os.link(temporary, target)
            return True
        except FileExistsError:
            return False
        except OSError as exc:
            # Fallback for filesystems or restricted sandboxes where hard links are blocked.
            if (
                exc.errno not in (errno.EXDEV, errno.EPERM, errno.EACCES, errno.ENOTSUP, getattr(errno, "EOPNOTSUPP", -1))
                and getattr(exc, "winerror", None) not in (1, 5, 50)
            ):
                raise
            try:
                fd = os.open(str(target), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o666)
            except FileExistsError:
                return False
            with os.fdopen(fd, "wb") as stream:
                stream.write(content)
            return True
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def install(shared, files, apply):
    root = checked_path(shared, "jarvis-workspace")
    if root.resolve() == PACKAGE or PACKAGE in root.resolve().parents or root.resolve() in PACKAGE.parents:
        raise ValueError("Katalog instalacji pokrywa się z katalogiem pakietu")

    targets = {}
    for name in files:
        target = checked_path(root, name)
        parent = target.parent
        while parent != shared:
            if parent.exists() and not parent.is_dir():
                raise ValueError(f"Konflikt folderu: {parent}")
            if parent == parent.parent:
                break
            parent = parent.parent
        if target.exists() and not target.is_file():
            raise ValueError(f"Konflikt pliku: {target}")
        targets[name] = target

    results = {}
    counts = {"created": 0, "present": 0, "preserved": 0, "missing": 0}
    for name, target in targets.items():
        if not target.exists() and apply:
            target.parent.mkdir(exist_ok=True, parents=True)
            if place_file(target, files[name]):
                results[name] = "created"
                counts["created"] += 1
                continue
        if target.exists():
            checked_path(root, name)
            status = "present" if target.read_bytes() == files[name] else "preserved"
        else:
            status = "missing"
        results[name] = status
        counts[status] += 1
    return {"directory": str(root), "counts": counts, "files": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shared", type=Path, help="Istniejący katalog współdzielony OpenBot")
    parser.add_argument("--apply", action="store_true", help="Utwórz brakujące pliki")
    parser.add_argument("--claude", action="store_true", help="Skopiuj 39 skilli roboczych również do .claude/skills/")
    parser.add_argument("--summary-only", action="store_true", help="Nie wypisuj pełnej listy plików")
    args = parser.parse_args()
    if args.apply and args.shared is None:
        parser.error("--apply wymaga --shared")
    try:
        files, meta = validate(include_claude=args.claude)
        summary = {"package": "valid", **meta}
        if args.shared is not None:
            shared = Path(os.path.abspath(args.shared))
            if not shared.is_dir():
                raise ValueError(f"Brak istniejącego katalogu: {shared}")
            checked_path(Path(shared.anchor), shared.relative_to(shared.anchor))
            installed = install(shared, files, args.apply)
            if args.summary_only:
                installed = {k: v for k, v in installed.items() if k != "files"}
            summary.update(installed)
    except (KeyError, TypeError, ValueError, OSError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(summary, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
