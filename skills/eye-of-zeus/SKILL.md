---
name: eye-of-zeus
description: Lean product and software delivery workflow for existing or new repositories. Use when Codex should analyze market fit, find missing features, critique UX from minor polish to redesign, propose evidence-backed refactors, or implement improvements through requirements, TDD, code, and local manual QA without heavyweight orchestration.
---

# Eye of Zeus

Move a product forward with the smallest useful process. Follow this chain and skip only stages that are genuinely not applicable:

`Market → Requirements → UX → TDD → Code → Manual QA`

## Start lean

Read repository instructions, current docs, git state, run commands, and the smallest set of files that explains the product. Classify it as prototype, MVP, beta, or production and scale rigor accordingly. Preserve user work.

Do not create orchestration state, thread logs, leases, approval schemas, dependency manifests, drift ledgers, or audit portfolios. Reuse existing tooling. For a local single-user MVP, favor core-journey correctness, data safety, obvious security, UX, and a clear run path over enterprise infrastructure.

Ask the user only about product, market, or genuinely ambiguous UX choices. Decide architecture, refactors, implementation, tests, and routine security fixes autonomously. System-required approval for destructive or external actions still applies.

## 1. Market

State the target user, painful job, current promise, alternatives, differentiation, and evidence of demand. Separate facts from hypotheses. Research the market only when current external evidence would change the decision. Suggest features only when they strengthen the promise or repair a broken journey.

## 2. Requirements

Exercise the main journey, then inspect code and tests. Identify:

- functional bugs and missing states;
- required, expected, differentiating, and speculative features;
- security and data-loss risks proportional to real exposure;
- refactors tied to concrete coupling, duplication, change friction, or test difficulty;
- run, test, and release gaps.

Prioritize a short list by user harm, frequency, risk, and effort. Cluster repeated minor issues. Do not invent infrastructure or features merely because mature products commonly have them.

## 3. UX

Find and follow `DESIGN.md`; create a concise one only when a visual product lacks it. For web UI, run the app locally and use `agent-browser`. Never test production. Use `design-taste-frontend` for visual direction and `frontend-design` for craft judgment when installed; load each only when it resolves a real UX question.

Inspect hierarchy, flow, copy, responsiveness, accessibility, spacing, alignment, typography, buttons, icons, states, consistency, and visual character. Distinguish:

- local polish;
- component/system repair;
- section redesign;
- full flow or product redesign.

An approved direction does not prove the implementation is polished. Ask before a structural UX change when intent is uncertain; fix clear consistency, responsive, and accessibility defects autonomously within the established system.

## 4. TDD

For implementation work, select the smallest valuable vertical slice. Write a failing test first for bugs, behavior, data transformations, and stable interfaces. For visual-only changes, use a focused DOM/browser regression when valuable; otherwise state why a test would be artificial. Confirm the failure before coding.

## 5. Code

Implement the simplest cohesive solution that makes the test pass. Prefer proven dependencies and existing patterns. Refactor only as far as the slice requires. Run focused checks, then the applicable full suite. Do not broaden scope because another improvement is nearby; record it in the plan.

## 6. Manual QA

Run the real local product and complete the affected journey as a user. For visual products, inspect representative mobile and desktop states with `agent-browser`, including loading, empty, error, and recovery states when relevant. Check console/network effects, responsiveness, copy, focus, and visual consistency. Fix regressions and repeat the affected check.

## Artifacts and stopping

Prefer existing documentation. Maintain at most:

- `PRODUCT.md` for durable product truth;
- `DESIGN.md` for the visual system;
- `docs/eye-of-zeus/PLAN.md` for the prioritized findings and next slices.

Keep `PLAN.md` short: maturity, market/requirements summary, UX verdict, ordered issues, acceptance checks, and completed evidence. Do not duplicate repository facts.

For analysis requests, stop after one evidence-backed plan that covers the main journey, material risks, missing features, refactors, and UX craft; report assumptions and recommend the first slice. For delivery requests, stop when the requested slice passes tests and local manual QA. Continue to another slice only when the user asked for the full plan or the next work is necessary to satisfy the same outcome.
