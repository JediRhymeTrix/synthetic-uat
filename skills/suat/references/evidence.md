# S.UAT evidence and documentation

## Candidate ledger

Record production and synthetic build identifiers, checksums, selected platform/versions, adapter map, parity check, docs snapshot and origins, test profile/workspace, runner, scope, and any explicit preconditions or permissions. Compare source or package manifests to prevent accidentally testing a different path. Freeze and store builder evidence separately from tester inputs.

Track each finding with an ID, discovered-by run, build and docs version, observed symptom, expected outcome and basis (UI, public docs or neutral user goal), shortest reproduction, exact text or error, evidence and scope, one owner and explicit closure criteria. A screenshot can corroborate a UI result but does not prove an unobserved action. Log what was actually exercised and the action/evidence timestamps. Mark outcomes **pass**, **fail**, **blocked**, **not exercised**, or **not applicable**. Close only with reproducible evidence on the intended candidate. Deduplicate without losing evidence.

For minor closeout, record the blind baseline, revised checksums, full diff reviewed, eligibility rationale, original finders, targeted results and transcript and evidence audit. Mark the fresh repeat as skipped under the exception. Never count it as a pass. Carry forward explicit limits and unresolved coverage. Record live smoke separately.

## Packaged features

Start from the approved scope and the public guide. Record one row per feature, supported interface and extracted release variant. Include changed recovery paths and prior fixes in the combined package. Resolve a missing or undocumented surface with the owner. Never infer parity from source, a version string or another interface.

1. Compare the downloaded archive, unpacked inventory, guide and launched executable or service revision with trusted records from the freeze. Bind the intended release executable by digest before another build can add alternatives. Refuse missing, duplicate or changed matches. Verify the running dependency and adapter identities. Keep private traces separate.
2. Verify capability and default separately in each variant. Confirm each promised control is discoverable, then verify its documented initial state on a clean profile, including default-off options. Exercise a safe transition in simulation and check its immediate feedback and resulting state. Check the first documented command, help, interruption, cancellation and restart behavior where supported. Record expected versus observed outcomes and the last confirmed step.
3. For a package or guide change, freeze a new inventory. Reuse only deterministic checks with identical evidence inputs, environment, tool, options and scope. Never carry acceptance across builds. Preserve negative and blocked results, then reconcile every row against independent evidence after the run. A missing prerequisite blocks the affected row.

## Process continuity

For long-running work, record the observed start time, executable digest, local process or service instance, health signal and stop time in order. Check continuity before and after each event. A replacement instance may demonstrate recovery but cannot prove uninterrupted operation. Keep crashes, gaps, retries and blocked observations visible. Use pseudonyms when sharing. Never collect credentials or unrelated process data.

## What the testers do

Start with what a new user actually sees: install or launch, first-run/setup, configuration and recovery. Use the documented interface and the supplied user-facing docs. Choose representative normal flows, variants, and benign input changes: cancel, go back, retry, invalid or missing required values, no device/data, interrupted or stale session, restart and save/reload. Review labels, paths, prerequisites, feedback, next steps, onboarding discovery and platform-specific differences. Where relevant and safe cover keyboard access, input focus, narrow windows, DPI and settings persistence. No exploit attempts, attacks, hidden functionality or out-of-scope external changes. On the live lane also inventory all visible in-scope controls and workflows against the approved live smoke boundary.

Once the blind session has ended, the coordinator compares every documented instruction and claim for the exercised surfaces to the actual interface. Check labels, navigation, prerequisites, defaults, recovery instructions and limitations. Flag unsupported claims and stale screenshots. Fix the appropriate source-of-truth documentation and product together. Distinguish a real defect from a missed or unsupported assertion, but record a reasonable discovery or clarity problem even if implementation is correct. Never alter instructions to hide a product failure.

Review the full chronological conversation, all available evaluation/action output and key screenshot anchors. Document denied/skipped controls and confounders explicitly. Separate developer test, Synthetic UAT (S.UAT), live smoke, human/hardware-specific validation, and deployment/release evidence. Preserve private evidence only in the approved project/storage, not in future blind prompts, public docs, or unrelated agent contexts.
