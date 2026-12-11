#!/usr/bin/env python3
"""Match a company's needs to the optional agents the owner can switch on (EN/PL). Advisory only.

    py -3 tools/team_fit.py "bakery with two shops, lots of Google reviews, hiring a barista"
    py -3 tools/team_fit.py --client <slug>            (reads the client's brief, about note and company brain)
    py -3 tools/team_fit.py --stdin --json

It scores every agent in packs/catalog.json by the needs it hears (keyword patterns in English and
Polish), names the matched words as the reason, suggests a whole pack when most of it fits, and
names the core agent who would lead the work (tools/team_route.py). It never creates a profile,
installs anything or contacts anyone: the owner says yes, then the pack guide is followed.
Standard library only; the text is treated as data.
"""
import argparse
import json
from pathlib import Path
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
MAX_TEXT = 60000
SHORT_TEXT = 1500  # longer texts (a whole company brain) need two matched needs per agent

TEXT = {
    "en": {
        "head": "Suggested optional agents",
        "none": "The core team covers this. No optional agent is needed right now.",
        "matched": "heard",
        "pack": "Pack {name}: {hit} of {total} agents fit{why} -> {guide}",
        "pack_why": " (the business type fits the whole pack)",
        "idea": "Idea (no ready card): {code} {name}: {does}; heard: {words}",
        "core": "Core lead for this work: {code} (tools/team_route.py)",
        "next": "Nothing was created. Ask the owner which ones to switch on, then follow the pack guide.",
    },
    "pl": {
        "head": "Proponowani agenci opcjonalni",
        "none": "Podstawowy zespół to obsłuży. Teraz nie trzeba żadnego agenta opcjonalnego.",
        "matched": "usłyszane",
        "pack": "Pakiet {name}: pasuje {hit} z {total} agentów{why} -> {guide}",
        "pack_why": " (rodzaj firmy pasuje do całego pakietu)",
        "idea": "Pomysł (bez gotowej karty): {code} {name}: {does}; usłyszane: {words}",
        "core": "Pracę poprowadzi z podstawowego zespołu: {code} (tools/team_route.py)",
        "next": "Niczego nie utworzono. Zapytaj właściciela, których włączyć, i postępuj według przewodnika pakietu.",
    },
}


def plain(text):
    text = (text or "").replace("ł", "l").replace("Ł", "L")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"\s+", " ", text.casefold())


class Plain(str):
    """plain(text) that remembers which original character each letter came from."""

    def __new__(cls, raw):
        out, origin = [], []
        for i, ch in enumerate(raw):
            for c in plain(ch):
                if c.isspace():
                    if out and out[-1] == " ":
                        continue
                    c = " "
                out.append(c)
                origin.append(i)
        obj = super().__new__(cls, "".join(out))
        obj.raw, obj.origin = raw, origin
        return obj

    def source(self, start, end):
        """The original words behind self[start:end], so a Polish reader sees 'marżę', not 'marze'."""
        return self.raw[self.origin[start]:self.origin[end - 1] + 1].casefold()


def language(root):
    try:
        lang = json.loads((root / "registry.json").read_text(encoding="utf-8-sig")).get("language")
    except (OSError, ValueError, AttributeError):
        lang = None
    return lang if lang in TEXT else "en"


def load_catalog(root):
    return json.loads((root / "packs" / "catalog.json").read_text(encoding="utf-8"))


def hits(patterns, text):
    found = []
    for pattern in patterns:
        # Every word of a phrase may carry its own trailing "*" (any ending).
        parts = []
        for word in plain(pattern).strip().split(" "):
            parts.append(re.escape(word[:-1]) + r"\w*" if word.endswith("*") else re.escape(word) + r"(?!\w)")
        rx = r"(?<!\w)" + r"\s+".join(parts)
        match = re.search(rx, text)
        if match:
            word = text.source(*match.span()) if isinstance(text, Plain) else match.group(0)
            if word not in found:
                found.append(word)
    return found


def client_text(root, slug):
    folder = root / "projects" / slug
    if not (folder / "client.json").is_file():
        raise ValueError(f"no client '{slug}': run tools/client.py add first")
    parts, info = [], {}
    try:
        info = json.loads((folder / "client.json").read_text(encoding="utf-8"))
        parts += [info.get("name") or "", info.get("about") or ""]
    except ValueError:
        pass
    brief = folder / "brief.md"
    if brief.is_file() and not brief.is_symlink():
        parts += owner_answers(brief.read_text(encoding="utf-8", errors="replace")[:20000])
    # The onboarding stub only repeats template words; read the brain once it has been built.
    if info.get("stage") in ("draft", "ready"):
        for rel in ("brain/output/AGENT_CONTEXT.md", "brain/output/COMPANY_BRAIN.md"):
            path = folder / rel
            if path.is_file() and not path.is_symlink():
                parts.append(path.read_text(encoding="utf-8", errors="replace")[:20000])
    return "\n".join(parts)


