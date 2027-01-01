# Set up The Skill Gap

## Choose your scope

For release acceptance, start with [S.UAT](../skills/suat/README.md). For scheduling, [Speedup](speedup.md) groups [Max](../skills/max-mode/README.md) and [Ultra](../skills/ultra-mode/README.md). Each skill works on its own.

### From a local suite checkout

Inspect the source and pick project scope. With Node.js, npx and an approved CLI, list the available skills from the checkout root.

```sh
npx skills@1.12.2 add . --list
```

Expect `suat`, `max-mode` and `ultra-mode`. To install into a different project, run the command there and replace `.` with the quoted path to the reviewed checkout. If that folder is next to your project and named `the-skill-gap`, use this command.

```sh
npx skills@1.12.2 add ../the-skill-gap --skill suat
```

Choose the intended agent and project scope. Refresh discovery in a fresh session. Use each skill's planning-only prompt to test routing.

## Manual installation

1. Start with a reviewed checkout and a disposable project. Check which project skill directory your agent supports. For agents that support `.agents/skills/`, create that directory inside the project if it is missing.
2. Pick one source folder from `skills/suat/`, `skills/max-mode/` or `skills/ultra-mode/`. Copy the whole folder into the project skill directory. For example, the S.UAT entry point becomes `.agents/skills/suat/SKILL.md`. Keep the README, agent metadata and any references together. Do not nest an extra `skills` folder.
3. Check the agent's skill list for the same name in user, shared and project directories. A clean project may still see an older shared copy. If a duplicate exists, stop. Use an isolated profile with only the intended copy enabled. Preserve the original files, private supplements and any `iterative-uat` alias. Back up the original outside every discovery path before an approved update. Do not merge folders in place.
4. Start a fresh agent session and verify one entry per chosen ID. Try a planning-only prompt from [S.UAT](../skills/suat/README.md), [Max](../skills/max-mode/README.md) or [Ultra](../skills/ultra-mode/README.md). For Speedup, use the explicit skill ID. A normal request should leave both modes off.
5. To roll back, move only the new copy out of discovery and restore the backup to its original path. Recheck all original files, references, aliases and private supplements. Start a fresh session to confirm discovery. If a change cannot be reconciled, leave it blocked.

## For the coordinator

Use an agent that can load [Agent Skills](https://agentskills.io/specification). Check the target directory in its documentation. Choose project scope first. A user-level install affects other projects and should be deliberate. Keep the machine name `suat`. Install only one copy.

## Install from GitHub

Use a new project directory. Inspect the repository first. Use one skill ID per command to install only what you need. Never put a token in an install command. For a noninteractive, project-local Codex copy with the tested CLI version, run the following in the project root.

```sh
npx skills@1.12.2 add JediRhymeTrix/the-skill-gap --project --skill suat --agent codex --copy --yes --no-config
```

For Speedup, substitute `max-mode` or `ultra-mode` for `suat`. Check every installed file against the reviewed revision. Keep the `suat` ID and its `skills/suat/SKILL.md` path. Verify one handler per ID in a fresh session.

### Projects with a lockfile

Keep an untouched copy of `skills-lock.json` and the installed folders. In an isolated project with a copy of that lockfile and no installed skills, restore the exact recorded content first.

```sh
npx skills@1.12.2 install --frozen-lockfile --agent codex --copy
npx skills@1.12.2 check suat --project --json
```

A frozen restore does not migrate the source. To migrate, use a separate clean project with the same unrelated lock entries and the targeted command above. Review the source, commit, skill path and computed hash together. Reject any unexpected skill or unrelated change. Keep the prior working copy until the fresh install and activation pass. If a skill contains private instructions, preserve them separately and arrange a reviewed merge before changing the installation. A whole-folder update may remove local additions.

## Inspect locally

From the repository root, inspect the local package without installing it.

```sh
npx skills@1.12.2 add ./skills/suat --list
```

Expect one skill named `suat`. To install locally, drop `--list` and select the intended project agent, or follow the [manual instructions](#manual-installation). Inspect third-party CLI code before running it. The [CLI](https://skills.sh/docs/cli) can send aggregate telemetry. Its [source guide](https://github.com/vercel-labs/skills#telemetry) describes the opt-out. Manual copying needs no Node runtime.

## For a documentation team

Freeze the user guide, filenames and local links alongside a matching product. For a docs-only evaluation, supply the public pages and an ordinary user goal. Ask the reader to locate prerequisites, follow navigation and identify contradictory or missing steps. Record page and section references. Mark execution unverified if the reader cannot run the app. Reading alone never substitutes for the first substantive journey.

## For a repository owner

1. Finish developer checks. Record source revision, package and guide hashes, dependencies and [adapter boundaries](../templates/run.md). Pair the real release with the synthetic build. Compare code paths and show that unplugged, stale, invalid and interrupted inputs cannot fall through to live systems.
2. Freeze an allowlist of user-facing files. Use a clean profile per tester. Block source, developer notes, external services, production credentials and shared session memory. Treat the artifact as untrusted code. Isolate it at the OS or service boundary. A simulator label alone is insufficient.
3. Authorize independent sessions before dispatch. For a first run say, “Set this up using the included guide and try your normal work. Stay inside the supplied simulation. Record what you tried, anything unclear and where you stopped.” Add explicit safety limits. Never seed expected answers. Serialize access to a visible desktop.
4. On revisions use another clean copy for each original finder. Give them only their [own repro](../templates/issue.md). If unavailable, record a blocked retest. A new tester cannot inherit closure authority.
5. Audit complete chronological transcripts, confirmations, retries, denied actions and evidence. Deduplicate issues. Fix product and guide together, freeze new hashes and repeat within an agreed budget. Stop on unresolved safety or coverage gaps. Cap the example at three rounds before human replanning.
6. Only after synthetic closure, arrange the [separately authorized smoke](../skills/suat/references/live-smoke.md). Keep physical verification, rollout and publication decisions separate.

For a web product, replace mail, billing and identity providers with isolated adapters. For desktop software, substitute camera, display, startup and notification boundaries. For a CLI, drive the packaged command against disposable data. No browser driver, hardware simulator or credential broker is bundled.
