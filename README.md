<p align="center"><img src="assets/mark.svg" width="82" alt=""></p>
<h1 align="center">The Skill Gap</h1>
<p align="center"><strong>Test the release. Test the instructions.</strong></p>

[S.UAT](skills/suat/README.md) · [Speedup](docs/speedup.md) · [Installation](docs/setup.md) · [Browse the guides](https://jedirhymetrix.github.io/the-skill-gap/) · [PresSense case study](docs/pressense.md)

## S.UAT · Synthetic user acceptance testing

Your team knows which button to press. A new user has only the guide.

**S.UAT** (pronounced “swat”) is the flagship skill in The Skill Gap. A fresh tester uses the packaged product with simulated services or devices. The original finder checks each fix on a separate copy. You get a record of what worked, what failed and where testing stopped.

**When it’s time to ship, call in the S.UAT team.**

**Install S.UAT from GitHub** · Requires Node.js, npx and a compatible agent.

```sh
npx skills add JediRhymeTrix/the-skill-gap --skill suat
```

**Try it locally now** · [Run the room picker](docs/demo.md) · [Read the PresSense case](docs/pressense.md) · [Set up your project](docs/setup.md)

> Use suat to plan a docs-only acceptance run for our next release. Describe what each tester receives, what must be simulated and when you would stop. Do not launch or delegate yet.

A useful response separates the two testers, asks for missing candidate evidence and reserves real actions for independent approval.

See [a broken guide and a broken Cancel action](docs/demo.md#see-two-seeded-mistakes) side by side. Run `python tools/lesson.py` to reproduce both results offline.

## Pick a skill

| Goal | Skill | Start with |
| --- | --- | --- |
| Find where a new user gets stuck | [S.UAT](skills/suat/README.md) | A frozen product and its public guide |
| Run independent work while a dependency settles | [Max mode](skills/max-mode/README.md) | A map of dependencies and a handoff check |
| Prepare a likely next step under an explicit assumption | [Ultra mode](skills/ultra-mode/README.md) | One isolated trial and a reason to stop |

[Speedup](docs/speedup.md) groups Max and Ultra. Both are opt-in. Choose one by its [skill ID](docs/setup.md#install-from-github). The [packaged checks](docs/workflow-evidence.md) show what was measured.

## When to use it

Use S.UAT for onboarding, setup changes, migrations and release candidates where the instructions are part of the product. For an internal refactor, start with developer tests.

## PresSense · 13 synthetic builds behind one prerelease

PresSense uses radar to put displays to sleep when someone steps away. While trying earlier builds, the owner couldn’t find the firmware recovery option. One preview had fallen behind the approved changes. A second build passed **9 native tests, 82 Rust tests and 35 offline checks** but still lacked the combined feature set. The team held it.

Before [alpha.13](https://github.com/JediRhymeTrix/PresSense/releases/tag/v0.2.0-alpha.13), one S.UAT campaign covered **13 distinct synthetic desktop builds and three guide-only revisions**. Here’s what the automated checks missed.

A tester followed the guide, collected **120 readings** and failed verification. The guide stopped at “Return.” The simulator needed one last “Sit.”

Repeating all four captures and getting a pass took another **10 minutes and 8 seconds**. With the revised build and guide, the same tester went from a fitted draft to a pass in **2 minutes and 32 seconds** on the first attempt.

![PresSense synthetic runs. Draft to pass took 13:16 before and 2:32 after. In another comparison schedule setup took 2:47 before and 0:11 after.](assets/impact.svg)

A second tester went from **53 logged actions to 4** to prepare the same nine-step schedule. The test itself still ran for about four minutes.

**21 review rounds · 42 distinct findings · 41 scoped closures.** Fresh testers found 23. Returning testers uncovered 15 more while checking fixes. A reader found four in the guides before the app even opened.

| What looked fine | What the tester saw | What happened after the fix |
| --- | --- | --- |
| Settings said the profile was saved | The picker failed twice. Neither display ran the saver. | Both virtual displays ran it and both returned to ready. |
| The dashboard said it was waiting | In three trials, the signal-loss warning appeared only after someone toggled diagnostics. | The warning appeared on its own with diagnostics open and closed. |
| Cancel was available during a retry | Cancel erased 30 accepted readings. | Both cancellation paths kept all 30. |

After the campaign, the owner reported working presence detection, tuning, camera, telemetry and input switching. That’s one person’s experience across five features. Independent live smoke covered a narrower set of actions.

[Read the PresSense story](docs/pressense.md) · [Check the timing records](docs/evidence/README.md)

Each timing pair follows one tester across two revisions during S.UAT. The clock includes retries and waits. The project did not measure total labor saved by adopting S.UAT.

## How it works

```mermaid
flowchart TD
  A[Freeze product, adapters and user guides] --> B[Fresh tester discovers the workflow]
  A --> C[Original finder retests prior issues]
  B --> D[Audit transcripts and evidence]
  C --> D
  D -->|Fix within review budget| A
  D -->|Unresolved or blocked| E[Record gaps and stop]
  D -->|Clear and separately approved| F[Independent production smoke]
```

Start with a substantive fresh run. On revisions, keep both paths unless the [minor wording exception](skills/suat/SKILL.md) applies. Each new finding stays with its finder. Keep prior answers out of the fresh session.

| S.UAT supplies | Your environment supplies |
| --- | --- |
| Acceptance procedure and [report templates](templates/run.md) | Isolated sessions, runnable package and user guides |
| Rules for fixture parity and evidence | Adapters with no path to live effects |
| [Runnable CLI example](docs/demo.md) and [CI handoff template](examples/github/README.md) | Approved UI controls, private evidence storage and reviewer |
| [Live smoke boundaries](skills/suat/references/live-smoke.md) | Production identity, separate permission and recovery path |

## Install from a checkout

To inspect all three folders, run `npx skills@1.12.2 add . --list` at the suite root. Inspect [S.UAT](skills/suat/SKILL.md). Copy the entire `skills/suat` directory into your agent’s project skill directory, keeping its references. For agents that support it, use `.agents/skills/suat/`. Avoid overwriting an existing skill. Refresh discovery and try the prompt above. See [setup and limitations](docs/setup.md).

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [Conduct](CODE_OF_CONDUCT.md) · [Release preparation](docs/launch.md) · [Build the local site](docs/pages.md)

[MIT License](LICENSE) · Copyright © 2026 JediRhymeTrix
