# Max mode

The build is running. Check the public guide and prepare test fixtures while it finishes. Wait for the verified package before testing the installer.

## Install

From the suite checkout, inspect with `npx skills@1.12.2 add ./skills/max-mode --list`. To install manually, copy this complete folder to an unused `.agents/skills/max-mode/` in a compatible project. Refresh discovery and verify one `max-mode` entry. No other skill is required. Earlier versions of Max also answer explicit Ultra requests. Keep one copy of Max.

## Try a plan

> $max-mode Plan a release with one build, a docs check and a packaged smoke test. Show dependencies and the first handoff. Plan only.

Expect independent work to start together. Package tests wait for a verified artifact. Nothing starts an external job or changes settings.

Explicit invocation is required. If only Max is installed, try `$max-mode Use legacy Ultra for this task. Plan one reversible preparation step while a format is undecided. Plan only.` If the dedicated Ultra skill is installed, use `$ultra-mode` alone instead. Say “Stop Speedup” to opt out.

## When to skip it

A single short edit with no independent work is usually faster to finish directly. The mode ends with the task or at your request. Read [the complete rules](SKILL.md) before activation.
