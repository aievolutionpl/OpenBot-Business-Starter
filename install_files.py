"""Validate the starter and copy its workspace files without overwriting edits."""
import argparse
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
FILES = {
    "START_HERE.md", "TASKS.md", "projects/README.md",
    "output/README.md", "evidence/README.md",
}


def checked_path(base, path):
    """Reject links and Windows junctions in an existing path."""
    if base.is_symlink() or os.path.isjunction(base):
        raise ValueError(f"Dowiązanie: {base}")
    current = base
    for name in Path(path).parts:
        current = current / name
        if current.is_symlink() or os.path.isjunction(current):
            raise ValueError(f"Dowiązanie: {current}")
    return current


def validate():
    manifest_path = checked_path(PACKAGE, "manifest.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if (manifest["schema"], manifest["package"], manifest["directory"]) != (
        1, "jarvis-workspace", "jarvis-workspace"
    ):
        raise ValueError("Niezgodny manifest")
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
    for role in roles:
        skill = f"jarvis-{role['id']}"
        marker = f"[jarvis-workspace:{role['id']}]"
        if role["skill"] != skill or role["marker"] != marker:
            raise ValueError(f"Niezgodny identyfikator roli: {role['id']}")
        if not role["description"].startswith(marker) or len(role["description"]) > 2000:
            raise ValueError(f"Niezgodny opis: {role['id']}")
        skill_file = checked_path(PACKAGE, f"skills/{skill}/SKILL.md")
        content = skill_file.read_text(encoding="utf-8")
        if not re.match(rf"---\nname: {skill}\ndescription: .+\n---\n", content):
            raise ValueError(f"Niezgodny plik skilla: {skill}")
        provider = IMAGE_TOOLS.get(role["id"])
        if role["kind"] != ("image-tool" if provider else "team") or role.get("providerHint") != provider:
            raise ValueError(f"Niezgodny rodzaj roli: {role['id']}")
        avatar_name = f"assets/avatars/{role['id']}.png"
        if role["avatar"] != avatar_name:
            raise ValueError(f"Niezgodna ścieżka awatara: {role['id']}")
        avatar = checked_path(PACKAGE, avatar_name).read_bytes()
        if not avatar.startswith(b"\x89PNG\r\n\x1a\n") or len(avatar) > 512 * 1024 or avatar in images:
            raise ValueError(f"Awatar jest nieprawidłowy lub powtórzony: {role['id']}")
        images.add(avatar)
    if set(manifest["workspace"]) != FILES or len(manifest["workspace"]) != len(FILES):
        raise ValueError("Niezgodna lista plików workspace")
    return {name: checked_path(PACKAGE, f"workspace/{name}").read_bytes() for name in sorted(FILES)}


def place_file(target, content):
    # Publish a complete file atomically and preserve any conflicting file.
    temporary = None
    try:
        with NamedTemporaryFile(dir=target.parent, delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(content)
        try:
            os.link(temporary, target)
        except FileExistsError:
            return False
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
        if any(p.exists() and not p.is_dir() for p in (target.parent, root)):
            raise ValueError(f"Konflikt folderu: {target}")
        if target.exists() and not target.is_file():
            raise ValueError(f"Konflikt pliku: {target}")
        targets[name] = target

    results = {}
    for name, target in targets.items():
        if not target.exists() and apply:
            target.parent.mkdir(exist_ok=True, parents=True)
            if place_file(target, files[name]):
                results[name] = "created"
                continue
        if target.exists():
            checked_path(root, name)
            results[name] = "present" if target.read_bytes() == files[name] else "preserved"
        else:
            results[name] = "missing"
    return {"directory": str(root), "files": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shared", type=Path, help="Istniejący katalog współdzielony OpenBot")
    parser.add_argument("--apply", action="store_true", help="Utwórz brakujące pliki")
    args = parser.parse_args()
    if args.apply and args.shared is None:
        parser.error("--apply wymaga --shared")
    try:
        files = validate()
        count = len(ROLES) + len(IMAGE_TOOLS)
        summary = {"package": "valid", "roles": len(ROLES), "imageTools": len(IMAGE_TOOLS),
                   "skills": count, "avatars": count}
        if args.shared is not None:
            shared = Path(os.path.abspath(args.shared))
            if not shared.is_dir():
                raise ValueError(f"Brak istniejącego katalogu: {shared}")
            checked_path(Path(shared.anchor), shared.relative_to(shared.anchor))
            summary.update(install(shared, files, args.apply))
    except (KeyError, TypeError, ValueError, OSError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(summary, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
