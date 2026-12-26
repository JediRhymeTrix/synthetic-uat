# Launch brief · local draft

## Who this helps

Start with maintainers who repeatedly guide new users through releases that already pass CI. Lead with the lost 30 readings and the one-minute [room-picker walkthrough](demo.md). A maintainer should be able to inspect the procedure before installing anything.

## What established projects show

These are rounded GitHub stars displayed during the December 2026 preparation snapshot, frozen as context. They measure neither installs nor the effect of a README. No project endorsement is implied.

| Repository | Stars | Observed pattern | Choice for S.UAT |
| --- | ---: | --- | --- |
| [Matt Pocock’s skills](https://github.com/mattpocock/skills) | 357.5k | Opens with an engineering problem and a short installation path | Explain the gap between familiar builders and first use. Offer one source command without promising setup speed. |
| [Superpowers](https://github.com/obra/superpowers) | 343.7k | Describes stages and how to check activation | Draw the round and include a planning-only smoke prompt. |
| [Andrej Karpathy skills](https://github.com/multica-ai/andrej-karpathy-skills) | 243.2k | A few principles with concrete examples and tradeoffs | Keep one scoped skill. Avoid global rules and describe when to skip it. |
| [Anthropic skills](https://github.com/anthropics/skills) | 212.2k | Inspectable skill folders, examples and prompts | Keep references portable. Separate a runnable example from the package. |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 171.8k | Shows the output visually | Pair an original illustrated before/after with a real CLI report. |
| [Awesome Copilot](https://github.com/github/awesome-copilot) | 42.4k | Learning paths and community contributions | Offer paths for documentation and repository owners. Ask external reviewers to reproduce the demo before directory submission. |
| [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) | 36.4k | Trigger examples and focused review categories | State use cases up front. Separate app, guide and fixture observations. |
| [Stitch Skills](https://github.com/google-labs-code/stitch-skills) | 19.0k | Distinguishes prerequisites, agent setup and installation scope | Start project-local. Explain when runner isolation and adapters are needed. |

## Closest comparisons

[Browserbase Agent Experience](https://github.com/browserbase/skills/blob/main/skills/agent-experience/SKILL.md) already examines onboarding for a product, SDK or guide with minimal instructions and traces. [Verified Eval](https://github.com/browserbase/skills/blob/main/skills/verified-eval/SKILL.md) compares browser session types on the same selected flows. Choose those for developer onboarding analysis or a browser-session comparison. S.UAT focuses on the chain of evidence across releases. Pair the exact production artifact with its user guides and isolated build, preserve regression ownership while introducing fresh eyes, audit each disposition and keep any authorized native smoke separate. A browser runner can supply one adapter without taking over these decisions.

Adjacent tools answer different questions. The [skills CLI](https://github.com/vercel-labs/skills) demonstrates local discovery, install choices and telemetry controls. [Playwright MCP](https://github.com/microsoft/playwright-mcp) documents browser tooling and security boundaries. Browser access alone cannot isolate secrets or guarantee independent acceptance. Neither is a required runtime for the manual skill.

## Repository and release gates

- Proposed repository **synthetic-uat**. About copy — **Synthetic user acceptance testing for AI agents. Test releases and user guides with isolated fixtures, blind journeys and original-finder regression.**
- Proposed topics — `synthetic-uat`, `user-acceptance-testing`, `agent-skills`, `ai-agents`, `quality-assurance`, `regression-testing`, `documentation-testing`, `test-automation`. [GitHub search](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories) looks at name, description and topics by default. Keep the machine ID `suat`.
- Confirm ownership and redistribution rights for the adapted skill and historical summaries. No applicable public license was established. Ask the owner to choose terms. Consider [MIT](https://opensource.org/license/mit) for a short permissive notice or [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) for an explicit patent grant and additional notice obligations. Review the chosen terms before inviting contributions.
- Obtain approval for repository creation and public visibility. Verify author metadata, enable private vulnerability reporting and specify a private conduct contact. Keep all transcripts and original captures private. Get a second reader to check the redacted claims.
- On a clean checkout verify local discovery, the manual install and prompt, links, workflow lint, package contents and the demo. Conduct an authorized isolated forward test. Record actual platform and agent versions. Do not infer a compatibility list from file format.
- After the destination is public and verified, test the advertised source install from a clean project. Confirm one skill appears. Only then remove the proposed-install qualifier and submit the separate PresSense cross-link for review.
- Proposed first release **v0.1.0**. Record the exact reviewed commit, publish notes with tested capabilities and limitations, package only the skill directory as the install asset and attach SHA-256 checksums. Keep the demo available in source. Require explicit release approval. For a broken release, mark it affected, direct users to restore a known-good copy and ship a corrective tag. Never repoint a tag.

## Distribution sequence

1. GitHub first. Verify the mobile README, accessibility text and relative links. Use the original [capture comparison](../assets/retry.svg) as the basis for a social card after checking host format requirements. Record the CLI walkthrough with fictional data.
2. [skills.sh](https://skills.sh/docs/faq) discovers real installations through aggregate CLI telemetry. Check the actual listing before linking it. No manual submission, synthetic install campaigns or badge claims.
3. Ask a relevant project maintainer for an independent trial. Submit to a community directory only if its rules and supported formats fit. [Claude marketplaces](https://code.claude.com/docs/en/plugins/create-marketplace) can be self-hosted. Official directory review is separate. Defer wrappers until a verified need exists and keep one source.
4. Share a demonstration in one relevant community after approval. Disclose authorship and answer questions about isolation and costs. Respect self-promotion rules. Avoid simultaneous cross-posts.

## Drafts · do not post

**Release** — S.UAT v0.1.0 packages a docs-only acceptance workflow, a room-picker demo and evidence templates. Try a cancellation, disconnect the simulated directory and check what survives. The CI example prepares handoffs. You supply independent testers and live permissions.

**Show HN: S.UAT – Test a release using only its user guide** — I kept walking testers through setup. I wanted to see where someone would get stuck without my explanations. In one radar app, Cancel wiped 30 finished readings. The same tester verified the fix twice. Here’s a small offline CLI you can try without any devices. How do you prevent a fresh tester from inheriting the builder’s assumptions?

## Measure after launch

Compare equal weekly windows. Record aggregate repository views and clones, voluntary demo success reports over all voluntary attempts, actionable independent issue reports over all submitted reports, and median time from initial report to evidence-backed closure with open cases listed separately. Track observed CLI directory totals separately. Opt-outs, repeated installs, self-selection and referral changes limit comparisons. Do not correlate users across channels, store identifiers or instrument the skill. A missing denominator stays unknown. No launch measurements exist yet.
