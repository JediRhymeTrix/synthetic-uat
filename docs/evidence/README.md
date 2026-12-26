# How we counted the PresSense runs

The [rounds](rounds.csv), [findings](issues.csv), [exceptions](coverage.csv) and [package inventories](packages.csv) identify the historical slice. [Timing observations](timing.csv) contain only event labels, record numbers within a run and relative times. Run `python tools/check.py` from the repository root to recalculate the comparisons.

## Compare the same visible states

| Rounds | Start | End | Elapsed | What changed |
| --- | --- | --- | ---: | --- |
| 09 | Frame 71, learned draft matches Sit | Frame 83, first recorded pass | 796 s | Frame 76 recorded failure at 188 s. The next 608 s included rebuilding the queue, four new captures and another verification. |
| 13 | Frame 37, learned draft matches Sit | Frame 48, first recorded pass | 152 s | The corrected schedule included a seated interval. The first recorded verification passed. |
| 16 | Record 71, focus the first duration | Record 123, queue the ninth row | 167.220 s | 53 consecutive action records, including nine additions. Excludes the earlier failed drag attempts. |
| 17 | Record 14, request example | Record 17, confirm replacement | 10.982 s | Four action records. The tester first kept a custom row, reopened the preset and approved replacement. |
| 16 | Record 124, Run | Record 148, Finish verification | 238.267 s | Manual schedule |
| 17 | Record 36, Run | Record 63, Finish verification | 239.148 s | Preset schedule |

The first pair uses local screenshot archive timestamps at two-second resolution. We checked the visible draft and verdict in the images. Both starts show a fitted model matching Sit, after the initial captures. Both ends show a passing independent recording. On the revised build the preceding image showed only the Fit button. We excluded it. File creation and capture can lag interaction. Treat the times as approximate.

The second pair uses timestamps on the tester's consecutive journey records. We counted both endpoints. A record can represent a key press, selection or another action. These counts are not physical clicks. The initial focus and preset request are different ways to begin entering the same schedule. The presets did not start running automatically. The later run included unrelated display and focus checks between setup and Run, so we time setup and execution separately.

The published schedules in rounds 16 and 17 matched in all nine rows. In order, they specified Sit 25 s, Lean 20 s, Away 20 s, Return 20 s, Sit 60 s, Lean 15 s, Away 68.5 s, Return 2 s and Sit 30 s. The tester could finish before the final interval expired.

## Interpret the differences

- Draft to pass took about **10:44 less**. Of the earlier interval, **10:08** elapsed after the visible failure. That recovery period is included in the original 13:16.
- Preparing the schedule took about **2:36 less**. Execution took **0.881 s longer** in the recorded comparison. Both journeys ended with a pass.
- Each comparison follows one returning tester across two revisions. The two pairs involve different testers. Familiarity, timing choices, interface changes and automation latency can all affect elapsed time. Never add the differences together, project them across users or treat them as developer labor saved.
- These runs all used S.UAT. The project has no matched time study of manual testing before adoption. The differences describe specific changes made during the process.

## Count failures without double-counting

A review round can reveal several issues and still complete. Of 42 selected findings, 23 originated in fresh UI journeys, 15 during original-finder regression and four in a blocked launch's guide review. Count each issue once at first observation. A returning tester can find a new problem while verifying an old one. Fourteen distinct rounds contributed findings. Neither that number nor the 16 package snapshots counts failed builds.

A rejected calibration can be the correct product behavior. An unavailable permission is a coverage limit. A failed user task, a blocked action, a new finding and a failed build are four different observations. The ledgers preserve those distinctions. We withheld raw transcripts and screenshots. The checks reproduce the published arithmetic, without independently authenticating private records.

## Which build was tested

The [package table](packages.csv) binds each round to a frozen inventory and desktop SHA-256. Across 16 synthetic inventories, 13 distinct desktop files appear. Full manifest comparison against the preceding snapshot found only Markdown changes in R3-docs (five files), R3-docs2 (two) and R5-closure2-docs (one). R5C2-native sits outside the synthetic count. These package names are local evidence labels. No claim is made that each was a public release, that any listing was deleted or that each required a separate failed build.

Two earlier developer checkpoints have separate recorded Windows desktop hashes. The recovery-only build beginning `b1d1da535917` passed 9 native, 82 Rust and 35 offline checks but lacked combined parity. The combined build beginning `6b360977991b` passed 11 native, 113 Rust and 35 offline checks after a compiler correction. Its source revision was recorded as the baseline in the first fixture manifest. Neither checkpoint adds a synthetic round. The earlier stopped launch concerns readiness to test and is separate from round 05.

The [public release history](https://github.com/JediRhymeTrix/PresSense/releases) also lists [alpha.12](https://github.com/JediRhymeTrix/PresSense/releases/tag/v0.2.0-alpha.12) and earlier versions. The [alpha.13 release metadata](https://api.github.com/repos/JediRhymeTrix/PresSense/releases/tags/v0.2.0-alpha.13) records publication on Dec 25, 2026 at 04:09:31 UTC. The earlier owner report was at approximately 22:50 UTC on Dec 23. The public Windows ZIP digest starts with `f8888b0a6c73`. The earlier native smoke ZIP digest starts with `c2194e58b301`. They are different archives. The smoke does not certify the published bytes.

The owner observations are paraphrases from private conversations. The engineering continuity observation comes from a separate hardware investigation. Neither is a synthetic test result. No personal identifiers, test transcripts or device records are needed to recount the published evidence.
