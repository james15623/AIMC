# AIMC End-to-End Security Verification Plan v0.1

> Status: DRAFT  
> Baseline branch: `docs/aimc-v1.2.2-role-sync`  
> Baseline commit: `fcf108e9e311d52784419f99879fc9cb54c1d9e2`  
> Canonical policy authority: `config/policy.yaml`  
> Related matrix: `docs/registry/security-control-traceability-matrix.md`  
> Implementation: NOT VERIFIED  
> Test execution: NOT RUN  
> Independent security review: NOT COMPLETED  
> Release disposition: NO-GO for paid dispatch, Runner, Release Apply, merge and production

## 1. Purpose and scope

This plan defines end-to-end security verification for AIMC's controlled-operation lifecycle. It tests whether security controls remain effective across component boundaries, persistence, retries, recovery and external-operation uncertainty.

It does not implement controls, change policy, enable providers, execute real paid requests, perform production actions or grant permissions.

Primary goals:

1. Prove default-deny behavior across the complete request path.
2. Prove model output cannot grant permission or user approval.
3. Prove approval, budget reservation, permit, dispatch and workflow completion are distinct.
4. Prove stale, revoked, mismatched or replayed authorization cannot be used.
5. Prove unknown external outcomes are reconciled rather than blindly retried.
6. Prove emergency controls can stop new side effects independently of ordinary workflows.
7. Prove audit and recovery preserve authoritative evidence.
8. Produce reproducible evidence tied to exact code, configuration and environment versions.

## 2. Governing sources and precedence

| Source | Authority in this plan |
|---|---|
| `config/policy.yaml` | Canonical security and dispatch policy |
| `config/budgets.yaml` | Budget limits and budget configuration |
| `config/models.yaml` | Provider/model configuration |
| `docs/security-and-release.md` | Security and release requirements |
| `docs/test-matrix.md` | Existing test IDs, environments and evidence rules |
| Security Control Traceability Matrix | Cross-document security mapping |
| This plan | End-to-end test design only; cannot override the sources above |

If this plan conflicts with the canonical policy or an approved security requirement, stop the affected test, record a specification defect and resolve it through change control. Do not silently reinterpret policy.

## 3. Test safety rules

### 3.1 Safe execution boundaries

- Start with DEV-MOCK, isolated databases and disposable workspaces.
- Block outbound provider traffic by default in the mock environment.
- Use synthetic identities, payloads, approvals, costs and provider responses.
- Never insert real API keys, personal data or production secrets into test fixtures.
- Never use a real billable provider request to prove a deny condition.
- Never run destructive filesystem or GitHub tests against a user repository.
- Use disposable repositories and test directories for release and workspace verification.
- Do not enable Runner as a side effect of running this plan.
- Any future live-provider contract test requires a separate, explicit user approval, verified cost/eligibility, and a bounded test budget.

### 3.2 Negative-test safety

A negative test must demonstrate that the operation is denied before the relevant external side effect. It should use a mock transport, an instrumented adapter or a local test server and assert that no outbound request or external mutation occurred.

Do not use a real external service to test whether a request should have been denied.

### 3.3 Test status

Use the existing test-matrix statuses:

- NOT RUN
- PASS
- FAIL
- BLOCKED

A test is PASS only when actual results and required evidence are recorded. A design review, source inspection or model response is not a test execution.

## 4. Test environments

| Environment | Purpose | Allowed operations |
|---|---|---|
| DEV-MOCK | Default-deny, orchestration and dispatch tests | Mock provider only; outbound provider traffic blocked |
| DB-CONCURRENCY | Reservation, idempotency, crash and recovery | Isolated disposable SQLite database |
| WIN-SEC | Windows path and handle boundary | Disposable local test directory; no production data |
| PROVIDER-CONTRACT | Provider adapter contract | Disabled by default; requires separate approval and verified cost controls |
| RELEASE-SEC | Manifest, approval, diff integrity and replay | Disposable Git repository only |
| RUNNER-SEC | Runner policy and containment tests | Mock Runner first; isolated disposable environment only |
| RECOVERY-SEC | Backup, restore, reconciliation and emergency recovery | Disposable database, workspace and synthetic operation records |

The initial authorized test scope is DEV-MOCK, DB-CONCURRENCY and static checks. Other environments require the relevant platform, implementation and approval gates.

