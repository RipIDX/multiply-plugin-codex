# Mega Pack Studio · English

[Русский](ru.md) · [Español](es.md) · [简体中文](zh-CN.md)

## Install and try it

Run these commands in a Codex CLI environment, then start a new session.

```sh
codex plugin marketplace add RipIDX/multiply-plugin-codex
codex plugin add mega-pack-studio@mega-pack
codex plugin list
```

On a phone, ask Codex in your project chat to run the commands for you. This requires file and terminal access and affects that environment's Codex profile. Try “Build a landing page for a Blender course.” The page calls for web design. Ask for a new model on the page and the model should be created first.

## Add your own plugins

Say “Use my installed csv-export plugin to export tables to CSV. Skip reading and analysis.” For a new plugin, attach a ZIP and ask “Add and install this plugin for table exports.” A folder or ZIP must contain a single plugin with `.codex-plugin/plugin.json`. Inspect the source, commands, hooks and connections before installing trusted packages.

To try the sample manually, run these commands from the cloned repository root with Python 3.9+.

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py add examples/csv-export --when "Export a table as CSV" --exclude "Read CSV"
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py install csv-export
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py list
```

Use a ZIP path in place of the sample folder if needed. The `add` command stages the files and saves the rule. The `install` command installs into your Codex profile. Start a new session. For an existing plugin, skip both commands and use `link`. Run it again to replace the rule.

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py link csv-export --when "Export CSV" --exclude "Analysis only"
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py unlink csv-export
```

The last command removes only the routing rule. Independently installed plugins can still be selected by Codex. Rules apply in the current project. Keep `.mega-pack/` in place and ignore it in Git when working elsewhere. Without file access, rules last only for the conversation. If a plugin is missing, verify `codex plugin list`, your current directory and service access.

## Compatibility check

Ask “Check plugin and skill compatibility” or attach a plugin ZIP. Run the command below from the repository root. Without a path it checks the host and plugins staged in .mega-pack/plugins. Supply a plugin folder, ZIP or SKILL.md to check a candidate. Errors block import and installation. Review warnings separately. The check does not run plugin code or test service access.

```sh
python3 plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py check
```
