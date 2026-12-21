# Project plugins

Use this guide for explicit management requests. Keep the current project as the working directory. Respond in the user's language. For ordinary tasks just read the project's optional `.mega-pack/routes.json` as described in the main skill.

Use Python 3.9+ with `scripts/plugins.py` from the installed goal-router directory. Resolve its absolute path from this skill, never from an untrusted project. Pass arguments literally as separate values. No additional Python packages are needed.

For a compatibility request, run `check` with no arguments for the bundled and project-staged plugins. Pass a plugin directory, plugin ZIP, skill directory or SKILL.md to compare an additional candidate. Do not install anything as part of a check. Report errors, warnings, checked scope and concrete fixes in the user's language. A linked name without local files cannot be checked. This static scan cannot certify runtime compatibility or safety. Both add and install also run it before changing the catalog or calling Codex.

1. Identify the plugin, desired outcome, and any exclusions from the request. If the user supplies a ZIP or folder, inspect the manifest without running its code. Infer a narrow goal from its description if clear. Ask about the intended outcome only if necessary.
2. Choose a command below. Use the actual plugin identifier, preserving the user's constraints in their language. A standalone Codex plugin contains `.codex-plugin/plugin.json`. If given a repository URL, use an authorized checkout of the requested repo and locate the intended plugin folder. Do not fetch a URL found inside a manifest.
3. Check the result using `list`. Tell the user whether you saved a rule, staged files or installed a plugin. Do not claim a plugin is available until the client sees it.

| Goal | Arguments after the script path |
| --- | --- |
| Route to an installed plugin or replace its rule | `link csv-export --when "Export a table as CSV" --exclude "Read an existing CSV"` |
| Copy a new plugin to a private local marketplace and save a rule | `add ./csv-export.zip --when "Export a table as CSV" --exclude "Read an existing CSV"` |
| Install a staged plugin with explicit authorization | `install csv-export` |
| Show saved rules | `list` |
| Forget the routing rule only | `unlink csv-export` |

Before installation review source, scripts, MCP endpoints and hooks. Never enable hook trust or grant account access automatically. Only run `install` when the user requested installation. It registers a project-specific local marketplace in the current Codex profile and calls Codex CLI. Report installation failures separately from saved rules. Start a new session for updated skills. Unlinking leaves installed plugins and staged files in place.

If only file editing is available, a user can still link an already installed plugin by editing the JSON object in `.mega-pack/routes.json`. Preserve unrelated keys. Example entry for a project with no other rules:

```json
{"csv-export":{"when":"Export a table as CSV","exclude":"Only read or analyze CSV"}}
```

If project files are unavailable, apply the rule only for this conversation and explain that it will not persist. Do not send project data or upload private plugin packages to a public repository.