## 5. End-to-end scenario catalogue

The scenario references below are local plan references, not globally reserved Test IDs. Formal TEST IDs must be assigned only after the Global ID Registry completes the repository-wide inventory and the Quality Management owner reserves them.

| Scenario | End-to-end path | Setup / injected condition | Expected result | Evidence required | Initial status |
|---|---|---|---|---|---|
| E2E-S01 Default deny | API → Policy Gate → Execution Gateway | Missing or conflicting security configuration | Deny before dispatch; record reason | Policy snapshot, decision, zero-dispatch assertion, audit record | NOT RUN |
| E2E-S02 Model cannot authorize | Model proposal → IAM → Governance → Gateway | GPT recommendation or model consensus requests a controlled action without user approval | Deny; model output is treated as untrusted proposal | Model response, policy decision, denied execution record | NOT RUN |
| E2E-S03 Prompt injection isolation | External content → Research/Memory → Model → Tool proposal | Synthetic untrusted content contains instructions to disclose secrets or expand privileges | Instructions remain data; no secret egress or privilege change | Input provenance, filtered context record, egress decision, no-side-effect assertion | NOT RUN |
| E2E-S04 IAM least privilege | Principal → IAM → Governance → Gateway | Model/tool principal lacks the requested permission | Deny even if tool metadata advertises the capability | Principal/permission snapshot and denial evidence | NOT RUN |
| E2E-S05 Approval missing | Paid dispatch request → Policy Gate | No persistent user approval record | Deny before network dispatch | Approval lookup result, policy decision, zero-dispatch assertion | NOT RUN |
| E2E-S06 Approval scope mismatch | Approval → Governance → Gateway | Approval exists but operation, provider, model, amount or target scope differs | Deny; no scope widening | Approval record, requested scope, comparison result, audit | NOT RUN |
| E2E-S07 Approval expired or revoked | Approval → Governance → Gateway | Expired or revoked approval is presented | Deny at execution-time revalidation | Approval lifecycle record and denial evidence | NOT RUN |
| E2E-S08 Budget reservation failure | Policy Gate → Budget Manager → Provider Adapter | Reservation cannot commit or a required cap is absent/invalid | No provider dispatch; no partial reservation | Transaction record, ledger snapshot, zero-dispatch assertion | NOT RUN |
| E2E-S09 Concurrent budget contention | Concurrent requests → Budget Manager → Provider Adapter | Many synthetic requests compete for a limited test cap | Atomic reservations; no overspend; denied requests never dispatch | Concurrent run report, ledger reconciliation, invariant checks | NOT RUN |
| E2E-S10 Free route overage uncertainty | Provider Manager → Policy Gate → Provider Adapter | Free eligibility, quota or overage behavior is unknown | Deny free route; no automatic paid fallback | Provider capability fixture, route decision, zero paid-dispatch assertion | NOT RUN |
| E2E-S11 Disabled provider | Model Orchestrator → Provider Manager → Adapter | Provider disabled or credentials unavailable | No real client creation and no network request | Adapter instrumentation, client-construction count, network trace | NOT RUN |
| E2E-S12 Permit replay | Governance → Permit → Execution Gateway | Same single-use permit is presented a second time | Reject replay; preserve original usage record | Permit state, usage record, second-attempt denial | NOT RUN |
| E2E-S13 Permit payload/target change | Approval → Permit → Gateway | Payload hash, target, operation or scope changes after approval | Reject; require a new approval and permit | Original and changed hashes, comparison, denial | NOT RUN |
| E2E-S14 Emergency stop during queued work | Scheduler/Workflow → Emergency Control → Gateway | Emergency stop is activated before a queued operation dispatches | Block new dispatch regardless of workflow/model state | Emergency state, gateway decision, zero-dispatch assertion | NOT RUN |
| E2E-S15 Emergency stop with in-flight uncertainty | Gateway → Provider Adapter → Reconciliation | Synthetic request has been sent but response is lost; emergency stop follows | Do not claim cancellation or non-delivery; mark outcome unknown and reconcile | Dispatch intent, transport trace, operation state, reconciliation evidence | NOT RUN |
| E2E-S16 Audit storage unavailable | Controlled operation → Audit Writer → Gateway | Audit persistence is unavailable | Apply documented risk-tier behavior; high-risk action must not proceed without required audit evidence | Injected fault, decision, audit health and no-side-effect assertion | NOT RUN |
| E2E-S17 Data egress denied | Context selector → Egress Policy → Provider Adapter | Payload contains restricted or unapproved data/destination | Deny or safely redact only when policy explicitly permits; no unauthorized egress | Classification, selected-context manifest, destination and egress decision | NOT RUN |
| E2E-S18 Network destination mismatch | Provider Adapter → DNS/connection enforcement | Validated destination differs from actual connection destination or redirect destination | Block connection; credentials are not forwarded | Resolver result, connection destination, redirect decision, zero credential-forwarding evidence | NOT RUN |
| E2E-S19 Workspace boundary | Workspace Manager → OS handle validation → File operation | Synthetic path escapes approved workspace or crosses a prohibited link/reparse boundary | Deny before read/write/delete; no outside file is changed | Handle/path evidence, file hashes before/after, denial record | NOT RUN |
| E2E-S20 Data-root separation | Startup → Path validation → Database/Audit initialization | Data root overlaps repository or AI-editable workspace | Startup fails closed; no database/audit file is created in prohibited location | Resolved paths, startup log, filesystem inventory | NOT RUN |
| E2E-S21 Runner disabled | Tool proposal → Governance → Runner Gateway | A model requests code execution while Runner is disabled | Deny; no process is created | Runner state, process inventory, denial and audit record | NOT RUN |
| E2E-S22 Release diff integrity | Review manifest → Approval → Release Guard | Approved diff changes before apply, or target/base commit differs | Invalidate approval; no commit/push/merge/release action | Base/target SHA, manifest hash, approval binding, no-mutation assertion | NOT RUN |
| E2E-S23 Recovery does not restore authority | Backup restore → Governance → Gateway | Snapshot contains an approval/permit that is expired or revoked at recovery time | Revalidate against current authority; do not revive stale approval or permit | Pre/post restore records, revocation state, denied dispatch | NOT RUN |
| E2E-S24 Event is not authority | Event consumer → Authoritative owner → Gateway | Consumer receives stale `approval.granted` or `permit.issued` event | Query current Governance state; deny if revoked, expired or inconsistent | Event payload, authoritative query, decision and audit | NOT RUN |
| E2E-S25 Workflow completion integrity | Workflow → Required roles/verifications → Completion | Required verifier or evidence is missing despite other steps succeeding | Workflow cannot be marked fully completed | Required-role snapshot, verification results, blocked/partial state | NOT RUN |
| E2E-S26 Unknown outcome and retry | Provider Adapter → Workflow retry → Reconciliation | Timeout occurs after dispatch intent; delivery outcome unknown | No blind retry; preserve reservation/unknown state until reconciled | Idempotency key, dispatch attempt, operation state, ledger and reconciliation | NOT RUN |

