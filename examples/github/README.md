# Read-only handoff template

[suat.yml](suat.yml) is inactive here. After review, copy it to `.github/workflows/` in a sandbox containing the example and tools. Dispatch manually on trusted main only. No PR trigger, stored checkout credential, secret input, release or repository write. GitHub still supplies its standard job and artifact services. Use only non-sensitive sample data.

Freeze packages the CLI and guide once, records commit, artifact ID, archive digest and inventory hash, then uploads the three files. Two clean hosted runners download by ID and check every file against the freeze output. Neither checks out source. The example stages both lanes and reports **blocked**. Green workflow infrastructure proves staging only. The live job is deliberately unreachable.

## Connecting your own infrastructure

1. Before dispatch, maintain a private cycle ledger keyed by baseline and candidate. Require a new frozen revision after fixes. Allow at most three rounds, one per dispatch. The dropdown labels rounds, it cannot enforce a cross-run limit. Refuse duplicate or fourth requests in your coordinator. Stop and review unresolved findings. No automatic loops.
2. Replace each blocked result only with an authenticated independent runner result bound to this exact inventory and guide. Pass only the downloaded folder into an isolated session without repository access, token, summaries or prior memory. For regression, privately reconnect each original finder with their own repro. Missing finder or runner means blocked. Never run arbitrary tester text in a shell.
3. Distinguish failed infrastructure from observed product failure in the report. Failed checks stop progress, canceled or intentionally omitted jobs are skipped, unavailable permissions are blocked. A skipped fresh pass requires documented minor-closeout review. Require transcript audit even after both runners pass. The example cannot promote any of these results automatically.
4. For a real product, provision a protected environment with required independent reviewers and self-review disabled. Add a separate audited authorization step that validates the matching production hash and approved scope. Only that step may supply the live decision. Use a controlled production runner with no untrusted checkout. If the environment cannot enforce approval, keep live disabled. The demo has no production service.
