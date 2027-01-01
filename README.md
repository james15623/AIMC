# AIMC — AI Multi-Model Control Center

AIMC is a policy-governed, auditable framework for coordinating AI model providers through explicit task roles, verification requirements, budget controls, and human approval gates.

> **Project status:** This repository contains design specifications and supporting utilities. A written requirement is not proof that its runtime control exists or has passed testing. Production remains **NO-GO** until applicable implementation, verification, security, and approval gates have recorded evidence.

## Project principles

- Default deny and fail closed.
- The Human Owner retains final decision and approval authority.
- Required task roles and acceptance criteria must be explicit and auditable.
- Model outputs, files, and external content are untrusted; they cannot authorize actions or override policy.
- Free-first is a selection preference, not proof of free usage. Unknown pricing, quota, or overage behavior is not free.
- Free quota exhaustion must never silently fall back to a billable route.
- No automatic commit, push, merge, desktop action, or production release.
- Mock-mode success does not prove real-provider or Windows integration behavior.

## Fixed model collaboration roles

| Role | Provider | Responsibility |
|---|---|---|
| Planner | GPT / OpenAI | Plan work and provide the integrated decision recommendation |
| Researcher | Gemini / Google | Research and gather supporting evidence |
| Builder | Claude / Anthropic | Implement approved changes |
| Reviewer | Grok / xAI | Independent review |
| Verifier | DeepSeek | Independent verification when explicitly required and available |

**Muse** is an on-demand External Strategy Advisor. It is not a sixth fixed execution role, cannot satisfy a Verifier requirement, and is not a DeepSeek fallback.

The fixed role map does not require every task to invoke all five models. The task's `required_roles` is authoritative for per-task role requirements. A missing required role or verification result must remain blocked, incomplete, or unverified; it must not be silently substituted.

## Cost and verification policy

The current operating direction is to develop and validate AIMC using free resources only: no additional model-credit purchases and no Adaption integration for the current phase. Provider free eligibility, quota, and overage behavior still require evidence before real dispatch can be considered safe.

Verification is tiered to conserve limited independent-verifier capacity without weakening acceptance gates:

- **L1 — Local automated tests:** frequent deterministic checks and regression coverage.
- **L2 — Grok Reviewer:** periodic independent review of changes, design, and evidence.
- **L3 — DeepSeek Verifier:** reserved for high-risk changes, identity/permission/state-machine/security controls, and release candidates when quota is available.

If DeepSeek quota is exhausted, record verification as pending (for example, `QUOTA_EXHAUSTED`). Another model must not impersonate DeepSeek or convert a required L3 verification into a pass.

## Current development status

### Core AIMC specifications

The repository contains architecture, security/release, policy, budget, model-role, test-matrix, and traceability specifications. Read each document's status header. Their presence does not mean the controls are implemented or tested.

### Desktop Bridge

- **Phase 1A — Local Mock Reliability & Security Remediation:** initial Local Mock work and baseline tests were reported, but subsequent review identified defects requiring remediation and regression evidence. Phase 1A is **not accepted** until the required fixes, negative tests, state-machine and required-role matrices, rate limiting, audit logging, reproducible reporting, and independent review/verification are complete.
- **Phase 1B — Windows Real-Environment Validation:** Muse prepared a test plan. It has **not been executed**. It is gated on Phase 1A acceptance and explicit Human Owner approval.
- **Phase 2 — Controlled Desktop Integration:** not yet approved.
- **Phase 3 — Remote Connectivity:** not yet approved.

See [Desktop Bridge phase status](docs/desktop-bridge/phase-status.md), [model governance](docs/model-governance.md), [execution and cost policy](docs/execution-policy.md), and [configuration consistency review](docs/config-consistency-review.md).

## Repository map

| Path | Purpose |
|---|---|
| `config/models.yaml` | Provider slots, canonical roles, activation and routing constraints |
| `config/policy.yaml` | Canonical policy and dispatch authorization rules |
| `config/budgets.yaml` | Budget, reservation, and reconciliation requirements |
| `config/env.example` | Example environment configuration; no production secrets |
| `docs/architecture.md` | Architecture and state-machine requirements |
| `docs/security-and-release.md` | Security controls and release gates |
| `docs/model-governance.md` | Canonical collaboration roles, Muse boundaries, and L1/L2/L3 verification tiers |
| `docs/config-consistency-review.md` | Static cross-file version, policy, budget, and readiness review |
| `docs/free-only-enforcement-design.md` | Proposed runtime guard enforcing the current FREE-ONLY operating directive |
| `docs/identifier-validator-static-review-2027-01-02.md` | Static source review, test inventory, dependency reproducibility, and execution limitations |
| `docs/execution-policy.md` | Current FREE-ONLY operating directive and cost/approval boundaries |
| `docs/test-matrix.md` | Test scenarios and acceptance evidence requirements |
| `docs/registry/` | Specification registry, traceability, identifier governance, and security mapping |
| `docs/desktop-bridge/` | Desktop Bridge phase tracking and validation records |
| `tools/` | Identifier inventory and validation utilities |
| `tests/` | Tests for identifier validation utilities |

## Development and acceptance workflow

1. Review the branch, commit, working changes, and relevant specifications before editing.
2. Make changes on a dedicated branch; do not directly modify `main`.
3. Keep design status, implementation status, test execution status, and release status distinct.
4. Run tests relevant to changed files and preserve actual commands, results, environment, and commit identity.
5. Obtain independent review and any required verification.
6. Submit a pull request for review. Merge, paid dispatch, desktop access, and release actions require separate explicit approval.

## Important limitations

These design documents are not a security certification. Unit or Mock tests do not prove Windows handle-level safety, real-provider contract behavior, production readiness, or safe desktop control. Such claims require corresponding environment-specific tests and recorded evidence.

## Version references

The repository contains independently versioned specifications. Consult each document's status header and the traceability registry rather than assuming the branch name is the complete project version. Update status claims only when supported by reproducible evidence.