def owner_answers(text):
    """Keep what the owner wrote in brief.md, not the template's own labels and headings."""
    kept = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith(">") or line.startswith("<!--"):
            continue
        label, sep, answer = line.lstrip("-* ").partition(":")
        if line.startswith(("-", "*")) and sep:
            if answer.strip() and not answer.strip().startswith(("http", "-")):
                kept.append(answer.strip())
        elif not re.match(r"(written at onboarding|zapisany przy do)", plain(line)):
            kept.append(line)
    return kept


def recommend(text, root=ROOT, lang=None):
    """Return the agents, packs and ideas that fit the text, strongest first."""
    lang = lang or language(root)
    catalog = load_catalog(root)
    raw = (text or "")[:MAX_TEXT]
    norm = Plain(raw)
    need = 1 if len(norm) < SHORT_TEXT else 2
    agents, packs, ideas = [], [], []
    for pack in catalog.get("packs", []):
        pack_words = hits(pack.get("fits", []), norm)
        fitting = []
        for agent in pack["agents"]:
            words = hits(agent.get("fits", []), norm)
            if len(words) >= need:
                row = {"id": agent["id"], "code": agent["code"], "pack": pack["id"],
                       "name": agent["name"].get(lang, agent["name"]["en"]), "does": agent["does"].get(lang, agent["does"]["en"]),
                       "score": len(words) + (1 if pack_words else 0), "matched": words[:6], "card": agent.get("card")}
                agents.append(row)
                fitting.append(row["id"])
        total = len(pack["agents"])
        if pack_words or len(fitting) * 2 > total:
            packs.append({"id": pack["id"], "name": pack["name"].get(lang, pack["name"]["en"]), "guide": pack["guide"],
                          "fit": len(fitting), "of": total, "matched": pack_words[:4], "whole": bool(pack_words) or len(fitting) * 2 > total})
    for idea in catalog.get("ideas", []):
        words = hits(idea.get("fits", []), norm)
        if len(words) >= need:
            ideas.append({"id": idea["id"], "code": idea["code"], "name": idea["name"].get(lang, idea["name"]["en"]),
                          "does": idea["does"].get(lang, idea["does"]["en"]), "matched": words[:6]})
    agents.sort(key=lambda a: (-a["score"], a["id"]))
    packs.sort(key=lambda p: (-p["fit"], p["id"]))
    core = None
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import team_route  # noqa: E402  (same folder)
        routed = team_route.route(raw[:team_route.MAX_BRIEF])
        core = None if routed["needsReview"] else routed["primary"]
    except Exception:  # advisory extra; the fit itself never depends on it
        core = None
    return {"agents": agents, "packs": packs, "ideas": ideas, "core": core, "language": lang}


def render(result):
    t = TEXT[result["language"]]
    lines = []
    if result["agents"]:
        lines.append(t["head"] + ":")
        for i, a in enumerate(result["agents"], 1):
            lines.append(f"  {i}. {a['code']} · {a['name']} ({a['pack']}): {a['does']}; {t['matched']}: {', '.join(a['matched'])}")
    for p in result["packs"]:
        lines.append(t["pack"].format(name=p["name"], hit=p["fit"], total=p["of"],
                                      why=t["pack_why"] if p["matched"] else "", guide=p["guide"]))
    for idea in result["ideas"]:
        lines.append(t["idea"].format(code=idea["code"], name=idea["name"], does=idea["does"], words=", ".join(idea["matched"])))
    suggested = bool(result["agents"] or result["ideas"] or result["packs"])
    if not suggested:
        lines.append(t["none"])
    if result["core"]:
        lines.append(t["core"].format(code=result["core"].upper()))
    if suggested:
        lines.append(t["next"])
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("needs", nargs="?", help="what the company does and needs, in a few sentences")
    parser.add_argument("--stdin", action="store_true", help="read the text from UTF-8 standard input")
    parser.add_argument("--client", default="", help="use projects/<slug>/ (brief, about note, company brain)")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if sum(bool(x) for x in (args.needs, args.stdin, args.client)) != 1:
        parser.error("give exactly one of: a text, --stdin or --client <slug>")
    try:
        if args.client:
            text = client_text(root, args.client)
        elif args.stdin:
            text = sys.stdin.buffer.read(MAX_TEXT * 4).decode("utf-8-sig", errors="replace")
        else:
            text = args.needs
        result = recommend(text, root)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else render(result))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
