# AIMC Configuration and Specification Consistency Review

> Review date: 2027-01-02
> Scope: current branch configuration, version/supersession records, and top-level architecture/security/test specifications.
> Review type: static document review only; no code execution or schema validation.
> Result: DOCUMENTATION BASELINE RECONCILED; RUNTIME ENFORCEMENT AND VALIDATION STILL REQUIRED / NO-GO.

## 1. Executive result

The reviewed files are broadly aligned on the major safety invariants: default deny, fail-closed behavior, no automatic paid fallback, explicit persistent approval for paid dispatch, task-scoped required roles, and no silent role substitution.

The differing version labels are intentional, file-local versions rather than evidence of one global version mismatch. The existing `docs/registry/version-supersession-map.md` explicitly states that there is no assumption that every repository file shares one project-wide version, and records the scoped relationships. This review therefore does not recommend normalizing version numbers.

The supersession map itself is a DRAFT and its header references an earlier branch/source snapshot. It is useful as a recorded interpretation aid, not a self-approving authority. Its applicability to the current branch should be maintained through a separately reviewed update if the project formally adopts that map.

No canonical configuration schema or runtime implementation was changed as part of this review.

## 2. Observed version and authority matrix

| File | Observed version | Interpretation |
|---|---|---|
| `config/models.yaml` | 1.2.2 / schema 1.2.2 | Scoped model-role synchronization revision; schema compatibility NOT VERIFIED |
| `config/budgets.yaml` | 1.2.1 / schema 1.2.1 | Canonical budget configuration; no supersession recorded |
| `config/policy.yaml` | 1.2.1 / schema 1.2.1 | Canonical security, authorization and dispatch policy; no supersession recorded |
| `docs/architecture.md` | 1.2.3 | Scoped workflow-completion-integrity design revision; not blanket replacement of v1.2.1 |
| `docs/test-matrix.md` | 1.2.3 | Additive test-plan revision; tests NOT EXECUTED |
| `docs/security-and-release.md` | 1.2.1 | Reviewed security/release specification; no later supersession recorded |

The relationships above follow the recorded interpretation in `docs/registry/version-supersession-map.md`. These versions must not be automatically bumped or flattened into a single version number.

## 3. Confirmed alignments

### 3.1 Model roles

The role map in `config/models.yaml` matches the current governance direction:
- OpenAI = Planner;
- Google = Researcher;
- Anthropic = Builder;
- xAI = Reviewer;
- DeepSeek = Verifier;
- Muse = on-demand External Strategy Advisor, not a fixed role or automatic substitute.

The configuration and architecture make `task.required_roles` the per-task source of truth. A provider's presence in the fixed role map does not require every task to invoke that provider.

### 3.2 Cost and dispatch safety

The canonical configuration files agree on:
- unknown pricing is not free;
- verified-free dispatch requires evidence of eligibility, quota, and no automatic billable overage;
- free quota exhaustion must deny dispatch rather than trigger paid fallback;
- paid dispatch requires verified pricing, valid hard caps, budget reservation, and persistent operation-scoped approval;
- missing requirements fail closed.

The current Human Owner operating directive is stricter: FREE-ONLY, with no paid dispatch, credit purchase, paid subscription, Adaption, or billable fallback unless separately approved. This operating overlay is documented in `docs/execution-policy.md` and elaborated in `docs/free-only-enforcement-design.md`. It does not silently rewrite the generic future paid-dispatch gate in the canonical policy schema.

### 3.3 Verification and completion

The architecture and model governance documents agree that required roles are task-specific and cannot be silently substituted. Required verification must have its own persisted evidence. DeepSeek quota exhaustion leaves a required L3 gate pending/blocked; another model cannot impersonate DeepSeek.

## 4. Configuration values that currently block real dispatch

The reviewed configuration contains explicit unverified or unset values:
- all provider slots are disabled;
- provider billing status is unverified;
- free eligibility and quota require runtime evidence;
- per-run, daily, and monthly hard caps are null;
- ledger timezone and provider billing currency are unset/unknown;
- FX conversion is disabled and pending verification;
- real-mode dispatch defaults to deny when requirements are missing.

Accordingly, the current configuration is not evidence that any real provider route is ready. Mock mode is the intended safe development route while real-provider verification remains incomplete.

## 5. Security and release readiness

The reviewed security specification keeps high-risk capabilities disabled or blocked pending implementation and tests:
- outbound network destination/DNS enforcement remains pending;
- Windows handle-level workspace verification is not implemented;
- Runner is disabled and requires Windows Job Object controls before activation;
- Release Guard is disabled pending reproducible manifests, approval integrity, nonce replay prevention, staging isolation, and recovery behavior;
- production remains NO-GO.

The test matrix is a list of required scenarios, not a test report. A scenario listed in the matrix must remain NOT RUN until actual execution evidence is recorded.

## 6. Required follow-up before implementation claims

1. Keep the existing file-local version relationships; only revise them through explicit, scoped change control.
2. Validate YAML syntax and intended schema versions with a pinned validator/schema once that schema is available.
3. Implement a runtime FREE-ONLY operating-mode guard ahead of provider client creation and network dispatch, as specified in `docs/free-only-enforcement-design.md`.
4. Add automated consistency and negative tests for role mapping, dispatch gates, budget null-cap behavior, free-quota exhaustion, and the FREE-ONLY override.
5. Keep provider activation disabled until account eligibility, free quota, no-overage behavior, connection, and capability are verified.
6. Preserve NO-GO statuses until implementation, tests, independent reviews, and required approvals have actual evidence.

## 7. Limitations

This was a static read-only review of repository documents. It did not execute a YAML parser, schema validator, application code, provider request, Windows integration test, or CI workflow. It is not a security certification and does not establish that any control is implemented.
