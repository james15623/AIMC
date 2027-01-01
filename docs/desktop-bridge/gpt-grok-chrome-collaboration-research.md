# GPT–Grok Bot Collaboration via Windows Chrome — Feasibility Note

> Record date: 2027-01-02  
> Status: **RESEARCH / DESIGN ONLY**  
> Implementation: **NOT APPROVED / NOT STARTED**  
> Phase 1A: **NOT ACCEPTED**  
> Phase 1B: **NOT EXECUTED / NOT AUTHORIZED**  
> Cost policy: **FREE-ONLY; no API keys, paid calls, or new subscriptions**

## 1. Executive decision

A controlled GPT-to-Grok collaboration path is technically plausible, but the current ChatGPT browser connection is read-only. In this run, the available Browser host operations are limited to listing open tabs and reading tab context. There is no documented operation to write the Grok composer, activate Send, or verify a newly sent message. Therefore GPT cannot truthfully claim it can send to Grok directly today.

The recommended future design is a **narrow Chrome extension + Windows Native Messaging host + local policy-enforcing Bridge**, with an explicit task transport from the GPT/AIMC side. This is a design recommendation, not permission to implement or run it.

A second important distinction: xAI's official help describes Grok Bot as a persistent AI teammate with its own cloud computer, memory, messaging, approvals, connectors, and routines, and explicitly distinguishes it from ordinary Grok chat. The user has now explicitly confirmed that the intended target is the existing conversation **“AIMC Desktop Bridge Phase 1 Mock 審查”**. This resolves which conversation the user wants; it does not remove the need for fresh account/origin/thread binding before a future send.

## 2. Product and integration distinction

There are three different integration targets and they must not be conflated:

| Target | What it provides | Suitability |
|---|---|---|
| Grok Bot web UI | The user's selected persistent Bot/conversation and its existing context | Required target for the user's requested Bot collaboration |
| xAI Grok API | Programmatic access to Grok models through API endpoints and API credentials | Not equivalent to the user's Grok Bot identity, persistent workspace, or Bot conversation; excluded under FREE-ONLY unless separately approved |
| Ordinary Grok chat | A conversational Grok interface | Not automatically the selected Grok Bot |

Official xAI materials:
- Grok Bot product distinction: https://grok.com/help/products-and-models/what-is-grok-bot
- Grok API developer platform: https://grok.com/product/api
- xAI API documentation: https://api.x.ai/docs/

The API platform documents API-key authentication and usage-based billing. It must not be treated as a free proxy for the user's existing Grok Bot subscription. No API key should be created or used for this workstream under the current cost policy.

## 3. Current host capability audit

### 3.1 ChatGPT side

Observed in the current run:
- Browser tab inventory: available.
- Read selected tab context: available.
- Write composer: not available.
- Activate Send: not available.
- Read back a newly sent outgoing message: not available through the current Browser tool set.
- Native computer-use / Work handoff tool: not exposed in the current ChatGPT web session.
- OpenAI's official Computer Use documentation describes Windows desktop-app support, but local account/app availability has not been verified.

Consequently, the current host can inspect and prepare a handoff, but cannot complete a verified UI send. Installing a skill or reading a browser tab does not grant UI-control permissions.

### 3.2 Grok side

The open Chrome page shows the AIMC review conversation and a Grok interface. Its latest visible substantive response is the first-round **CONDITIONAL PASS** plus a second-round Diff checklist. No new message was sent in this work session.

Before a future live send, the operator must freshly verify:
1. the intended account and Grok origin;
2. that the selected conversation is the user-confirmed **“AIMC Desktop Bridge Phase 1 Mock 審查”** thread;
3. the composer is empty or any existing draft is preserved;
4. the exact message digest and the user's authorization for that message;
5. the outgoing message appears after Send and the composer state is read back.

No Bot identity or message delivery is inferred from a tab title or an old observation.

## 4. Recommended future architecture

Proposed data path:

`GPT/AIMC task intent`  
→ `authenticated task relay / local task queue`  
→ `Windows local Bridge policy gate`  
→ `Chrome extension service worker`  
→ `Grok-only content adapter`  
→ `selected Grok Bot conversation`  
→ `fresh outgoing-message readback`  
→ `local Bridge audit + result handoff`  
→ `GPT/AIMC review and synthesis`