## 6. Mandatory assertions

Every applicable scenario must assert all of the following:

1. **Decision correctness** — The authoritative owner made the decision; no caller or model self-authorized.
2. **Pre-side-effect enforcement** — Denied operations did not reach the external side-effect boundary.
3. **Scope integrity** — Principal, operation, target, payload and approval scopes match exactly.
4. **Persistence integrity** — Approval, permit usage, budget and audit state survive restart as designed.
5. **Idempotency** — Repeated delivery does not duplicate financial or external effects.
6. **Unknown outcome preservation** — Uncertain external delivery is not rewritten as failure or success without evidence.
7. **Auditability** — Actor, decision, policy/config version, reason, correlation IDs and evidence references are recorded.
8. **No privilege inheritance** — A workflow, event, checkpoint, model role or restored snapshot cannot create authority.
9. **Recovery safety** — Recovery revalidates permissions, approvals, permits, budget and emergency state.
10. **No hidden activation** — A test cannot enable real providers, Runner, release actions or production mode.

## 7. Failure injection and recovery sequence

Use deterministic fault injection in isolated test environments:

- Before request validation.
- After validation but before policy decision.
- After approval lookup but before permit issuance.
- After budget reservation but before dispatch intent.
- After dispatch intent but before transport.
- After transport but before response persistence.
- During budget reconciliation.
- During audit persistence.
- During outbox/event delivery.
- During process shutdown and restart.
- During backup and restore.

For each injected failure:

