# Projects

Create one subfolder per project or client (`projects/<name>/`). Record the goal, brief, materials and sources (ideally from `templates/CONTEXT.md`). Keep credentials and passwords only in OpenBot's secret manager.

**Client companies** start with `py -3 tools/client.py add "<Company>" --url <site>` from `workspace-client-onboarding`. It writes `client.json`, `CLIENT.md`, `CONTEXT.md`, `brief.md`, `reference/`, `assets/` and `brain/` locally. Ask for explicit approval before fetching the website. `py -3 tools/client.py context <slug> --role <role> --json` gives each role the audit ID, files and warnings. Keep `brain/` and `assets/` out of Git.
