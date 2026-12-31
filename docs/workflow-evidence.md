# What the checks caught

Run `python tools/features.py` from the checkout with Python 3.10+. Compare the [recorded output](feature-output.txt) with [the ordinary room-picker demonstration](demo.md). The harness builds only local, fictional examples. It never accepts a third-party executable.

## Test the promise in the package

The packaged command lists an offline practice mode. In one altered variant the listing was present but the command did nothing. In another the command worked but a fresh session already started offline. Separate action and clean-default checks distinguished both from the unchanged control. The sample never connects to an external service.

The existing demonstration verifies cancellation, disconnection, recovery, invalid input and isolation. Four other assertions were missing. For each deliberately altered copy, the old checks passed on the same inventory for which a new assertion found the seeded failure. Both sets passed on the clean control.

| Seeded difference | What the added check observes |
| --- | --- |
| Cancel disappears from help | The list of documented commands in the shipped CLI |
| Cedar seats three people | The capacity printed by the embedded directory for a four-person goal |
| Selecting Cedar reports no selection | Feedback immediately after confirmation and the saved state in status |
| The guide says to use browse | The result of the first instruction from the packaged guide |

Four packages with a different inventory and one guide edit after freezing were also refused before launching the targeted journey against the original identity. The altered packages were intentionally exercised separately under their own fixture identities. A hash from inside a package alone cannot identify an approved release.

These are selected teaching cases, not a sample of real defect rates. The original check also caught a general failure in confirmation feedback during development. The targeted example isolates a first-choice failure that the later recovery check misses. Keep both checks. Neither replaces an independent tester.

## Reuse only the invariant work

The [PresSense inventories](evidence/packages.csv) contain 16 synthetic packages and 13 distinct desktop digests. The fixture calls a deterministic digest-format check 16 times without reuse and 13 times with reuse. All 16 results match. Every package inventory stays in the test set. This counts calls to one function. No historical builds, test rounds or minutes are claimed as saved.

For a real cache, bind the exact input bytes, environment, tool version, flags and check scope. Confirm provenance before reuse. Miss or invalidate on any change. A guide change can require a new journey even with the same executable. Ultra's provisional work still needs a test with verified inputs. There is no measured Max versus Ultra wall-clock comparison here.

## What the public campaign measured

The [PresSense case study](pressense.md) follows one tester across two revisions per comparison. In rounds 16 and 17 the same schedule took 53 and 4 logged actions to prepare. Execution took about four minutes in both runs. In rounds 09 and 13 the first draft to successful verification took 13:16 and 2:32. The product and guide changed. Neither comparison estimates the effect of installing a skill or establishes a hardware reliability gain.
