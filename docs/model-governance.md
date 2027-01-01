# AIMC Model Governance

> Governance baseline: aligned to the repository's current role map (models config 1.2.2).
> Implementation: NOT IMPLEMENTED unless separately evidenced.
> Provider activation: NOT VERIFIED. Production: NO-GO.

## 1. Authority and decision rights

The Human Owner retains final authority for consequential decisions and approvals.
GPT/Planner integrates the task plan and independent model inputs into a recommendation; it does not gain authority to approve paid dispatch, grant system permissions, or override policy.

The security policy and persistent, scoped human approvals govern execution. Model outputs are untrusted data and cannot authorize actions or modify governance rules.

## 2. Fixed five-model collaboration roles

| Role | Provider | Responsibility |
|---|---|---|
| Planner | GPT / OpenAI | Plan tasks, coordinate work, and provide the integrated decision recommendation |
| Researcher | Gemini / Google | Gather external information and evidence |
| Builder | Claude / Anthropic | Implement explicitly authorized changes |
| Reviewer | Grok / xAI | Independently review design, changes, and evidence |
| Verifier | DeepSeek | Perform independent verification when required and available |

These are canonical collaboration roles, not proof that a provider is activated, connected, free, or production-ready. The provider slots in `config/models.yaml` remain disabled and unverified until runtime evidence is recorded.

## 3. Per-task required roles

The exact role requirements for an individual task come only from `task.required_roles`. The fixed role map does not mean every task must invoke all five models.

- Record the required-role set with the task execution record.
- Every required role must return a valid, persisted result for the same task and attempt.
- Missing, unavailable, failed, malformed, pending, or inconclusive required results do not satisfy completion.
- No role may be silently skipped, downgraded, or substituted.
- A Planner summary or model consensus cannot replace an independently required Verifier result.
- If a required role is unavailable, preserve the task as blocked, incomplete, or unverified.

The repository architecture and test matrix define the detailed completion predicate and evidence requirements.

## 4. Muse — on-demand External Strategy Advisor

Muse is an optional, on-demand External Strategy Advisor. It is not a sixth fixed execution role and is not part of the five-model required-role map.

Muse:
- may provide strategic input when a task explicitly requests it;
- cannot satisfy the Reviewer or Verifier role;
- cannot replace DeepSeek when L3 verification is required;
- cannot authorize dispatch, paid usage, code changes, or releases;
- must not be automatically activated or substituted.

Any future integration requires separate verification of official availability, account/region eligibility, pricing/free tier, technical contract, credential handling, connection/capability, budget integration, and explicit approval. Until all applicable checks pass, Muse remains a candidate and is not an active provider.

## 5. Verification tiers

Verification effort is tiered to conserve limited independent-verifier capacity while preserving acceptance requirements:

### L1 — Local automated tests
Frequent deterministic unit, integration, regression, schema, and negative tests. Record exact commands, environment, commit, results, and evidence. L1 does not replace independent review or a required L3 verification.

### L2 — Grok Reviewer
Periodic independent review of architecture, implementation diffs, threat models, test coverage, and acceptance evidence. Record findings and dispositions. L2 does not impersonate DeepSeek.

### L3 — DeepSeek Verifier
Reserve for high-risk changes, especially identity/delegation, permissions, state machines, security controls, release integrity, and release candidates when DeepSeek quota is available.

When DeepSeek quota is exhausted or the provider is unavailable, record `QUOTA_EXHAUSTED` or an equivalent blocked/pending state. Do not substitute another model and do not mark a required L3 gate complete.

## 6. Governance change control

Changes to role ownership, required-role semantics, substitution rules, or verification tiers require:
1. a documented proposal and rationale;
2. consistency review against `config/models.yaml`, `config/policy.yaml`, `docs/architecture.md`, and `docs/test-matrix.md`;
3. an explicit Human Owner decision;
4. versioned documentation and corresponding tests before implementation claims are made.

A documentation update alone does not implement runtime enforcement.
