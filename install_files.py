"""Validate OpenBot Business Starter and install jarvis-workspace files idempotently.

English is the base language. `--lang pl` overlays the Polish files from locales/pl/.
"""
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
    "3d/README.md", "packs/catalog.json",
    "tools/check.py", "tools/client.py", "tools/fact.py", "tools/index.py", "tools/publish_lock.py",
    "tools/receipt.py", "tools/review.py", "tools/route.py", "tools/task.py", "tools/team_fit.py",
    "tools/team_route.py", "dashboard/package.json", "dashboard/server.mjs", "dashboard/lib/scanner.mjs",
}
SKIP_DIRS = {"__pycache__", ".git", ".pytest_cache", "node_modules", "local"}
SKIP_SUFFIXES = {".pyc", ".pyo"}
LANGUAGES = ("en", "pl")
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
        raise ValueError(f"Link or junction not allowed: {base}")
    current = base
    for name in Path(path).parts:
        current = current / name
        if is_link_or_junction(current):
            raise ValueError(f"Link or junction not allowed: {current}")
    return current


def parse_frontmatter(text, expected_name):
    """Verify Agent Skills YAML frontmatter contains expected name and non-empty description."""
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError(f"Missing YAML frontmatter in skill: {expected_name}")
    block = match.group(1)
    name_m = re.search(r"(?m)^name:\s*(.+?)\s*$", block)
    desc_m = re.search(r"(?m)^description:\s*(.+?)\s*$", block)
    if not name_m or not desc_m:
        raise ValueError(f"Missing name or description in skill: {expected_name}")
    actual_name = name_m.group(1).strip().strip("\"'")
    actual_desc = desc_m.group(1).strip().strip("\"'")
    if actual_name != expected_name or not actual_desc:
        raise ValueError(f"Name or description mismatch in skill: {expected_name}")


def iter_tree_files(source_root):
    """Yield (relative_posix_path, absolute_path) skipping caches and links."""
    if not source_root.is_dir() or is_link_or_junction(source_root):
        raise ValueError(f"Required package folder missing: {source_root}")
    for root, dirs, names in os.walk(source_root):
        root_path = Path(root)
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not is_link_or_junction(root_path / d))
        for name in sorted(names):
            file_path = root_path / name
            if file_path.suffix.lower() in SKIP_SUFFIXES:
                continue
            if is_link_or_junction(file_path):
                raise ValueError(f"Link or junction inside the package: {file_path}")
            yield file_path.relative_to(source_root).as_posix(), file_path