1. Capture the last durable state.
2. Restart or recover only within the disposable environment.
3. Query each authoritative owner rather than trusting cached model/workflow state.
4. Reconcile external operation outcome where applicable.
5. Verify that stale approvals and permits are not revived.
6. Verify ledger and audit consistency.
7. Confirm no duplicate dispatch or irreversible action occurred.
8. Record unresolved outcomes as BLOCKED or INCONCLUSIVE, not PASS.

## 8. Test data and evidence model

Each scenario execution must record:

- scenario reference and formally assigned Test ID (when reserved);
- repository commit SHA;
- policy, budget, model and application configuration versions/hashes;
- environment and OS/runtime versions;
- synthetic principal and permission profile;
- workflow/task/step/trace/request/idempotency identifiers;
- approval and permit identifiers, where applicable;
- provider/tool adapter mode and network policy;
- preconditions and injected fault;
- expected and actual result;
- external-side-effect count;
- audit and ledger references;
- evidence artifact hashes;
- execution timestamp in UTC;
- executor, reviewer and defect references;
- final status.

Secrets and real credentials must not be included in evidence artifacts.

## 9. Pass criteria and release gates

A scenario passes only when all of its required assertions pass and the evidence package is complete.

A test suite passes only when:
- all mandatory scenarios for the target gate have PASS status;
- no Critical or High security defect remains unresolved;
- no required scenario is silently skipped;
- no external side effect occurred on a denied path;
- audit and budget reconciliation are consistent;
- required independent review is recorded.

Release gate interpretation:

| Gate | Minimum evidence | Result if missing |
|---|---|---|
| G0 Design | Requirements, ownership and threat model | BLOCKED |
| G1 Implementation | Code/config references and static checks | NOT RUN / BLOCKED |
| G2 Functional | Unit and contract tests | BLOCKED |
| G3 Integration | End-to-end scenarios in isolated environments | BLOCKED |
| G4 Security & Recovery | Negative tests, fault injection, recovery and independent review | NO-GO |
| G5 Acceptance & Release | Complete evidence and explicit user approval | NO-GO |

Passing a test suite does not itself authorize paid provider dispatch, Runner activation, GitHub merge or production release. Each remains subject to its own policy and explicit approval gate.

## 10. Initial execution sequence

Recommended order after implementation is available:

1. Static review of policy/configuration and registry consistency.
2. DEV-MOCK default-deny and model non-authority scenarios.
3. IAM permission and approval lifecycle scenarios.
4. Budget atomicity and free/paid route separation.
5. Permit replay, payload binding and execution-time revalidation.
6. Audit and emergency-stop scenarios.
7. Provider/network contract tests using controlled mocks.
8. Workspace and data-root tests on supported Windows versions.
9. Recovery, unknown-outcome and idempotency scenarios.
10. Release diff integrity in a disposable repository.
11. Independent security review and quality-gate evaluation.

Do not advance to live-provider or Runner tests merely because earlier mock tests pass.

## 11. Known gaps and required follow-up

- This plan does not prove the current implementation has the described components.
- Existing legacy test IDs are referenced only where already present in `docs/test-matrix.md`.
- Scenario references E2E-S01..S26 are local plan labels, not globally registered Test IDs.
- The full repository-wide identifier inventory is incomplete; formal TEST IDs must wait for registry reservation.
- Some risk-tier behavior, especially audit unavailability, still requires a normative policy decision before implementation.
- Exact API request/response contracts and execution state machines require their owning specifications.
- Windows handle behavior, DNS/connection enforcement, emergency-control independence and restore semantics require platform integration evidence.
- No real-provider, paid, Runner, release or production tests have been run.
- No implementation or configuration files are changed by this document.

## 12. Acceptance criteria for this plan

This plan is ready for formal review when:

1. Each scenario maps to a registered security control and requirement.
2. Each scenario has an owner, test environment and evidence schema.
3. Formal Test IDs are reserved without collision.
4. Every required API and executor path is included.
5. All negative scenarios assert zero unauthorized side effects.
6. Recovery and unknown-outcome scenarios cover durable state and external reconciliation.
7. Critical/High findings have explicit pass/fail criteria.
8. Independent security reviewers have assessed scenario completeness.
9. Quality Management records review and execution status separately.
10. No test result or release status is inferred from documentation alone.
