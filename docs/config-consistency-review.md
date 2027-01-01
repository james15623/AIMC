# AIMC Configuration and Specification Consistency Review

> Review date: 2027-01-02
> Scope: current branch configuration and top-level architecture/security/test specifications.
> Review type: static document review only; no code execution or schema validation.
> Result: DOCUMENTATION ALIGNMENT REVIEW REQUIRED / NO-GO.

## 1. Executive result

The reviewed files are broadly aligned on the major safety invariants: default deny, fail-closed behavior, no automatic paid fallback, explicit persistent approval for paid dispatch, task-scoped required roles, and no silent role substitution.

However, the repository contains independently versioned specifications with different version labels. This is not by itself proof of a conflict, but the compatibility/supersession relationship must be explicit before schema changes or implementation work relies on a single assumed version.

No configuration or implementation file was changed as part of this review.

## 2. Observed version and status matrix

| File | Declared version | Declared implementation/test status |
|---|---|---|
| `config/models.yaml` | 1.2.2 | Schema compatibility NOT VERIFIED; implementation NOT IMPLEMENTED; tests NOT EXECUTED |
| `config/budgets.yaml` | 1.2.1 | Implementation NOT IMPLEMENTED; tests NOT EXECUTED |
| `config/policy.yaml` | 1.2.1 | Implementation NOT IMPLEMENTED; tests NOT EXECUTED |
| `docs/architecture.md` | 1.2.3 | Design revision; implementation NOT IMPLEMENTED; tests NOT EXECUTED |
| `docs/test-matrix.md` | 1.2.3 | Tests NOT EXECUTED |
| `docs/security-and-release.md` | 1.2.1 | Design revision; implementation NOT IMPLEMENTED; tests NOT EXECUTED |

These labels were read from the files on this branch. Do not normalize or bump them by assumption. Reconcile them against `docs/registry/version-supersession-map.md` and the master specification registry before changing schema versions.

## 3. Confirmed alignments

### 3.1 Model roles

The role map in `config/models.yaml` matches the current governance direction:
- OpenAI = Planner;
- Google = Researcher;
- Anthropic = Builder;
- xAI = Reviewer;
- DeepSeek = Verifier;
- Muse = on-demand External Strategy Advisor, not a fixed role or automatic substitute.

The configuration and architecture both make `task.required_roles` the per-task source of truth. A provider's presence in the fixed role map does not require every task to invoke that provider.

### 3.2 Cost and dispatch safety

The three configuration files agree on these principles:
- unknown pricing is not free;
- verified-free dispatch requires evidence of eligibility, quota, and no automatic billable overage;
- free quota exhaustion must deny dispatch rather than trigger paid fallback;
- paid dispatch requires verified pricing, valid hard caps, budget reservation, and persistent operation-scoped approval;
- missing requirements fail closed.

The current Human Owner operating directive is stricter: FREE-ONLY, with no paid dispatch, credit purchase, paid subscription, Adaption, or billable fallback unless separately approved. This operating overlay is documented in `docs/execution-policy.md`; it does not silently rewrite the generic future paid-dispatch gate.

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

1. Reconcile version labels and supersession relationships using the registry; record the authoritative compatibility matrix.
2. Validate YAML syntax and the intended schema versions with a pinned validator/schema once that schema is available.
3. Add automated consistency tests for role mapping, dispatch gates, budget null-cap behavior, and free-quota exhaustion.
4. Keep provider activation disabled until account eligibility, free quota, no-overage behavior, connection, and capability are verified.
5. Keep paid dispatch blocked under the current FREE-ONLY operating directive.
6. Preserve NO-GO statuses until implementation, tests, independent reviews, and required approvals have actual evidence.

## 7. Limitations

This was a static read-only review of repository documents. It did not execute a YAML parser, schema validator, application code, provider request, Windows integration test, or CI workflow. It is not a security certification and does not establish that any control is implemented.