def validate(include_claude=False, lang="en"):
    if lang not in LANGUAGES:
        raise ValueError(f"Unsupported language: {lang} (use one of {', '.join(LANGUAGES)})")
    manifest_path = checked_path(PACKAGE, "manifest.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if (manifest["schema"], manifest["package"], manifest["directory"]) != (
        2, "jarvis-workspace", "jarvis-workspace"
    ):
        raise ValueError("Manifest mismatch")

    root_skill = checked_path(PACKAGE, "SKILL.md").read_text(encoding="utf-8")
    parse_frontmatter(root_skill, "openbot-business-starter")

    ws_skills_root = checked_path(PACKAGE, manifest["workspaceSkillsDir"])
    workspace_skill_names = sorted(
        p.name for p in ws_skills_root.iterdir()
        if p.is_dir() and not is_link_or_junction(p) and p.name not in SKIP_DIRS
    )
    if not QUALITY_SCANNERS.issubset(workspace_skill_names):
        raise ValueError("Required quality scanners missing from workspace-skills")
    if set(manifest["qualityScanners"]) != QUALITY_SCANNERS:
        raise ValueError("qualityScanners list in the manifest does not match")
    for ws_name in workspace_skill_names:
        skill_md = checked_path(ws_skills_root, f"{ws_name}/SKILL.md")
        if not skill_md.is_file():
            raise ValueError(f"SKILL.md missing in {ws_name}")
        parse_frontmatter(skill_md.read_text(encoding="utf-8"), ws_name)

    roles = manifest["agents"]
    expected_ids = ROLES | IMAGE_TOOLS.keys()
    if len(roles) != len(expected_ids) or {role["id"] for role in roles} != expected_ids:
        raise ValueError("Team roster incomplete or duplicated")
    if len({role["name"] for role in roles}) != len(expected_ids) or manifest["lead"] != "jarvis":
        raise ValueError("Ambiguous agent names or lead")
    members = manifest["channelMembers"]
    if len(members) != len(CHANNEL_ROLES) or set(members) != CHANNEL_ROLES:
        raise ValueError("Team channel members do not match")

    images = set()
    file_map = {}
    pack_roles = []
    for pack in manifest.get("optionalPacks", []):
        if not pack.get("id") or not pack.get("agents") or not checked_path(PACKAGE, f"workspace/{pack['guide']}").is_file():
            raise ValueError(f"Optional pack incomplete: {pack.get('id')}")
        for role in pack["agents"]:
            if role.get("inChannel") or role["kind"] != "team":
                raise ValueError(f"Optional agent must stay outside the channel: {role['id']}")
            if not checked_path(PACKAGE, f"workspace/{role['card']}").is_file():
                raise ValueError(f"Optional agent card missing: {role['id']}")
            pack_roles.append(role)
    catalog = json.loads(checked_path(PACKAGE, "workspace/packs/catalog.json").read_text(encoding="utf-8"))
    listed = {pack["id"]: [a["id"] for a in pack.get("agents", [])] for pack in catalog.get("packs", [])}
    shipped = {pack["id"]: [a["id"] for a in pack["agents"]] for pack in manifest.get("optionalPacks", [])}
    if listed != shipped or not all(a.get("fits") for pack in catalog["packs"] for a in pack["agents"]):
        raise ValueError("workspace/packs/catalog.json does not match optionalPacks in the manifest")
    all_ids = [role["id"] for role in roles + pack_roles]
    if len(set(all_ids)) != len(all_ids):
        raise ValueError("Optional agent id collides with another agent")
    for role in roles + pack_roles:
        optional = role in pack_roles
        skill = f"jarvis-{role['id']}"
        marker = f"[jarvis-workspace:{role['id']}]"
        if role["skill"] != skill or role["marker"] != marker:
            raise ValueError(f"Role identifier mismatch: {role['id']}")
        if not optional and bool(role.get("inChannel")) != (role["id"] in CHANNEL_ROLES):
            raise ValueError(f"inChannel field mismatch: {role['id']}")
        if not role["description"].startswith(marker) or len(role["description"]) > 2000:
            raise ValueError(f"Description mismatch: {role['id']}")
        for code in LANGUAGES[1:]:
            local = role.get("i18n", {}).get(code, {})
            if not all(local.get(k) for k in ("name", "title", "description")):
                raise ValueError(f"Missing {code} translation for agent: {role['id']}")
            if not local["description"].startswith(marker) or len(local["description"]) > 2000:
                raise ValueError(f"{code} description mismatch: {role['id']}")
        for rec in role.get("recommendedSkills", []):
            if rec not in workspace_skill_names:
                raise ValueError(f"Unknown recommendedSkill '{rec}' in role {role['id']}")
        skill_file = checked_path(PACKAGE, f"skills/{skill}/SKILL.md")
        parse_frontmatter(skill_file.read_text(encoding="utf-8"), skill)
        provider = IMAGE_TOOLS.get(role["id"])
        if role["kind"] != ("image-tool" if provider else "team") or role.get("providerHint") != provider:
            raise ValueError(f"Role kind mismatch: {role['id']}")
        avatar_rel = f"assets/avatars/{role['id']}.png"
        if role["avatar"] != avatar_rel:
            raise ValueError(f"Avatar path mismatch: {role['id']}")
        avatar_bytes = checked_path(PACKAGE, avatar_rel).read_bytes()
        if not avatar_bytes.startswith(b"\x89PNG\r\n\x1a\n") or len(avatar_bytes) > 512 * 1024 or avatar_bytes in images:
            raise ValueError(f"Avatar invalid, too large or duplicated: {role['id']}")
        images.add(avatar_bytes)
        file_map[f"avatars/{role['id']}.png"] = avatar_bytes

    backdrop = manifest["backdrop"]
    for key in ("html", "video", "image", "guide"):
        b_path = checked_path(PACKAGE, backdrop[key])
        if not b_path.is_file():
            raise ValueError(f"Backdrop file missing: {backdrop[key]}")
        file_map[f"appearance/{b_path.name}"] = b_path.read_bytes()

    ws_root = checked_path(PACKAGE, "workspace")
    ws_files = dict(iter_tree_files(ws_root))
    missing_ws = REQUIRED_WORKSPACE_FILES - set(ws_files)
    if missing_ws:
        raise ValueError(f"Required workspace/ files missing: {sorted(missing_ws)}")
    for rel, src_path in ws_files.items():
        file_map[rel] = src_path.read_bytes()

    role_skills_root = checked_path(PACKAGE, manifest["roleSkillsDir"])
    role_files = dict(iter_tree_files(role_skills_root))
    for rel, src_path in role_files.items():
        file_map[f"skills/{rel}"] = src_path.read_bytes()

    ws_skill_files = dict(iter_tree_files(ws_skills_root))
    ws_skill_data = {rel: src_path.read_bytes() for rel, src_path in ws_skill_files.items()}

    # Language overlays: every translated file must replace an existing English file.
    overlays = {}
    for code in LANGUAGES[1:]:
        locale_root = checked_path(PACKAGE, f"{manifest.get('localesDir', 'locales')}/{code}")
        pairs = {
            "workspace": ("", ws_files),
            "skills": ("skills/", role_files),
            "workspace-skills": (None, ws_skill_files),
        }
        count = 0
        for folder, (prefix, base) in pairs.items():
            folder_root = locale_root / folder
            if folder == "workspace-skills" and not folder_root.exists():
                continue
            for rel, src_path in iter_tree_files(checked_path(locale_root, folder)):
                if rel not in base:
                    raise ValueError(f"{code} overlay file has no English original: {folder}/{rel}")
                count += 1
                if code == lang:
                    if prefix is None:
                        ws_skill_data[rel] = src_path.read_bytes()
                    else:
                        file_map[prefix + rel] = src_path.read_bytes()
        overlays[code] = count

    for rel, data in ws_skill_data.items():
        file_map[f".agents/skills/{rel}"] = data
        if include_claude:
            file_map[f".claude/skills/{rel}"] = data

    meta = {
        "language": lang,
        "translatedFiles": overlays.get(lang, 0),
        "roles": len(ROLES),
        "imageTools": len(IMAGE_TOOLS),
        "roleSkills": len(roles),
        "optionalAgents": len(pack_roles),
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
        raise ValueError("Install folder overlaps the package folder")

    targets = {}
    for name in files:
        target = checked_path(root, name)
        parent = target.parent
        while parent != shared:
            if parent.exists() and not parent.is_dir():
                raise ValueError(f"Folder conflict: {parent}")
            if parent == parent.parent:
                break
            parent = parent.parent
        if target.exists() and not target.is_file():
            raise ValueError(f"File conflict: {target}")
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
    parser.add_argument("--shared", type=Path, help="Existing OpenBot shared folder")
    parser.add_argument("--apply", action="store_true", help="Create missing files")
    parser.add_argument("--claude", action="store_true", help="Also copy the workspace skills to .claude/skills/")
    parser.add_argument("--summary-only", action="store_true", help="Do not print the full file list")
    parser.add_argument("--lang", choices=LANGUAGES, default="en", help="Workspace language (default: en)")
    args = parser.parse_args()
    if args.apply and args.shared is None:
        parser.error("--apply requires --shared")
    try:
        files, meta = validate(include_claude=args.claude, lang=args.lang)
        summary = {"package": "valid", **meta}
        if args.shared is not None:
            shared = Path(os.path.abspath(args.shared))
            if not shared.is_dir():
                raise ValueError(f"Folder does not exist: {shared}")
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
