# Installing the AI Engineering plugin

This guide installs the `ai-engineering` plugin (the AECS skills and templates). The plugin is published as a Claude Code marketplace named `aecs`. The GitHub repository is `luxtelos/aecs` under the Lumos Telos organisation. The repository uses git's SHA-256 object format, so cloning or installing needs git 2.29 or newer (`git --version`).

## 1. Claude Code (marketplace install)

Two steps, inside Claude Code:

```
/plugin marketplace add luxtelos/aecs
/plugin install ai-engineering@aecs
```

One step:

```
/plugin install ai-engineering --marketplace luxtelos/aecs
```

The same from a normal shell:

```bash
claude plugin marketplace add luxtelos/aecs
claude plugin install ai-engineering@aecs
```

### Pin a version

Users stay on the version in `.claude-plugin/plugin.json` until it changes. To pin the marketplace to a release tag, add the tag after a `#`:

```
/plugin marketplace add luxtelos/aecs#v1.0.0
```

If your Claude Code version rejects the `#ref` suffix, add the marketplace from a local clone checked out at the tag (see section 2).

### Reload and list skills

After installing or editing a plugin, run:

```
/reload-plugins
```

Type `/ai-engineering:` and the skill names appear in the command menu. Run `/plugin` to see installed plugins and what each contains.

### Run the bootstrap

Start with the orchestrator skill from the root of the project you want to bootstrap:

```
/ai-engineering:aecs-bootstrap
```

An execution profile sets the scope and autonomy of a run. Paste the profile block you chose after the command, in the same message. The profiles and how to choose between them are in [the execution profiles](../spec/execution-profiles.md). Each skill can also be run alone, for example `/ai-engineering:project-discovery`.

## 2. Local development

Load the plugin straight from a clone without installing it:

```bash
git clone luxtelos/aecs aecs     # use the full clone URL of the repository
cd aecs
claude --plugin-dir .
```

Or add the clone as a local marketplace and install from it:

```
/plugin marketplace add ./path/to/aecs
/plugin install ai-engineering@aecs
```

After you edit a skill, run `/reload-plugins`. Before committing, run the checks in section 4.

## 3. Other AI clients

The `SKILL.md` format follows the portable Agent Skills format (agentskills.io), so the skill folders are not tied to Claude Code.

1. Copy the folders you want from `skills/<name>/` (the whole folder, including `references/`) into your client's skills directory.
2. Copy `templates/` next to them, or into the project, because skills refer to templates by path such as `templates/handover.md`.
3. Point the client at the project's `AGENTS.md`. Claude Code reads `AGENTS.md` itself when there is no `CLAUDE.md`; if you keep a `CLAUDE.md`, add the line `@AGENTS.md` to import it. Other clients have their own rules for picking it up.

Where each client looks for skills is not verified here and differs between clients. Check your client's documentation. The `SKILL.md` format is the portable part and can be copied into any agentskills.io-compatible skills folder.

## 4. Verify the install

From a clone of the repository:

```bash
claude plugin validate .            # add --strict in CI
python3 scripts/validate.py         # structure, frontmatter, links, secrets, templates
```

Inside Claude Code, `/plugin` should list `ai-engineering` as enabled, and typing `/ai-engineering:` should list its skills.

## 5. Uninstall

```
/plugin uninstall ai-engineering@aecs
/plugin marketplace remove aecs
```

or from a shell:

```bash
claude plugin uninstall ai-engineering
claude plugin marketplace remove aecs
```

Files the skills wrote into your projects (`AGENTS.md`, `docs/...`) are yours and are not removed.
