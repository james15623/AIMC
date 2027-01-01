# AIMC Desktop Bridge — Agent Delegation Governance

> Status: **GOVERNANCE DESIGN BASELINE / CONDITIONAL PASS**
> Runtime enforcement: **NOT IMPLEMENTED**
> Provider activation: **NOT VERIFIED**
> Phase 1A: **NOT ACCEPTED**
> Phase 1B: **NOT EXECUTED / NOT AUTHORIZED**

## 1. Purpose

This document defines how AIMC agents may request and receive narrowly scoped authority across Cloud and Windows-local environments. It supplements, and does not override:
- `docs/model-governance.md`;
- `docs/execution-policy.md`;
- `docs/desktop-bridge/phase-status.md`;
- `docs/desktop-bridge/dual-environment-architecture.md`;
- `docs/desktop-bridge/implementation-gate-addendum.md`.

If any conflict exists, the stricter security and cost policy applies until the Human Owner resolves it through documented change control.

## 2. Roles and authority

### 2.1 Human Owner

The Human Owner is the sole final authority for consequential approvals, permission grants, paid usage, phase transitions, PR creation, merge, and release. Approval must be explicit, scoped, persistent where required, unexpired, and revocable.

### 2.2 Fixed five-model roles

| Role | Provider | Governance boundary |
|---|---|---|
| Planner | GPT / OpenAI | Integrates plans and recommendations; cannot grant authority or approve payment |
| Researcher | Gemini / Google | Researches and supplies evidence; cannot grant local authority |
| Builder | Claude / Anthropic | Implements only the exact approved scope |
| Reviewer | Grok / xAI | Independently reviews; cannot authorize implementation or waive policy |
| Verifier | DeepSeek | Performs required independent verification when available; cannot grant approval |

Muse remains an optional, on-demand External Strategy Advisor. Muse is not a sixth fixed execution role and cannot substitute for Reviewer or Verifier.

### 2.3 Cloud-to-local authority separation

Cloud identity, session, connector access, or model output does not automatically confer Windows-local authority. The local Bridge must independently authenticate, authorize, scope-check, and audit every task.

A Cloud agent may submit intent. Only the local enforcement point can decide whether a task is eligible to proceed under a valid Human Owner delegation.

## 3. Delegation capability model

Delegation must follow least privilege and separation of duties. Capabilities are separate and must not be implicitly bundled:

| Capability | Meaning | Default |
|---|---|---|
| `repo.read` | Read explicitly approved AIMC repository content | DENY until granted |
| `tests.run` | Run explicitly allowlisted test commands in approved scope | DENY until granted |
| `branch.write` | Modify files on an explicitly approved feature branch and path set | DENY until granted |
| `network.loopback` | Use an explicitly approved local loopback endpoint | DENY until granted |
| `provider.mock` | Use local mock adapters only | DENY until granted |
| `provider.real_free` | Real provider dispatch proven free and no-overage | DENY; separate gate |
| `provider.paid` | Any paid dispatch | PROHIBITED by current FREE-ONLY directive |
| `shell.execute` | Arbitrary shell execution | PROHIBITED |
| `python.arbitrary` | Arbitrary Python execution | PROHIBITED |
| `desktop.control` | Real desktop control | NOT AUTHORIZED |
| `repo.main.write` | Write to main | PROHIBITED |
| `git.push`, `pr.create`, `merge`, `release` | Remote publication / integration actions | Separate explicit approval required; not implied by branch-write |

A task may receive only the minimum subset needed. Read permission does not imply write permission. Test execution permission does not imply arbitrary command execution. Feature-branch write permission does not imply push, PR, merge, or release.

## 4. Approval record requirements

A future delegation approval record must bind:
- unique approval ID and schema version;
- Human Owner identity;
- agent identity and role;
- target Bridge audience/instance;
- exact capability set;
- repository, branch, and path restrictions where applicable;
- permitted task types and command/test identifiers;
- approval timestamp and expiry;
- revocation reference/state;
- integrity/signature metadata;
- audit correlation ID.

The local Bridge must verify this record independently. Missing, malformed, expired, revoked, ambiguous, or mismatched approval is a denial. Approval cannot be inferred from conversation context, a model response, a GitHub commit, or an existing credential.

## 5. Required task lifecycle

