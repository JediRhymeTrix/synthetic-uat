# PresSense · The missing instruction that cost a second run

The tester had done everything the guide asked. They sat down, leaned back, stepped away and returned. PresSense had collected **four sets of 30 readings**. It even recognized the return.

Then the screen said **Holdout did not pass**.

PresSense uses radar to decide when to put displays to sleep. A bad setting could turn a screen off while someone is sitting at their desk. Before accepting new settings, the app checks them against a second, independent recording. That safeguard worked. The guide had left the tester one step short.

![Observed times in two separate comparisons. Fitted draft to passing verification went from 13:16 to 2:32. Schedule setup went from 2:47 to 0:11.](../assets/impact.svg)

## Ten minutes spent recovering from one missing step

**Rounds 09 and 13 · Same tester, revised guide and build**

The instructions ended the virtual sequence at **Return**. To a person, returning to a desk includes sitting down. To the simulator, Return meant someone was still moving. It needed one last **Sit**. Switching windows to correct the scene by hand would interrupt the recording.

| What the app saw | First attempt | Revised sequence |
| --- | ---: | ---: |
| Distinct readings in the final second of settled sitting | 0 | 10 |
| Time positively matched as seated after return | 0 s | 8.2 s |
| Postures recaptured after a failed check | 4 | 0 |
| First fitted draft on screen to first recorded pass | 13:16 | 2:32 |

The original tester rebuilt the schedule, reconnected and recorded every posture again. **10:08 elapsed from the failure to the pass.** That recovery took longer than the entire revised check. The correction made the final seated interval explicit. The same finder followed the revised instructions and passed on the first recorded attempt. The model remained unapplied.

## Nine rows of setup before a four-minute test

**Rounds 16 and 17 · A different tester, the same nine durations**

A fresh tester had another problem. They had to build the schedule one duration at a time. The control for adding a step was easy to miss, and choosing a scene immediately changed the room. Two attempts to select digits by dragging failed before the tester switched to the keyboard.

The revised workstation offered a preset. The tester deliberately loaded it over a custom row, chose **Keep**, checked that the row survived, then loaded it again and chose **Replace**. All nine steps matched the guide. The room stayed put until the tester chose **Run**.

| Observed work | Manual schedule | Preset with overwrite check |
| --- | ---: | ---: |
| Logged setup actions | 53 | 4 |
| Schedule entry | 2:47 | 0:11 |
| Run to Finish verification | 3:58 | 3:59 |
| Independent result | Passed | Passed |

**Setup took 2:36 less.** The recording still took about four minutes. The change removed repetitive preparation while keeping the test intact. [See the boundaries and reproduce the arithmetic](evidence/README.md).

## Before the campaign, even a green build could be the wrong one

The owner was trying preview after preview, asking where the reflash option had gone and whether the installer contained the latest work. The comparison turned up two different problems. The preview branched before the approved recovery changes. The setup flow also hid reflash until the board had been identified. Retrying the same installer could never settle which version the user was testing.

| Checkpoint | What stopped the handoff | Decision |
| --- | --- | --- |
| Early preview | The evaluator could not isolate the window from the user's active desktop. | Stop before launch. No UI verdict. |
| Recovery-only build | **9 native tests, 82 Rust tests and 35 offline checks passed.** The complete feature set was missing. | Hold the build. A passing subset could still ship a regression elsewhere. |
| Combined candidate | The first Windows compile failed. A narrow correction produced a build that passed 11 native tests, 113 Rust tests and 35 offline checks. | Use that baseline for independent acceptance. The next round tracked seven issues from first use. |

Those are two separate readiness stops and one compile failure before the campaign. The automated counts describe developer checks. None of them is a count of failed releases.

### What one campaign meant

**13 different synthetic desktop binaries, three guide-only revisions and 21 reviews.** The same version label covered many private changes. Comparing hashes kept the tester on the right build. A guide-only correction could go back to its finder without pretending the binary had changed.