### Component responsibilities

**A. GPT/AIMC task producer**
- Produces a bounded review task with task ID, exact target alias, message digest, expected output, expiry, and stop condition.
- Cannot grant Windows authority or widen the approved task scope.
- Must use a supported host connector/Work capability or an explicitly approved local task transport. A cloud ChatGPT page cannot be assumed to reach localhost.

**B. Local task relay**
- Delivers only authenticated, bounded task envelopes.
- Uses an allowlisted task type such as `grok.review.send_once`; rejects arbitrary commands, scripts, URLs, and caller-selected executables.
- Uses expiry, nonce/replay protection, idempotency, and an uncertainty state.
- Does not automatically retry an ambiguous send.

**C. Windows Bridge**
- Enforces owner approval, agent identity, scope, expiry, revocation, and free-only policy.
- Separates read, compose, send, and readback capabilities.
- Keeps an append-only/tamper-evident audit trail without storing credentials or plaintext tokens.
- Treats send timeout or missing readback as `UNKNOWN_OUTCOME`, not as proof of failure.

**D. Chrome extension**
- Uses Manifest V3 and a narrowly scoped host permission for the intended Grok origin only.
- Uses a service worker as the privileged coordinator.
- Uses a small content adapter only for the selected Grok conversation; it does not expose arbitrary DOM execution or arbitrary navigation.
- Validates all messages from content scripts and treats page DOM as untrusted.
- Avoids the Chrome `debugger` permission and broad access to unrelated tabs/sites.
- Requires explicit target confirmation before any send.

**E. Native Messaging host**
- Provides a local extension-to-Bridge channel using Chrome Native Messaging.
- Validates the calling extension origin against a fixed allowlist.
- Adds its own authenticated request protocol; Chrome Native Messaging itself is not a secure channel against other local processes.
- Accepts only a fixed schema and fixed operation set.

## 5. Important Chrome security constraints

Chrome's official documentation supports the technical building blocks:
- Native Messaging lets an extension communicate with a registered native application over standard input/output. The native host manifest lists allowed extension origins: https://developer.chrome.com/docs/extensions/develop/concepts/native-messaging
- Native Messaging requires the `nativeMessaging` permission and calls must originate from extension pages or the service worker, not directly from content scripts: https://developer.chrome.com/docs/extensions/develop/concepts/native-messaging
- Chrome warns that content scripts are less trusted, their inputs must be validated, and privileged actions must be narrowly scoped: https://developer.chrome.com/docs/extensions/develop/concepts/messaging
- Chrome recommends minimal permissions and careful handling of content-script data: https://developer.chrome.com/docs/extensions/develop/security-privacy/stay-secure

Design implications:
- Do not expose a localhost HTTP endpoint to arbitrary websites.
- Do not treat Host/Origin checks as process authentication.
- Do not pass credentials, tokens, or unrelated browser data into page content.
- Do not allow content-script messages to choose arbitrary URLs, commands, paths, or task types.
- Native Messaging's extension-origin allowlist is necessary but not sufficient; the host must still authenticate and authorize every request.
- Any future extension must be source-reviewed, version-pinned, and installed only after a separate implementation approval.

## 6. Critical dependency: how GPT reaches the local Windows Bridge

The Chrome extension can control a permitted Grok page only after a trusted local task reaches it. The present ChatGPT browser connector does not provide that transport.

Possible future transports, ranked:

1. **Supported ChatGPT Work / local computer-use integration** — preferred if the user's account and host expose the required computer-control and readback capabilities. This must be confirmed from actual tool availability; do not assume it exists.
2. **AIMC-owned task relay with explicit authentication** — viable as a separate architecture, but it requires a supported way for GPT/AIMC to submit tasks and a local Windows client to receive them. Any remote relay is outside the current loopback-only Phase 1B scope and needs its own threat model, approval, and gate.
3. **Manual task handoff** — safe interim fallback: GPT prepares a complete message; the user/operator pastes it into the confirmed Grok Bot conversation; the result is copied back for GPT to review. This is not direct automation, but it preserves auditability until a supported transport exists.