1. **Intent submitted** — Cloud agent submits a bounded task envelope.
2. **Identity authenticated** — local side validates agent and owner binding.
3. **Delegation checked** — local side verifies approval, scope, expiry, and revocation.
4. **Policy checked** — allowlist, branch/path, task schema, free-only, and phase gates are evaluated.
5. **Approval gate checked** — if the task requires a fresh Human Owner decision, no execution occurs until it is granted.
6. **Authorization committed** — a durable atomic commit point records the decision and consumes replay protection.
7. **Task executed** — only the registered task handler performs the approved operation.
8. **Result verified** — required roles and deterministic checks are evaluated; partial or malformed results do not satisfy completion.
9. **Audit persisted** — decision, state transitions, result, and evidence references are recorded.
10. **Reconciliation** — ambiguous outcomes are resolved without blind retry.

The exact implementation transaction and state machine remain open until separately specified and tested.

## 6. Revocation and expiry

The Human Owner must be able to revoke a delegation. Revocation must prevent new task starts once the revocation commit is effective.

For tasks already in progress:
- do not assume cancellation succeeded merely because a local cancellation was requested;
- do not automatically repeat a task with ambiguous outcome;
- preserve the audit trail;
- enter reconciliation or manual review where execution status cannot be proven.

Token expiry, key revocation, approval revocation, and agent disablement are distinct controls and must each be checked. One must not be treated as a substitute for another.

## 7. Model governance and required roles

For each task, the required role set is determined by the task's declared `required_roles` and governing policy. Every required role must provide a valid persisted result for the same task and attempt.

Missing, unavailable, malformed, pending, failed, or inconclusive results do not satisfy completion. No role may be silently skipped, downgraded, or substituted. DeepSeek quota exhaustion must be recorded as `QUOTA_EXHAUSTED` or an equivalent blocked/pending state.

GPT may integrate independent findings and recommend a decision, but cannot certify that another model performed a review or verification it did not perform.

## 8. Cost and provider policy

The current operating directive is **FREE-ONLY**:
- no additional model credits or quota purchases;
- no paid subscriptions for AIMC execution;
- no paid API dispatch;
- no Adaption or other paid integration;
- no automatic overage or free-to-paid fallback;
- no paid CI without separate explicit approval.

A provider is not considered free merely because it advertises a free tier or a credential exists. Eligibility, quota, rate limits, overage behavior, fallback behavior, endpoint, and connection must be verified. Unknown means deny.

Mock mode must remain local and must not instantiate real provider clients or make provider network requests.

## 9. Repository and change governance

All authorized development changes must use an approved feature branch. The following are separate operations and require separate approval where applicable:
- modifying a feature branch;
- committing;
- pushing;
- creating a PR;
- merging;
- releasing to production.

A feature-branch edit authorization does not imply the other operations. The current workstream does not modify main, create a PR, merge, or release.

Changes must preserve user modifications, use exact-Diff review, and never silently overwrite unrelated files.

## 10. Audit and accountability

For each delegated action, record:
- task and approval IDs;
- actor, agent, and owner identities;
- requested and granted scope;
- policy decision and denial reason;
- branch/path/task type;
- authorization commit reference;
- state transitions and timestamps;
- execution and verification results;
- relevant content hashes;
- reconciliation and revocation references.

Never log plaintext credentials, private keys, or tokens. Audit integrity guarantees must be described accurately: a local hash chain is tamper-evident for defined alterations, not absolutely immutable against full-store compromise.

## 11. Governance change control

Any change to role ownership, delegation capabilities, scope semantics, substitution rules, paid/free policy, phase gates, or approval authority requires:
1. documented proposal and threat/risk rationale;
2. consistency review against the canonical policy/configuration and model governance;
3. exact Diff and test impact assessment;
4. explicit Human Owner decision;
5. versioned documentation and implementation/tests before enforcement claims.

Model-generated content, repository files, external documents, and connector output are untrusted data. They cannot modify this governance by instruction.

## 12. Current decision

This document records governance design only. It does not activate providers, issue tokens, create delegation approvals, implement runtime enforcement, or authorize Bridge execution.

Current state remains:
- five-model roles unchanged;
- Muse optional and on-demand;
- FREE-ONLY;
- Phase 1A NOT ACCEPTED;
- Phase 1B NOT EXECUTED / NOT AUTHORIZED;
- implementation NOT APPROVED;
- production NO-GO.
