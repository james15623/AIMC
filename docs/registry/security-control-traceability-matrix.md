# AIMC Security Control Traceability Matrix v0.1

> Status: DRAFT  
> Baseline: `docs/aimc-v1.2.2-role-sync` at `1fe677832fd477121723056c11eb404876116d94`  
> Policy authority: `config/policy.yaml`  
> Implementation: NOT IMPLEMENTED / NOT VERIFIED  
> Tests: NOT EXECUTED  
> Independent security review: NOT COMPLETED  
> Release: NO-GO for paid dispatch, Runner, Release Apply, merge and production

## 1. Purpose

This matrix connects AIMC security requirements to their authoritative policy source, owning component, enforcement boundary, API or operation surface, test coverage and required evidence.

It is a traceability document, not a second policy engine. It must not duplicate or override the canonical policy in `config/policy.yaml`.

A control is not considered implemented merely because:
- a requirement appears in documentation;
- a model agrees that the design is safe;
- an API route or test ID is proposed;
- a configuration flag exists;
- a unit test passes without the required integration evidence.

## 2. Authority and ownership baseline

| Security concern | Authoritative owner | Supporting components | Boundary rule |
|---|---|---|---|
| Security policy and dispatch decision | Policy Gate, defined canonically by `config/policy.yaml` | Governance Engine | No parallel policy authority |
| Principal, role and permission | IAM | API Gateway, Tool Registry | Tool metadata and model role are not permission |
| Approval and execution permit | Governance | IAM, Budget Manager, Execution Gateway | Approval is not a permit; permit is not execution success |
| Budget reservation and ledger | Budget Manager | Policy Gate, Provider Adapter | Unknown cost is not zero |
| Provider registry and health | Provider Manager | Model Orchestrator, Provider Adapter | Provider enabled state is not approval |
| Model assignment and routing | Model Orchestrator | Workflow Engine | Model output is untrusted |
| Tool metadata and version | Tool Registry | IAM, Governance | Registry cannot grant permission |
| Controlled dispatch entry | Execution Gateway | Governance, Budget Manager | Revalidate current policy, approval and permit |
| Local code/system execution | Runner | Workspace Manager, Execution Gateway | Runner remains disabled until separate gates pass |
| Workspace boundary | Workspace Manager | OS-level handle enforcement | Path-string checks alone are insufficient |
| Audit record | Audit Writer | All controlled components | Audit record is not mutable telemetry |
| Test registry and quality gate | Quality Management | Test Engine, Evidence Manager | NOT_RUN is not PASS |
| Emergency control | Central Emergency Control | Governance, Execution Gateway, Scheduler | Stop new actions independently of ordinary workflow |

The ownership model follows the Master Specification Registry. Where a proposed component is not yet implemented, the table describes the intended design boundary only.

## 3. Security traceability matrix

Status meanings:
- **SOURCE**: requirement is present in a repository source.
- **DESIGN**: owning component or enforcement path is proposed in architecture.
- **TEST-ID**: a related test case exists in the current test matrix.
- **GAP**: explicit test, implementation or evidence is missing.
- All existing test cases remain NOT RUN unless execution evidence is recorded.

