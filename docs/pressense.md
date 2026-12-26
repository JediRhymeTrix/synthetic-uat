# PresSense · When Cancel erased a finished capture

PresSense uses radar to control desktop displays. Its developer described repeatedly trying incomplete builds and babysitting setup. S.UAT turned that work into two distinct questions. Could a newcomer get a desk working with the shipped guides? Could the person who found each problem prove it was fixed?

A tester opened a virtual workstation with controls for the room, USB bridge, radar, displays and operating system. They completed a seated capture, started a retry and changed their mind. Cancel left **0 of 30** readings. The same finder tried again on the next candidate during both the countdown and active capture. Each cancellation preserved **30 of 30**. These were visible counts from two cancellations. No sample contents were exported for comparison.

![Two panels compare the original loss of 30 readings with two successful cancellations on the revision](../assets/retry.svg)

## What the reports support

| Evidence | Observation | Limit |
| --- | --- | --- |
| 01–04 | The first returning tester classified seven prior findings. Five passed, Pause versus Stop was partial and signal loss still resembled startup. A subsequent three-check closure covered signal recovery, port ownership wording and the quickstart effect label. | That last check was new. The two denominators differ. |
| 03 → 08 | Choosing the second display replaced the first and the group picker failed. The revised picker opened a group. Both virtual screens showed the saver running and both returned to ready. “Leave now” no longer competed with a seated instruction. | The picker observation is specific to the simulator. No panel movement was measured. |
| 05–07 | Launch approval was denied. The reader still identified four guide issues. Two closed at the first revision, including 27 local links checked across 13 guides. Two wording issues passed the next read-only check. | No application ran in these three rounds. |
| 09, 13–15 | The learned example needed a final seated interval after return. A failed threshold draft correctly kept Apply locked. Four targeted closure checks passed, including verification at a changed sensitivity. The discard warning still wrapped. It was later visible in full at 1062×791 and 569×791. | The adjusted draft says nothing about default accuracy. Camera testing, simulated firmware writing and learned saving were blocked in 09. |
| 16–18 | A nine-step schedule made a dual-display virtual holdout easier to reproduce. A route check accepted matching evidence and refused missing confirmation. | The reviewer did not apply the model. |
| 19–21 | A new tester found that background cards implied lost ownership. The fix and the distinction between elapsed and scored Away time passed. A final guide-only change clarified uninterrupted capture and cue names. | The last check compared docs with earlier UI evidence. |
| 22 | On the matching historical native Windows alpha.13 package, a real S3 bridge provided fresh radar engineering data. Both displays were detected. Monitoring started, paused and resumed. Scratch preferences survived restart. All 9,825 original profile files matched the pre-run hashes. | The historical build blocked raw input 0x0F0F. No input switch, physical display effect, camera, tray, global shortcut or firmware write was exercised. Diagnostics freshness and setup status wording remained observations. |

The owner separately reported success trying presence, tuning, camera, telemetry and switching. This was **one unscored anecdote** spanning five areas. It supplies neither a success denominator nor independent confirmation of the blocked steps.

## Counting and provenance

The evidence slice includes 18 synthetic run reports, three additional documentation dispositions in the original testers’ transcripts and one native report. The [round ledger](evidence/rounds.csv) uses one row per finder, frozen revision and purpose. Resumptions, approval retries, screenshots and duplicate journey logs do not add rounds. Rows group by workstream and revision rather than exact wall-clock order. The historical slice contains **21 synthetic rounds** on 16 package snapshots. Five fresh UI journeys and twelve returning UI checks ran. Three reviews were docs-only and one launch was blocked. One additional live smoke sits outside that total.

The [finding ledger](evidence/issues.csv) codes 42 selected, independently identifiable user-facing observations from the historical reports and tester conclusions. Count one ID per distinct symptom and recovery criterion. Repeated mentions stay on that ID. A partial fix stays open until the original finder observes the scoped outcome. We separated the missing multi-select from the broken virtual picker because each has a different check. Assign a primary surface, not a speculative root cause. The ledger contains 28 app, 11 guide and 3 fixture findings. It records 41 scoped closures and leaves the exact save-notice case unverified. These are editorial groupings, not the total number of bugs in PresSense. Unresolved coverage, incidental feedback and native smoke observations are separate. Do not convert this selection into a fix rate.

[Coverage exceptions](evidence/coverage.csv) record important limits separately. [Package commitments](evidence/packages.csv) come from local comparison of every file with each historical builder manifest. The inventory digest hashes compact UTF-8 JSON of sorted relative paths with forward slashes mapped to lowercase SHA-256 values. Each synthetic package had 41 files. Native had 47. Identifiers are local to this table. Private transcripts, packages, logs, paths and screenshots are withheld. Run `python tools/check.py` to reproduce the public counts and ownership checks. Public readers cannot independently replay the private history from hashes.

The [PresSense validation guide](https://github.com/JediRhymeTrix/PresSense/blob/main/docs/validation.md) explains policy checks with virtual time. The historical results above come from the redacted records, not that guide.

## Hardware reliability lift remains unmeasured

Predefine the same task, device state, deadline, failure criteria and success observation for each flow. Pair baseline and candidate on the same hardware, firmware, power policy, topology and conditions. Alternate order, reset between attempts and record operator learning, sensor position, lighting, connection loss, temperature and OS interference. Observe the physical outcome independently of UI status. Report attempted, eligible, blocked, skipped and missing observations separately by flow. Preserve failures and describe exclusions before comparing.

Report successes / eligible attempts for each version, paired discordant outcomes and uncertainty. Percentage-point change is 100 × (candidate rate − baseline rate). Relative improvement is 100 × (candidate rate − baseline rate) / baseline rate only for a nonzero baseline. If either denominator is missing, publish neither delta. No matched baseline exists in this record.
