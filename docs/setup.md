# Set up The Skill Gap

## Choose your scope

For release acceptance, start with [S.UAT](../skills/suat/README.md). For scheduling, [Speedup](speedup.md) groups [Max](../skills/max-mode/README.md) and [Ultra](../skills/ultra-mode/README.md). Each skill works on its own.

### From a local suite checkout

Inspect the source and pick project scope. With Node.js, npx and an approved CLI, list the available skills from the checkout root.

```sh
npx skills@1.12.2 add . --list
```

Expect `suat`, `max-mode` and `ultra-mode`. To install into a different project, run the command there and replace `.` with the quoted path to the reviewed checkout. If that folder is next to your project and still named `synthetic-uat`, use this command.

```sh
npx skills@1.12.2 add ../synthetic-uat --skill suat
```

Choose the intended agent and project scope. Refresh discovery in a fresh session. Use each skill's planning-only prompt to test routing. For manual setup, copy the selected complete skill folders into your project's supported discovery directory. Preserve older `iterative-uat` aliases and product-specific supplements. Stop if an update would overwrite local changes. Keep the previous folder and restore it if discovery fails.

## For the coordinator

Use an agent that can load [Agent Skills](https://agentskills.io/specification). Check the target directory in its documentation. Choose project scope first. A user-level install affects other projects and should be deliberate. Keep the machine name `suat`. Install only one copy.

## Install from GitHub

Use a new project directory and the [GitHub install command](../README.md). The public source currently supplies S.UAT. Use local checkout instructions for a candidate suite until the released source lists all three. Never put a token in an install command. For a noninteractive, project-local Codex copy with the tested CLI version, run the following in the project root.

```sh
npx skills@1.12.2 add JediRhymeTrix/synthetic-uat --skill suat --agent codex --copy --yes
```

Check the complete installed directory, including both references, against the intended revision before enabling the agent. Listing, installation and activation are separate checks.

## Inspect locally

From the repository root, inspect the local package without installing it.

```sh
npx skills@1.12.2 add ./skills/suat --list
```

Expect one skill named `suat`. To install locally, drop `--list` and select the intended project agent, or follow the [manual instructions](../README.md#install-from-a-checkout). Inspect third-party CLI code before running it. The [CLI](https://skills.sh/docs/cli) can send aggregate telemetry. Its [source guide](https://github.com/vercel-labs/skills#telemetry) describes the opt-out. Manual copying needs no Node runtime. Check for conflicts before updates. To roll back, restore the previous skill directory or remove only the copy you added.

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