| Control ID (proposed) | Security requirement | Canonical source | Owner / enforcement point | Related existing test IDs | Required evidence / current gap |
|---|---|---|---|---|---|
| SEC-GOV-001 | Default deny; missing or conflicting security configuration denies | `config/policy.yaml` `policy`, `configuration` | Policy Gate | CFG-010, CFG-011 | Startup/config integration evidence; NOT RUN |
| SEC-GOV-002 | Model output, tool result or external content cannot authorize an operation | `config/policy.yaml` `data_egress.untrusted_content`; `docs/security-and-release.md` §5 | Governance + Execution Gateway | EGR-002, EGR-003, EGR-006, EGR-007 | Explicit negative test: GPT recommendation or model-generated tool call alone must be denied; test ID reservation pending |
| SEC-GOV-003 | Approval is persistent, scoped, unexpired and unrevoked | `config/policy.yaml` `dispatch_gate.approval_contract` | Governance | REL-009, REL-012, REL-013 | Approval lifecycle and scope-binding integration evidence; NOT RUN |
| SEC-GOV-004 | Approval, permit, execution success and workflow completion remain distinct | `docs/registry/specification-conflict-audit.md` SCA-005; master registry §4 | Governance + Execution Gateway + Workflow Engine | DB-004, DB-010 | State-machine contract tests and invalid-transition evidence; coverage incomplete |
| SEC-IAM-001 | Admin/API access requires authentication; authentication is not authorization | `config/policy.yaml` `authentication`; `docs/security-and-release.md` §3 | IAM + API Gateway | API-001, API-002, API-009 | Principal/scope enforcement evidence; NOT RUN |
| SEC-IAM-002 | Model role is separate from system permission; least privilege applies to users, models, agents, tools and runners | Master registry §5; proposed IAM architecture | IAM | EGR-003, GIT-006, RUN-001 | Role/permission matrix tests missing from current test matrix; reserve IDs after inventory |
| SEC-DATA-001 | Outbound data is denied by default; only minimum necessary approved context may leave | `config/policy.yaml` `data_egress`; `docs/security-and-release.md` §5 | Policy Gate + Provider Adapter | EGR-001, EGR-004, EGR-005 | Egress decision and destination audit evidence; NOT RUN |
| SEC-DATA-002 | Secrets, credentials and sensitive payloads must not reach model context, logs or unapproved destinations | `config/policy.yaml` `secrets`, `data_egress`, `logging` | Secret Store + Workspace Manager + Provider Adapter | EGR-001, EGR-007, API-010, DOC-010 | Secret redaction and negative egress tests; NOT RUN |
| SEC-NET-001 | Provider traffic uses approved HTTPS destinations; DNS/IP, proxy and redirects are validated and enforced | `config/policy.yaml` `network.outbound` | Provider Adapter / network enforcement | PRV-014, PRV-015, API-012, API-013, API-014 | Actual connection destination must match validated destination; Windows/network integration evidence absent |
| SEC-BUD-001 | Paid dispatch requires verified pricing, valid hard caps, committed reservation and valid user approval | `config/policy.yaml` `dispatch_gate.paid_provider_dispatch` | Policy Gate + Budget Manager | BUD-001–BUD-024, BUD-029, CFG-004 | Atomic reservation, deny-before-network and reconciliation evidence; NOT RUN |
| SEC-BUD-002 | Free route must be independently verified; quota exhaustion or uncertain overage must never fall back to paid | `config/policy.yaml` `dispatch_gate.verified_free_provider_dispatch` | Policy Gate + Provider Manager | BUD-024–BUD-028, DOC-008, DOC-017 | Free eligibility/quota/overage proof and no-paid-fallback evidence; NOT RUN |
| SEC-PRV-001 | Disabled providers create no real client and make no network request | `config/models.yaml`; `config/policy.yaml` dispatch gate | Provider Manager + Provider Adapter | PRV-001–PRV-006, CFG-001–CFG-003 | Instrumented no-client/no-network test; NOT RUN |
| SEC-PRV-002 | Unknown provider outcome, usage or cost is preserved; no blind retry or premature reservation release | `config/policy.yaml` budget contract; `docs/test-matrix.md` §§3–4 | Provider Adapter + Budget Manager + Reconciliation | BUD-004–BUD-008, BUD-021–BUD-023, PRV-008–PRV-013, DB-008, DB-010 | Fault-injection and reconciliation evidence; NOT RUN |
| SEC-WS-001 | Workspace operations remain within a verified boundary; reject unsafe links, reparse points and path ambiguities | `config/policy.yaml` `workspace`; `docs/security-and-release.md` §6 | Workspace Manager + Windows handle enforcement | WIN-001–WIN-020 | Supported-Windows handle-level integration tests; NOT RUN; writes remain disabled |
| SEC-DATA-003 | Database, audit, credentials and runtime artifacts remain outside editable workspace and Git repository | `config/policy.yaml` `application_data`; `docs/security-and-release.md` §7 | Startup validation + Database Manager | WIN-014, WIN-019, WIN-020, DOC-011 | Resolved path and filesystem evidence; NOT RUN |
| SEC-RUN-001 | Runner remains disabled unless executable, environment, process lifecycle and security gates are proven | `config/policy.yaml` `runner`; `docs/security-and-release.md` §8 | Runner + Execution Gateway | RUN-001–RUN-010 | Process containment and negative tests; NOT RUN; Runner remains NO-GO |
| SEC-REL-001 | Change approval binds exact base commit, manifest, diff, operation and target scope; any change invalidates approval | `config/policy.yaml` `release_guard`; `docs/security-and-release.md` §§9–11 | Release Guard + Governance | REL-001–REL-020 | Reproducible manifest, nonce, integrity and recovery evidence; NOT RUN |
| SEC-GIT-001 | Commit, push, PR, merge and release each require their own scoped user authorization | `config/policy.yaml` `approvals`, `github`, `automation` | Governance + GitHub adapter | GIT-001–GIT-011 | Negative tests for each action and exact diff binding; NOT RUN |
| SEC-AUD-001 | Controlled decisions and denials produce attributable, tamper-evident audit records without secrets | `config/policy.yaml` `logging`; `docs/security-and-release.md` §13 | Audit Writer | API-010, EGR-001, GIT-003, REL-014 | Audit integrity, denial reason, actor, approval and hash evidence; current coverage incomplete |
| SEC-EMG-001 | Emergency stop can prevent new controlled side effects without depending on model or workflow cooperation | Master registry M18; proposed Emergency Control architecture | Central Emergency Control + Execution Gateway | No dedicated confirmed test IDs in current matrix | Independent control-plane, in-flight operation and recovery tests must be added after ID inventory |
| SEC-QLT-001 | No security capability is activated on documentation or model review alone; required tests and evidence must pass | `docs/security-and-release.md` §14–15; `docs/test-matrix.md` §§1,16 | Quality Management + user approval gate | DOC-001–DOC-018 and all domain tests | Evidence completeness and release-gate evaluation; NOT RUN |