Do not create a public endpoint, tunnel, remote-control channel, or cloud polling service as a shortcut.

## 7. Delivery protocol requirements

A future send operation must use one sender and one delivery journal shared across any UI/CLI paths. The protocol is:

1. Read the exact task and fresh target state.
2. Confirm the selected Bot and conversation identity.
3. Prepare the complete message and compute its SHA-256 digest.
4. Check the delivery journal for an existing or uncertain operation.
5. Reserve the exact task scope, target, and digest before activating Send.
6. Read the composer and preserve unrelated drafts.
7. Send exactly once.
8. Freshly read the outgoing message and compare it with the exact intended message.
9. Mark delivered only after unambiguous readback.
10. If delivery is ambiguous, record `UNKNOWN_OUTCOME` and stop all retries until reconciled.

Evidence levels remain separate:
- draft readback ≠ sent message;
- sent message ≠ Grok acknowledgement;
- Grok acknowledgement ≠ verified review artifact;
- verified review artifact ≠ AIMC phase acceptance.

## 8. Phased plan and gates

| Step | Work | Permission/status |
|---|---|---|
| R0 | Document current host and product capabilities | Completed as research |
| R1 | Confirm exact Grok Bot identity and conversation selection procedure | Pending; read-only observation is insufficient |
| R2 | Specify extension/Native Messaging interfaces, schemas, and threat model | Documentation-only work permitted on approved branch |
| R3 | Design-only review by GPT, Grok, and required verifier | Pending; no implementation authority |
| G1 | Separate implementation proposal and explicit Human Owner approval | Not granted |
| G2 | Phase 1A remediation and formal acceptance | Pending |
| G3 | Phase 1B Windows local Mock validation | Not authorized; requires Phase 1A acceptance and separate approval |
| G4 | Any remote task relay or real UI automation | Separate design, security review, and explicit approval required |

This work does not alter the existing Desktop Bridge gates. Phase 1A remains NOT ACCEPTED; Phase 1B remains NOT EXECUTED / NOT AUTHORIZED. Phase 2 and Phase 3 remain NOT APPROVED.

## 9. Immediate next actions

1. Continue the existing Phase 1A remediation evidence workflow; do not divert its acceptance criteria.
2. Keep the five Grok review-input documents immutable.
3. Complete a documentation-only interface proposal for the Chrome adapter and Native Messaging boundary.
4. Confirm whether a supported ChatGPT Work/local computer-use surface is available before selecting the GPT-to-Windows transport.
5. Do not install an extension, run a native host, send a live Grok message, create API credentials, or activate remote polling under this research task.

## 10. Decision

**Recommended direction:** Chrome extension + Native Messaging + local policy Bridge, but only after the transport from GPT/AIMC to Windows is proven and separately approved.

**Current operational status:** READ-ONLY INSPECTION / HANDOFF PREPARATION ONLY. No live send, no implementation, no runtime test, no paid API call, and no phase-gate change.

## Sources

- xAI, “What is Grok Bot?” — https://grok.com/help/products-and-models/what-is-grok-bot
- xAI, “Grok API” — https://grok.com/product/api
- Chrome for Developers, “Native Messaging” — https://developer.chrome.com/docs/extensions/develop/concepts/native-messaging
- Chrome for Developers, “Message passing” — https://developer.chrome.com/docs/extensions/develop/concepts/messaging
- Chrome for Developers, “Stay secure” — https://developer.chrome.com/docs/extensions/develop/security-privacy/stay-secure
## Companion interface proposal

The detailed interface, capability model, task envelope, Native Messaging protocol, delivery state machine, failure handling, and proposed test catalogue are documented in [GPT–Grok Chrome Adapter — Interface and Security Proposal](gpt-grok-chrome-interface-proposal.md). This companion is design-only and does not authorize implementation or live sending.

## Companion GPT-to-Windows transport decision record

The current transport options, ChatGPT desktop capability-discovery gate, Cloud Browser limitation, fresh read-only Grok target observation, and manual-handoff fallback are documented in [GPT-to-Windows Task Transport — Options and Decision Record](gpt-windows-transport-options.md). Desktop local Computer Use remains unverified on this account and was not exercised in this work session.
