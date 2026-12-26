<p align="center"><img src="assets/mark.svg" width="82" alt=""></p>
<h1 align="center">S.UAT</h1>
<p align="center"><strong>Test the release. Test the instructions.</strong><br>Synthetic UAT · pronounced “swat”</p>

Your team knows which button to press. A new user has only the guide.

**S.UAT** is an agent skill for release acceptance. A fresh tester uses the packaged product with simulated services or devices. The original finder checks each fix on a separate copy. You get a record of what worked, what failed and where testing stopped.

**Install from GitHub** · Private access required until public launch · Requires Node.js, npx and a compatible agent.

```sh
npx skills add JediRhymeTrix/synthetic-uat --skill suat
```

**Try it locally now** · [Run the room picker](docs/demo.md) · [Read the PresSense case](docs/pressense.md) · [Set up your project](docs/setup.md)

> Use suat to plan a docs-only acceptance run for our next release. Describe what each tester receives, what must be simulated and when you would stop. Do not launch or delegate yet.

A useful response separates the two testers, asks for missing candidate evidence and reserves real actions for independent approval.

See [a broken guide and a broken Cancel action](docs/demo.md#see-two-seeded-mistakes) side by side. Run `python tools/lesson.py` to reproduce both results offline.

## When to use it

Use S.UAT for onboarding, setup changes, migrations and release candidates where the instructions are part of the product. For an internal refactor, start with developer tests.

In [PresSense](docs/pressense.md), a user finished a seated radar capture, retried and canceled. Every reading disappeared. The finder returned on a revised build and canceled twice, at different stages.

![A historical illustration shows 30 readings lost on the first attempt and 30 retained on each retest](assets/retry.svg)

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

Inspect [the skill](skills/suat/SKILL.md). Copy the entire `skills/suat` directory into your agent’s project skill directory, keeping its references. For agents that support it, use `.agents/skills/suat/`. Avoid overwriting an existing skill. Refresh discovery and try the prompt above. See [setup and limitations](docs/setup.md).

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [Conduct](CODE_OF_CONDUCT.md) · [Release preparation](docs/launch.md)

[MIT License](LICENSE) · Copyright © 2026 JediRhymeTrix
