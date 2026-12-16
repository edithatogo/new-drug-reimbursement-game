# Plan

- [x] Restore and verify bundle history and annotated tags.
- [x] Verify source ZIP byte identity against `v0.4.0`.
- [x] Resolve UOGTO, Kairos, Voiage, and Reimbursement Atlas pins in ignored cache clones.
- [x] Create and normalize the private GitHub repository without rewriting history.
- [x] Make the complete local Python and Rust baseline green.
- [x] Push `main`, annotated tags, and `codex/ecosystem-integration`.
- [x] Confirm refreshed hosted CI and record its final URL and conclusion.
- [x] Verify Renovate configuration and search all repository history for a bot PR or Dependency Dashboard; record the zero-observation result and authenticated activation contingency. (`renovate-observability-2026-08-20.json`)

## 7 December 2026 — hosted dependency authority maintenance

- [~] Replace the historic manually dispatched write-capable bootstrap job with the pinned, read-only shared native Renovate configuration validator; preserve the workflow path, job name and current dependency policy.
- [ ] Verify exact-head and receiving CI, including the reusable validator, and observe hosted provider continuity. Current hosted dashboard [#90](https://github.com/edithatogo/new-drug-reimbursement-game/issues/90) detects Cargo, GitHub Actions, pep621 and pyenv; merged Renovate #92 and current update proposals demonstrate hosted operation. The August manual closeout remains historical evidence, not a current requirement for two writers.
- [ ] Reconcile legacy provider-specific settings and configuration migration #110 separately; do not change vulnerability-alert settings, OSV scanning, range exceptions or automerge in this increment. Retain historical Dependabot removal chronology hold. No release, publication, payment or scientific acceptance.

Refs edithatogo/repository-standards#2 and edithatogo/renovate-config#15. The historical bootstrap track stays completed; this maintenance increment does not reopen its scientific or release gates.

## 17 December 2026 — accessible research figure outputs

- [x] Add CSV alternatives from the exact plotted arrays, distinct series line patterns, descriptive text and a scoped [accessibility page](../../../ACCESSIBILITY.md). The existing command and CI test runner own this work; no additional dependency or workflow is required.
- [x] Verify all eight plotted series (1,102 points) are numerically unchanged from baseline `fcd0c1c017a7d3508d754fa2f1cfb292b0dc6dd5`. The existing quality gate passed 171 Python tests, Ruff, ty and governance checks on CPython 3.15.2; basedpyright reported zero errors or warnings. CSV/plot parity, committed-data freshness and CLI discovery passed; all three regenerated PNGs were visually inspected. Cargo was unavailable locally, so no local Rust pass is asserted.
- [ ] Verify the final candidate and receiving GitHub checks before recording rollout completion. Manual screen-reader, keyboard and reflow evaluation remains unestablished; the file gate and deterministic figure tests do not certify product WCAG conformance.

This maintenance increment preserves the dependency policy and all scientific,
empirical, release and external acceptance gates.

## 17 December 2026 — hosted update coverage repair

This is a separate follow-up to the 7 December validator change. Configuration
migration [#110](https://github.com/edithatogo/new-drug-reimbursement-game/pull/110)
was received at `4bc3b23a0009b46c1687615c9c4eac012a76ae33`. The starting revision
for this follow-up is `d01164c5bc609fdb12763aa8c24201e1ce0bcfaa`.

- [x] Enable the existing pre-commit hooks and restore vulnerability-alert update proposals with automatic merging disabled. Preserve the inherited OSV setting, Python range exception and NumPy widening rule.
- [x] Resolve the live Paignia Git tag prefix through an `extractVersion` rule scoped to its Cargo manifest and Git source. Signed upstream tag `v0.1.0` resolves to the already qualified `a04a19da06cc50e310a172574ed66f62000b891a`; no Cargo version, revision or lock changes are part of this repair. Future adoption still needs the coupled ecosystem lock, extraction manifest and consumer qualification required by `DEPENDENCY_MIGRATION_PLAN.md`.
- [x] Keep the historical T19 replay dependency at `2f297bf3eb6031e455af41211063a949656a3bcf` under explicit manual qualification. The package rule disables only that Paignia dependency in `verification/paignia-static-v1/Cargo.toml`. Its manifest, lockfile, request and response remain byte-identical to the starting revision, and replay remains governed by the [frozen receipt](../../../docs/validation/receipts/t19-paignia-static-v1.md). The live application remains eligible for reviewed update proposals.
- [x] Add discovery annotations without changing executed action revisions: setup-uv uses its verified `v10.4.2` tag, and the community-standards action and read-only Renovate validator use verified `main` ancestry. GitHub Actions updates require review and retain both no-automerge settings. The separately qualified privacy action and paired merge observer remain at their existing immutable revisions and are outside this automated update scope.
- [x] Account for all five captured Dependabot PRs. [#129](https://github.com/edithatogo/new-drug-reimbursement-game/pull/129) is superseded by the newer CodeQL revision in merged Renovate [#91](https://github.com/edithatogo/new-drug-reimbursement-game/pull/91); [#131](https://github.com/edithatogo/new-drug-reimbursement-game/pull/131), [#132](https://github.com/edithatogo/new-drug-reimbursement-game/pull/132) and [#133](https://github.com/edithatogo/new-drug-reimbursement-game/pull/133) duplicate that received grouped update. [#130](https://github.com/edithatogo/new-drug-reimbursement-game/pull/130) was received at the starting revision above. Their dispositions do not establish the chronology of any earlier Dependabot removal.
- [x] Run the 17-command local quality harness: 171 Python tests and 46 Rust tests pass, together with scope, governance, generated-receipt, compile, Ruff, ty, formatting and Clippy checks. Basedpyright reports zero errors or warnings. Initial resource-killed compiler/type-checker attempts and the missing Clippy component were resolved by installing the hash-verified official component into task scratch, using one Cargo build job and limiting the Node heap; no source gate was changed. The local Renovate 44.166.0 validator passes with its optional RE2 fallback warning; native extraction confirms 28 automatic action/workflow references, two manually qualified references, both external hooks, active live Paignia rules and the narrowly disabled frozen dependency. Official hosted 45.36.0 source supports the same tag-metadata normalization; an actual hosted run remains necessary.
- [ ] Verify exact-head hosted checks. Preserve the actual required `python` and `rust` contexts and all existing security checks.
- [ ] Observe a fresh hosted run with the live Paignia lookup warning resolved, both pre-commit hooks detected and the newly annotated actions included. Retain `.github/dependabot.yml` until that replacement coverage and the received update/disposition evidence are qualified.

Vulnerability proposal configuration does not establish GitHub security-alert
settings, permissions or the absence of vulnerabilities. This increment does
not establish scientific, empirical, release or account-wide rollout acceptance.

The frozen replay's request/response SHA-256 check and `cargo test --locked
--offline` also pass (one exact-result test). Lookup behavior was checked against
the hosted version's [release normalization](https://github.com/renovatebot/renovate/blob/45.36.0/lib/modules/datasource/common.ts)
and [digest resolution](https://github.com/renovatebot/renovate/blob/45.36.0/lib/workers/repository/process/lookup/digest.ts)
source, with the signed [Paignia tag object](https://api.github.com/repos/edithatogo/paignia/git/tags/838ca7d04d7807c10a23f9c6fbd6cd7e8a9d825f)
verified independently.
