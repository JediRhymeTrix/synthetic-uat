# S.UAT

A release can pass CI and still leave a new user stuck. Give a fresh tester the packaged product and the public guide. Bring back the person who found each issue to check the fix on a separate copy.

## Install

From the suite checkout, inspect the skill with `npx skills@1.12.2 add ./skills/suat --list`. For a manual install, copy this complete folder to an unused `.agents/skills/suat/` in a project whose agent supports that layout. Keep both references. Refresh discovery and confirm one `suat` entry. Back up any prior copy before updating.

## Try a plan

> Use suat to plan acceptance for a packaged room picker. What should each tester receive, and what would block testing? Plan only. Do not delegate or launch anything.

Look for a fixed package and guide, independent testers, isolated adapters, a stopping rule and a separate decision about real-world testing. Skip this workflow for internal changes that have no user-visible effect.

## Run a round

1. Match each promised feature to an observable result in the exact package. Freeze the guide, dependencies, fixtures and both builds.
2. Give the new tester a neutral goal. Only the original finder gets their own reproduction steps, on a different clean copy.
3. Audit actions and results. Fix product and docs together. Repeat within the agreed limit and record any remaining gaps.
4. After synthetic closure, obtain separate authorization for independent native smoke. Record physical observations separately.

See [the coordinator playbook](SKILL.md), [evidence rules](references/evidence.md) and [live boundaries](references/live-smoke.md). Keep these materials away from a blind tester. A skill does not supply a sandbox, an independent reviewer or permission to deploy.