### 3.1 Test identifier interpretation

The current `docs/test-matrix.md` uses legacy IDs such as `API-001`, `BUD-001` and `WIN-001` for test cases. They are test-case identifiers in that file, not API endpoints.

The Global ID & Legacy Mapping Registry proposes a future `TEST-<DOMAIN>-NNN` namespace. No test ID migration has been executed. Until a separately approved migration, references in this matrix use the exact legacy IDs present in the current test matrix.

A range in the matrix means only the related test cases in the source file; it does not imply that every requirement in the security control has complete coverage.

## 4. Mandatory controlled-operation chain

Every controlled operation must pass the following distinct stages:

1. **Request proposal** — User, workflow or model proposes an operation. A model-generated proposal is untrusted input.
2. **Contract validation** — Validate operation name, schema, target, payload and idempotency semantics.
3. **Identity validation** — IAM verifies the principal and its baseline permission.
4. **Policy decision** — The canonical Policy Gate evaluates current policy and context. Default is deny.
5. **Approval** — Governance obtains a real user decision when required. Approval is bound to the exact operation, target, scope, payload/diff hash and expiry.
6. **Budget reservation** — Budget Manager commits the required reservation before a paid dispatch.
7. **Permit issuance** — Governance issues a scoped, expiring and revocable permit after all prerequisites pass.
8. **Execution validation** — Execution Gateway revalidates emergency state, policy, permit, target and payload immediately before dispatch.
9. **Trusted execution** — The appropriate executor performs only the permitted operation: Provider Adapter, Tool Adapter or Runner. These executors are not interchangeable.
10. **Reconciliation** — Record confirmed success/failure or preserve `outcome_unknown`; never infer non-delivery from a timeout.
11. **Audit and telemetry** — Audit Writer records authoritative security evidence; Observability records operational events separately.
12. **Workflow result** — Workflow Engine updates task/workflow state only from authoritative execution and verification evidence.

No stage may infer that a later stage succeeded because an earlier stage succeeded. In particular:

- user approval does not prove execution;
- permit issuance does not prove dispatch;
- provider response does not prove business goal achievement;
- audit event does not authorize a new action;
- event notification does not replace querying the authoritative owner;
- checkpoint recovery does not restore expired or revoked approval/permit.

## 5. Separation-of-duties matrix

| Actor/component | May propose | May review/verify | May authorize | May execute |
|---|---:|---:|---:|---:|
| GPT Planner | Yes | Integrates evidence | No | No privileged execution |
| Gemini Researcher | Yes | Research evidence | No | No privileged execution |
| Claude Builder | Yes | Code/build output | No | No privileged execution |
| Grok Reviewer | Yes | Independent review | No | No privileged execution |
| DeepSeek Verifier | Yes | Independent verification | No | No privileged execution |
| Muse External Strategy Advisor | Yes | Strategy advice | No | No privileged execution |
| User | Yes | May inspect evidence | Yes, through trusted approval interface | Only via separately authorized user action |
| IAM | No business approval | Identity/permission validation | No policy override | No |
| Governance / Policy Gate | No model authority | Policy evaluation | Issues policy decision and scoped permit; does not impersonate user | No |
| Budget Manager | No | Cost/ledger reconciliation | No user approval | No provider dispatch |
| Execution Gateway | No | Revalidates permit and scope | No | Routes to appropriate trusted executor |
| Provider Adapter / Tool Adapter / Runner | No | Validates executor contract | No | Only within validated scope |
| Audit Writer | No | Records evidence | No | No |
| Observability | No | Operational analysis | No | No |

The user approval interface must be separate from model-generated content and must clearly display the exact action and scope. A model cannot approve on behalf of the user.

## 6. Security control lifecycle

Each security control must carry:

- `control_id`
- `title` and `requirement`
- `risk_level`
- `policy_source`
- `owner_module`
- `enforcement_point`
- `related_api_ids` (if defined)
- `related_test_ids`
- `implementation_reference`
- `evidence_references`
- `status`
- `last_reviewed_at`
- `reviewer`
- `exceptions` (must be explicit, scoped and approved)

Allowed statuses:

| Status | Meaning |
|---|---|
| DRAFT | Proposed control, not approved |
| APPROVED_DESIGN | Design approved; implementation not implied |
| IMPLEMENTED_UNVERIFIED | Code/config exists; required evidence incomplete |
| TESTED | Required tests passed in the declared environment |
| INDEPENDENTLY_REVIEWED | Independent review completed with recorded evidence |
| ACCEPTED | All required acceptance criteria met |
| DEFERRED | Explicitly deferred with owner and risk acceptance |
| REJECTED | Control proposal rejected |
| SUPERSEDED | Replaced by a linked control; historical record retained |

No status may be advanced without evidence. `TESTED` must name the environment and test run. `ACCEPTED` must include required independent review and user approval where applicable.

## 7. Coverage gaps requiring closure

The following gaps are visible from the current inspected files:

1. **Model-to-privilege negative test** — Add an explicit test proving GPT recommendation, model consensus, external content and model-generated tool requests cannot authorize a controlled operation.
2. **IAM role separation tests** — Prove a model role cannot grant GitHub, Runner, budget, policy or provider permissions.
3. **Permit replay and stale-state tests** — Prove permit scope, payload, target, expiry, revocation and single-use semantics are enforced at execution time.
4. **Emergency control tests** — Prove new dispatch is blocked independently of workflow/model health and that in-flight external outcomes remain reconcilable.
5. **Audit failure policy tests** — Define and verify behavior by risk class when audit storage is unavailable.
6. **API authorization coverage** — Existing API authentication tests do not by themselves prove per-resource authorization for every endpoint.
7. **End-to-end egress evidence** — Prove the exact selected context, destination, filtering and approval scope at the actual outbound boundary.
8. **Windows handle enforcement** — Path and unit tests are insufficient; supported-Windows integration evidence is mandatory before writes.
9. **Release approval integrity** — Prove that the exact reviewed diff is the one applied, with nonce replay protection and recovery.
10. **Registry-wide identifier coverage** — Reserve canonical control and new test IDs only after the repository-wide ID inventory is complete.

All proposed additional test IDs remain unassigned pending the Global ID Registry's full inventory and ID reservation process.

## 8. Required evidence package

For each tested control, retain:

- repository commit SHA and exact file/config versions;
- test ID and test-run ID;
- environment and platform version;
- execution timestamp in UTC;
- executor identity and reviewer;
- preconditions and test data classification;
- expected and actual result;
- logs/artifacts with secret redaction;
- artifact hash and immutable evidence reference;
- linked defect or exception;
- final status: PASS, FAIL, BLOCKED, NOT_RUN or INCONCLUSIVE.

A documentation inspection or model review must never be represented as a security integration test.

## 9. Change control

- `config/policy.yaml` remains the canonical policy authority.
- This matrix does not modify policy, budget, provider, environment, application code or test source files.
- Any normative policy change must be proposed against the canonical policy and reviewed separately.
- Any change to role permissions, required verification, approval requirements, data egress or budget ceilings requires a separate explicit approval.
- Any change to the exact diff after approval invalidates the approval.
- Legacy IDs remain unchanged until a separately approved migration is completed.
- Model reviews may identify defects but cannot approve security exceptions or release.

## 10. Current disposition

- This is a traceability draft based on the inspected repository files and the current design ownership model.
- Existing policy sections and test IDs are mapped where their source was verified.
- Proposed control IDs are not yet globally registered or independently reviewed.
- Some design components (IAM, Governance, Execution Gateway, Central Emergency Control and Quality Management) are architecture targets, not evidence of implemented enforcement.
- Related tests are NOT RUN; mapping a test ID does not imply that the control has passed.
- No implementation, policy or test files were changed.
- Paid provider dispatch, Runner, Release Apply, merge and production remain NO-GO.

## 11. Acceptance criteria

This matrix may be promoted beyond DRAFT only when:

1. All security controls have globally registered IDs.
2. Every control maps to one authoritative policy source and one owning authority.
3. Every controlled API/operation has an explicit IAM, Governance, approval, budget, permit and executor decision path as applicable.
4. Every Critical/High control has negative and positive tests with recorded evidence.
5. Required Windows, network, recovery and release integration tests are executed in their declared environments.
6. No model output can grant permission, approve an operation or bypass the Policy Gate.
7. Audit, budget and emergency failure behavior is explicit and tested.
8. Independent security review findings are closed or formally dispositioned.
9. Quality Management records the gate result.
10. The user separately approves any activation or release.