| UTC | Evidence |
| --- | --- |
| Dec 23, 2026 | The owner reported the missing recovery option in an earlier preview. |
| Dec 24–25 | Independent Windows testers worked through the synthetic packages and a separate native smoke. |
| Dec 25, 04:09 | GitHub published [alpha.13](https://github.com/JediRhymeTrix/PresSense/releases/tag/v0.2.0-alpha.13) with seven assets. |
| Dec 26 | The owner reported five everyday workflows working and credited repeated acceptance testing. |

About **29 hours 20 minutes** separated the initial question and publication. That is elapsed calendar time across engineering, testing and release work. It cannot tell us how many hours the owner spent babysitting builds. The [build record](evidence/README.md#which-build-was-tested) separates internal candidates from public releases.

## Why the first fix wasn’t the finish line

S.UAT gave each new tester only the package, user guides and a virtual workstation. They could move the simulated occupant, disconnect USB, change displays and observe what the virtual operating system did. The person who found each problem came back on a separate copy to check the fix.

Across **16 frozen packages and 21 synthetic review rounds**, 14 rounds contributed at least one new finding to the ledger. Even the fifth fresh UI journey found two problems. The team recorded 41 scoped closures among 42 selected findings. One precise save-notice check remained unverified.

| Where the first evidence came from | Rounds | New findings | What that perspective caught |
| --- | ---: | ---: | --- |
| Fresh UI journeys | 5 | 23 | A saved configuration that left two screens awake |
| Original finders checking revisions | 12 | 15 | A conflict warning that survived removal of both shortcuts |
| A blocked launch and its guide-only follow-ups | 4 | 4 | Instructions that mixed physical wiring with virtual setup |

### “Saved” left both screens awake

**Rounds 03, 08 and 10 · Display setup**

Choosing Office replaced Studio. The virtual group picker failed twice. Save reported success anyway. The tester stepped away and **zero of two screens** started the saver. Only Overview revealed that the system had fallen back to idle behavior.

The returning tester opened the repaired picker, selected both displays and watched both enter the saver. Sitting down returned both to ready. Then they removed one screen. The app still said the old group was configured. Another revision made the missing screen visible on refocus. A test that stopped at the success message would have missed both failures.

### The warning appeared only when someone investigated

**Rounds 02 and 04 · Signal recovery**

On the first revision, the tester confirmed fixes for five of seven previous findings. The difference between Pause and Stop remained partly unclear. Signal loss still looked like startup.

The finder cut the virtual radar feed three times after fresh reports. **All three trials needed a diagnostics toggle** to reveal the warning. In one, the stale message persisted through another 20.5 seconds of observation. The revised dashboard showed **Signal lost** without interaction in both timed checks, about 1.6 and 1.7 seconds after the scheduled interruption. Fresh reports restored the live state without restarting monitoring. These are sampled observations from different checks, not a sensor latency benchmark.

### Cancel meant starting over

**Rounds 01 and 02 · Preserving accepted work**

After a successful seated capture, the tester tried to improve it and changed their mind. Cancel discarded the accepted sample. The returning finder canceled during the countdown and again during active recording. Both times the visible count stayed at 30 and the next posture remained available.

![Thirty readings became zero before the fix and stayed at thirty in each retest](../assets/retry.svg)

### A failure worth keeping

**Rounds 13–15 · Calibration safety**

The room was empty. Saved settings recognized Away, but a draft continued to report Present through **62.7 seconds** of the scored interval. PresSense refused to apply it. The tester followed the revised recovery guidance, lowered Hold sensitivity from 7 to 0 and passed all four phases with zero opposite time in that run. The default setting was never declared fixed by this result.

Four scoped checks passed on that revision. The tester still spotted a warning wrapping beside the wrong controls. The next check verified the whole warning above Cancel at both 1062×791 and 569×791.

## What carried over to a real desk

In a separately authorized native Windows smoke, the historical alpha.13 package received fresh engineering data from a real S3 radar bridge, detected both displays, paused and resumed monitoring, and retained settings across restart. All 9,825 original profile files matched their earlier hashes. The historical build refused an unrecognized input reading. The smoke left diagnostics freshness and setup wording as follow-ups.

A separate engineering investigation shows why the distinction matters. The bridge still appeared ready after the radar fell back to basic reports. The last engineering frame arrived around 179.5 seconds into that run. After firmware work, a separate 380-second observation recorded 3,790 valid engineering frames and no missed heartbeats. The original failure never recurred during that observation, so it did not prove recovery. That work was independent of S.UAT.

The smoke tester did not switch physical inputs, change display power, operate the camera, exercise the tray or global shortcuts, or write firmware. The owner separately reported success trying presence, tuning, camera, telemetry and switching. That was one unscored observation across five areas. Additional engineering changes landed between the native smoke and the owner’s report. We cannot assign all five outcomes to S.UAT or to the downloadable alpha.13 archive.

## How to read the timings

The timings compare individual synthetic sessions before and after specific changes. They include operator actions, automation delays and waits. The returning testers had also learned the product. We have no matched pre-adoption time study, so the comparisons cannot establish how many developer hours S.UAT saved.

## Counting and provenance

The evidence slice includes 18 synthetic run reports, three additional documentation dispositions in the original testers’ transcripts and one native report. The [round ledger](evidence/rounds.csv) uses one row per finder, frozen revision and purpose. Resumptions, approval retries, screenshots and duplicate journey logs do not add rounds. Rows group by workstream and revision rather than exact wall-clock order. The historical slice contains **21 synthetic rounds** on 16 package snapshots. Five fresh UI journeys and twelve returning UI checks ran. Three reviews were docs-only and one launch was blocked. One additional live smoke sits outside that total.

The [finding ledger](evidence/issues.csv) codes 42 selected, independently identifiable user-facing observations from the historical reports and tester conclusions. Count one ID per distinct symptom and recovery criterion. Repeated mentions stay on that ID. A partial fix stays open until the original finder observes the scoped outcome. We separated the missing multi-select from the broken virtual picker because each has a different check. Assign a primary surface, not a speculative root cause. The ledger contains 28 app, 11 guide and 3 fixture findings. It records 41 scoped closures and leaves the exact save-notice case unverified. These are editorial groupings, not the total number of bugs in PresSense. Unresolved coverage, incidental feedback and native smoke observations are separate. Do not convert this selection into a fix rate.

[Coverage exceptions](evidence/coverage.csv) record important limits separately. [Package commitments](evidence/packages.csv) come from local comparison of every file with each historical builder manifest. The inventory digest hashes compact UTF-8 JSON of sorted relative paths with forward slashes mapped to lowercase SHA-256 values. Each synthetic package had 41 files. Native had 47. Identifiers are local to this table. Private transcripts, packages, logs, paths and screenshots are withheld. Run `python tools/check.py` to reproduce the public counts and ownership checks. Public readers cannot independently replay the private history from hashes.

The [PresSense validation guide](https://github.com/JediRhymeTrix/PresSense/blob/main/docs/validation.md) explains policy checks with virtual time. The historical results above come from the redacted records, not that guide.

## Hardware reliability lift remains unmeasured

Predefine the same task, device state, deadline, failure criteria and success observation for each flow. Pair baseline and candidate on the same hardware, firmware, power policy, topology and conditions. Alternate order, reset between attempts and record operator learning, sensor position, lighting, connection loss, temperature and OS interference. Observe the physical outcome independently of UI status. Report attempted, eligible, blocked, skipped and missing observations separately by flow. Preserve failures and describe exclusions before comparing.

Report successes / eligible attempts for each version, paired discordant outcomes and uncertainty. Percentage-point change is 100 × (candidate rate − baseline rate). Relative improvement is 100 × (candidate rate − baseline rate) / baseline rate only for a nonzero baseline. If either denominator is missing, publish neither delta. No matched baseline exists in this record.
