# Speedup

Speedup groups two optional skills. Pick a mode explicitly for one task. Both preserve model, effort, budget, permissions and release checks. Neither promises a speed gain.

| Decision | [Max mode](../skills/max-mode/README.md) | [Ultra mode](../skills/ultra-mode/README.md) |
| --- | --- | --- |
| The build is running | Check the guide and prepare known fixtures | Do the same |
| The archive layout is uncertain | Wait before writing a dependent check | Try one cheap disposable fixture if the likely benefit justifies it |
| The package arrives | Verify identity and run the packaged checks | Reconcile or discard assumptions, then run those same checks |
| A gate is blocked | Preserve evidence and continue independent work | Same limits, including the ban on speculative release actions |

## Setup from a reviewed checkout

In a fresh project use the local repository path in place of `.` below. Running from the checkout itself installs into that checkout if you choose project scope.

```sh
npx skills@1.12.2 add . --skill max-mode ultra-mode
```

Select the intended agent and project scope. For one mode, give just its machine name. For manual setup, copy only the desired complete directories from `skills/`. See [installation and recovery](setup.md). Speedup is a category and has no fourth skill to install.

## Existing users

Older `max-mode` installations handle both names. They can stay in place. To split them, back up the old folder, verify the new Max and Ultra in a disposable project, and then replace the old Max through the same agent's supported update route. Keep each ID in one discovery location. If two handlers respond, stop, disable the duplicate and restore the prior folder. A standalone new Max keeps the explicit Ultra fallback when the dedicated skill is absent. Some agents require invoking the installed skill by ID.

## Proving an improvement

Compare the same task, platform, tool versions, inputs and required checks. Record elapsed time including rework, duplicate jobs, resource use and failed or skipped checks. Keep an optimization only if the intended measure improves without losing coverage. [The measured examples](workflow-evidence.md) distinguish repeated work from total time.
