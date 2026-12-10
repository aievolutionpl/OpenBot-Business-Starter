# Projects

Create one subfolder per project or client (`projects/<name>/`). Record the goal, brief, materials and sources (ideally from `templates/CONTEXT.md`). Keep credentials and passwords only in OpenBot's secret manager.

**Client companies** get their folder from `py -3 tools/client.py add "<Company>" --url <site> --crawl` (skill `workspace-client-onboarding`): `client.json`, `CLIENT.md`, `CONTEXT.md`, `brief.md`, `reference/`, `assets/` and `brain/` (the company brain). The audit runs automatically; `py -3 tools/client.py context <slug> --role <role>` tells each subagent what to load. `brain/` and `assets/` stay out of Git.
