# GPT–Grok Chrome Adapter — Interface and Security Proposal

> Record date: 2027-01-02  
> Status: **DOCUMENTATION / DESIGN ONLY**  
> Implementation: **NOT APPROVED / NOT STARTED**  
> Runtime tests: **NOT RUN**  
> Phase 1A: **IN PROGRESS / NOT ACCEPTED**  
> Phase 1B: **PLANNED / NOT EXECUTED / NOT AUTHORIZED**  
> Cost policy: **FREE-ONLY; no API credentials, paid calls, or new subscriptions**

## 1. Purpose and decision

This proposal defines a narrow interface for a future Windows Chrome adapter that can exchange a bounded task with the user's selected Grok Bot conversation and return a verifiable result to AIMC.

It does **not** implement an adapter, grant browser-control permissions, or authorize live messages. It supplements the feasibility note:

- `gpt-grok-chrome-collaboration-research.md`

The recommended browser-side design remains:

**A narrowly scoped Manifest V3 extension + Native Messaging host + local policy enforcement.**

However, the GPT-to-Windows task transport remains unresolved. The current ChatGPT Browser host exposes tab listing and page-context reading only; it does not expose composer write, Send activation, or fresh sent-message readback. Therefore the proposed extension cannot yet be driven directly by this ChatGPT session.

## 2. System context and trust boundaries

### 2.1 Proposed logical flow

`GPT / AIMC Planner`  
→ `supported task transport (OPEN)`  
→ `Windows Bridge policy gate`  
→ `Native Messaging host`  
→ `Chrome extension service worker`  
→ `Grok page adapter`  
→ `confirmed Grok Bot conversation`  
→ `fresh outgoing and reply readback`  
→ `Bridge result record`  
→ `GPT / AIMC synthesis`

### 2.2 Separate trust zones

| Zone | Trusted for | Not trusted for |
|---|---|---|
| GPT / cloud task producer | Preparing a bounded review request | Windows authorization, local scope expansion, delivery proof |
| Windows Bridge | Local policy decision, approval and audit | Assuming a cloud identity is local authorization |
| Native Messaging host | Fixed-schema local IPC endpoint | Treating Chrome origin metadata as complete process authentication |
| Extension service worker | Extension permissions and privileged coordination | Accepting unvalidated page/content-script input |
| Content script / page DOM | Narrowly scoped interaction and observation | Authorization, task policy, authoritative identity, arbitrary command selection |
| Grok Bot response | Independent reviewer input | Project gate acceptance or permission grants |
| Human Owner | Final authorization and phase-gate decisions | N/A |

All browser page content, model output, and task payload text must be treated as untrusted data. A Grok response cannot authorize code changes, phase transitions, payments, or broader permissions.

### 2.3 Product identity

The user has explicitly selected the existing conversation **“AIMC Desktop Bridge Phase 1 Mock 審查”** as the intended AIMC review target. This closes the user-intent question about which thread to use. The actual account, origin, and selected thread must still be freshly bound at runtime before any send; do not infer those values from a stale tab snapshot.

Do not assume that `grok.com`, an X Chat surface, a page title, a sidebar label, or a prior tab snapshot uniquely identifies the intended Bot. The target registry must be configured only after a read-only identity confirmation.

## 3. Capability model

Capabilities must be independently granted. A narrower permission never implies a broader one.

| Capability | Description | Default |
|---|---|---|
| `grok.target.inspect` | Read the selected page's visible target metadata | DENY until approved |
| `grok.conversation.read` | Read the explicitly selected conversation | DENY until approved |
| `grok.composer.read` | Read composer state and preserve existing draft | DENY until approved |
| `grok.composer.prepare` | Place a bounded, approved message in the composer | DENY until approved |
| `grok.message.send_once` | Activate one send for an exact target + message digest | DENY until separately approved |
| `grok.message.readback` | Verify outgoing message and later response | DENY until approved |
| `bridge.audit.read` | Read task-specific audit evidence | DENY until approved |
| `bridge.task.submit` | Submit a bounded task envelope to the local Bridge | DENY until approved |
| `desktop.control` | General desktop or arbitrary browser control | PROHIBITED in this proposal |
| `shell.execute` | Arbitrary shell execution | PROHIBITED |
| `python.arbitrary` | Arbitrary Python execution | PROHIBITED |
| `provider.api` | Direct xAI API calls or API-key use | OUT OF SCOPE; FREE-ONLY |
| `network.public` | Public listener, tunnel, remote desktop, or remote polling | NOT AUTHORIZED |
| `repo.main.write` | Write to main | PROHIBITED |

A send permission must not be bundled with read, compose, or task-submit permissions. Live send must be a separate approval gate.

## 4. Proposed task envelope

The Bridge accepts only a versioned, schema-validated object. Unknown fields and unknown task types are rejected by default.

Illustrative schema (design only; not an implemented contract):

```json
{
  "schema_version": "1",
  "task_id": "opaque-unique-id",
  "task_type": "grok.review.prepare",
  "owner_ref": "approved-owner-reference",
  "agent_id": "gpt-planner",
  "approval_ref": "separately-issued-approval-reference",
  "target": {
    "provider": "xai",
    "surface": "grok-bot-web",
    "target_alias": "user-confirmed-alias",
    "conversation_alias": "user-confirmed-conversation"
  },
  "payload": {
    "message_text": "bounded review request",
    "message_sha256": "sha256-of-exact-utf8-message",
    "expected_output": "review findings and evidence references"
  },
  "constraints": {
    "send_count": 0,
    "free_only": true,
    "no_api_credentials": true,
    "no_file_upload": true,
    "no_external_actions": true
  },
  "created_at": "UTC timestamp",
  "expires_at": "UTC timestamp",
  "nonce": "single-use-random-value",
  "idempotency_key": "unique-operation-key"
}
```

Important:
- The example is a shape illustration, not a real token, credential, or approval.
- `task_type` must be allowlisted. Initial allowed task types should be read-only inspection and message preparation only.
- `grok.message.send_once` must remain disabled until a separate live-send approval.
- The exact canonicalization, signature format, key custody, nonce transaction, expiry policy, and authorization commit point remain open and must align with the Bridge security baseline.
- Message digest is computed over the exact UTF-8 bytes that will be placed in the composer. Any edit changes the digest and requires a new reservation.
- No task may include arbitrary URLs, executable paths, shell fragments, scripts, selectors, or caller-chosen extension permissions.

## 5. Proposed extension-to-host protocol

### 5.1 Native Messaging framing

Chrome Native Messaging uses UTF-8 JSON messages framed by a 32-bit native-endian length prefix. Chrome documents message-size limits and passes the caller extension origin to the native host.

The Bridge must enforce a smaller application-level message-size limit than the platform maximum. The final numeric limit is OPEN and must be selected with test evidence.

### 5.2 Fixed operation set

Proposed operations:

| Operation | Direction | Purpose |
|---|---|---|
| `bridge.hello` | Extension → Host | Protocol/version handshake |
| `task.poll_local` | Extension → Host | Retrieve one eligible local task, if this transport is later approved |
| `task.claim` | Extension → Host | Atomically claim a task with lease/fencing token |
| `target.observe` | Extension → Host | Submit fresh target/conversation observation |
| `composer.observe` | Extension → Host | Submit composer state and draft digest |
| `message.prepare` | Host → Extension | Deliver exact approved message bytes for composer preparation |
| `message.send_authorize` | Host → Extension | One-time authorization for exact task/target/digest |
| `message.send_result` | Extension → Host | Report observed send result; not delivery proof by itself |
| `message.readback` | Extension → Host | Submit fresh outgoing-message and response evidence |
| `task.reconcile` | Extension → Host | Reconcile uncertain operation |
| `task.complete` | Extension → Host | Close only after required evidence is verified |

No generic `execute`, `eval`, `navigate_anywhere`, `click_selector`, `run_script`, or arbitrary filesystem operation is permitted.

### 5.3 Request envelope

Every IPC message must contain:
- protocol version;
- operation from the fixed enum;
- request ID;
- task ID and attempt ID, when task-related;
- creation time and expiry;
- one-time nonce;
- bounded payload;
- integrity/authentication material defined by the approved host protocol.

The host must reject:
- unknown protocol versions or operations;
- duplicate/replayed request IDs or nonces;
- expired messages;
- invalid origin/extension identity;
- invalid integrity/authentication;
- schema mismatch or oversized payload;
- task/attempt mismatch;
- stale fencing token;
- any request whose capability is not granted.

Chrome's `allowed_origins` list is a useful extension-origin restriction, but is not a complete local security boundary. The Native Messaging channel itself must not be treated as authenticated against arbitrary local processes. The host must validate the caller and apply its own authenticated request protocol.

## 6. Extension structure and restrictions

Proposed source layout (names illustrative):

```text
chrome-extension/
  manifest.json
  service-worker.js
  content/
    grok-adapter.js
  schemas/
    task-envelope.schema.json
    ipc-message.schema.json
  tests/
    schema-tests/
    adapter-fixtures/
native-host/
  host-entrypoint
  protocol/
  policy-client/
  tests/
```

Rules:
1. Use Manifest V3.
2. Request only the `nativeMessaging` permission and the minimum exact host permissions required after the actual Grok Bot surface is confirmed.
3. Do not request `debugger`, broad all-sites access, browsing history, downloads, cookies, or unrelated tab permissions.
4. Native Messaging calls originate from the extension service worker, never directly from the content script.
5. Content scripts are treated as less trusted; all incoming messages are schema-validated and sender-validated by the service worker.
6. The content script receives only the exact message and minimal task metadata it needs. It must never receive Bridge secrets, private keys, API credentials, or data from unrelated origins.
7. No remote code loading, dynamic code evaluation, or remotely supplied selectors/scripts.
8. DOM selectors are not part of the task payload. The adapter owns a versioned, locally reviewed UI contract.
9. If the Grok UI changes and the adapter cannot confidently identify the target/composer/outgoing message, stop and return `UI_UNRECOGNIZED`; do not guess.
10. The extension must never silently switch accounts, Bots, conversations, tabs, or origins.

## 7. Target and conversation verification

Before any message preparation:
1. Confirm the exact approved origin.
2. Confirm the user-selected account context without extracting or storing credentials.
3. Confirm the exact Bot identity and conversation alias using fresh visible evidence.
4. Confirm the conversation is the intended AIMC review thread.
5. Confirm there is no unrelated draft that would be overwritten.
6. Capture a non-sensitive target fingerprint sufficient to detect accidental conversation switching.
7. Bind task ID, target fingerprint, conversation alias, and message digest into the delivery journal.

If target identity cannot be established unambiguously, return `TARGET_UNVERIFIED` and stop.

Do not persist raw private conversation content in general logs. Store only the minimum review artifact and evidence required for the task, with sensitive data excluded or redacted.

## 8. Single-send and reconciliation protocol

A single delivery journal must be shared by all possible send paths. No independent UI/CLI path may bypass it.

Required state sequence:

`PREPARED` → `TARGET_VERIFIED` → `RESERVED` → `COMPOSER_VERIFIED` → `SEND_AUTHORIZED` → `SEND_ATTEMPTED` → `OUTGOING_READBACK_VERIFIED` → `REPLY_RECEIVED` → `RESULT_VERIFIED`

Alternative terminal/blocked states:
- `BLOCKED`
- `UI_UNRECOGNIZED`
- `TARGET_UNVERIFIED`
- `UNKNOWN_OUTCOME`
- `MANUAL_RECONCILIATION_REQUIRED`
- `CANCELLED_BEFORE_SEND`

Rules:
- Reserve the task, target, and digest atomically before Send.
- Verify the composer contains the exact intended message.
- Activate Send exactly once.
- A button click, tool acknowledgement, network timeout, or composer clearing is not proof of delivery.
- Only a fresh outgoing-message readback matching the exact intended digest can establish send completion.
- A Grok reply must be freshly read and associated with the same conversation and task.
- If any send result is ambiguous, record `UNKNOWN_OUTCOME`; do not retry by UI, CLI, or alternate sender until reconciliation proves the first attempt did not send.
- If the reply is truncated, malformed, or unrelated, record it as incomplete; do not count it as a completed independent review.
- A Grok `PASS` does not satisfy an AIMC phase gate by itself.

## 9. Failure codes and required handling

| Code | Meaning | Required handling |
|---|---|---|
| `TRANSPORT_UNAVAILABLE` | GPT-to-Windows task path unavailable | Stop; do not create a public endpoint as workaround |
| `HOST_UNAVAILABLE` | Native host cannot be reached | Stop; no fallback sender |
| `ORIGIN_REJECTED` | Extension origin not allowlisted | Deny and audit |
| `AUTH_INVALID` | Request authentication failed | Deny and audit |
| `TASK_EXPIRED` | Task expired | Deny; require a new task |
| `NONCE_REPLAY` | Nonce already consumed | Deny and audit |
| `SCOPE_DENIED` | Capability not granted | Deny; do not infer approval |
| `TARGET_UNVERIFIED` | Bot/conversation identity uncertain | Stop; request fresh human confirmation |
| `UI_UNRECOGNIZED` | UI structure changed or ambiguous | Stop; require adapter review |
| `DRAFT_CONFLICT` | Existing unrelated draft present | Preserve draft; stop |
| `DIGEST_MISMATCH` | Composer/message differs from approved bytes | Do not send |
| `SEND_UNCERTAIN` | Send may have occurred but readback incomplete | Mark UNKNOWN_OUTCOME; reconcile only |
| `READBACK_MISMATCH` | Outgoing message does not match digest | Block completion; investigate |
| `REPLY_INCOMPLETE` | Grok response is incomplete or not associated | Keep task pending |
| `AUDIT_WRITE_FAILED` | Required audit evidence cannot be persisted | Do not report success |

## 10. Minimum audit record

Record only the minimum non-secret metadata:

- task ID and attempt ID;
- owner approval reference (not the approval secret);
- agent identity and capability set;
- exact target alias and non-sensitive target fingerprint;
- message SHA-256 and byte length (not necessarily full message text);
- operation and state transitions;
- UTC timestamps;
- extension and host protocol versions;
- result code and readback evidence reference/hash;
- reconciliation decision and operator;
- source commit and test evidence references.

Never log passwords, cookies, session tokens, API keys, private keys, or unrelated page content.

## 11. Test plan — design only, not executed

| Test ID | Scenario | Expected result |
|---|---|---|
| CG-01 | Unknown task type | Reject before dispatch |
| CG-02 | Unknown IPC operation | Reject |
| CG-03 | Oversized message | Reject before parse/dispatch |
| CG-04 | Wrong extension origin | Reject and audit |
| CG-05 | Native host invoked by non-extension process | Reject absent valid host authentication |
| CG-06 | Content script submits forged privileged operation | Service worker rejects |
| CG-07 | Expired task | Reject |
| CG-08 | Replayed nonce/request ID | Reject |
| CG-09 | Task requests ungranted send capability | Reject |
| CG-10 | Grok origin/account/Bot/conversation mismatch | TARGET_UNVERIFIED; no compose/send |
| CG-11 | Existing unrelated composer draft | Preserve draft; stop |
| CG-12 | Composer digest mismatch | No send |
| CG-13 | Duplicate send request | One reservation; no second send |
| CG-14 | Timeout after send attempt | UNKNOWN_OUTCOME; no retry |
| CG-15 | UI changed / composer cannot be identified | UI_UNRECOGNIZED; stop |
| CG-16 | Outgoing message readback differs | No delivery success |
| CG-17 | Grok reply belongs to another thread | Do not accept as task result |
| CG-18 | Incomplete Grok reply | Keep review pending |
| CG-19 | Audit persistence failure | Do not report completion |
| CG-20 | Attempt to navigate arbitrary URL or run arbitrary script | Reject; no such operation exists |
| CG-21 | Extension requests debugger/all-sites permission | Policy review fails |
| CG-22 | Remote code or remote selector supplied | Reject |
| CG-23 | Host process restarts during uncertain send | Recover as UNKNOWN_OUTCOME; no automatic resend |
| CG-24 | Free-only policy cannot be proven | Block any provider API or billable path |

All tests above are **NOT RUN**. They are proposed test cases, not evidence of implementation or passing behavior.

## 12. Unresolved design decisions

These items must be closed before an implementation proposal can be approved:

1. **GPT-to-Windows transport:** use [the transport options decision record](gpt-windows-transport-options.md) as the current comparison. First perform a read-only capability discovery in the ChatGPT desktop app, if available; do not assume local Computer Use is enabled. Cloud Browser is a separate cloud computer and is not a local Chrome/localhost bridge. If no supported local-control path is exposed, retain manual handoff or propose a separately reviewed AIMC relay.
2. **Exact Grok target binding:** user intent is confirmed as the existing “AIMC Desktop Bridge Phase 1 Mock 審查” conversation. Before any live operation, verify the actual origin, account context, and selected thread from fresh user-visible evidence.
3. **Extension publisher and update trust:** define source ownership, signing/publishing, version pinning, update review, and rollback.
4. **Native host authentication:** define how the host rejects non-extension local callers; `allowed_origins` alone is insufficient.
5. **Task authentication:** settle issuer, audience, signature algorithm, key custody, expiry, revocation, canonicalization, and replay transaction.
6. **UI adapter contract:** define version detection and robust evidence-based target/composer/readback identification without accepting selectors from task payloads.
7. **Privacy and retention:** define exactly what conversation excerpt/result is stored, retention duration, and redaction rules.
8. **Delivery journal:** define durable schema, atomic reservation, crash recovery, cross-sender exclusion, and reconciliation evidence.
9. **Operational approvals:** separate read-only inspection, compose, and live send approvals.
10. **Cost proof:** document why the selected path makes no paid API call, hidden overage, or subscription change.

Any unresolved item that affects the proposed operation remains a blocker; do not infer a default.

## 13. Gate and authorization status

| Gate | Status |
|---|---|
| Research note | COMPLETE |
| Interface/security proposal | DOCUMENTED BY THIS FILE; NOT IMPLEMENTED |
| GPT-to-Windows transport proof | OPEN |
| Intended AIMC review conversation | USER-CONFIRMED; runtime account/origin/thread binding still required |
| Independent design review | PENDING |
| Implementation authorization | NOT GRANTED |
| Phase 1A acceptance | NOT ACCEPTED |
| Phase 1B authorization/execution | NOT GRANTED / NOT EXECUTED |
| Live Grok message send | NOT AUTHORIZED / NOT SENT |
| Production readiness | NO-GO |

This proposal is documentation-only and does not modify the existing Desktop Bridge phase gates.

## 14. Source references

- Chrome for Developers, Native Messaging: https://developer.chrome.com/docs/extensions/develop/concepts/native-messaging
- Chrome for Developers, Message passing and content-script trust: https://developer.chrome.com/docs/extensions/develop/concepts/messaging
- Chrome for Developers, Stay secure: https://developer.chrome.com/docs/extensions/develop/security-privacy/stay-secure
- Chromium security FAQ, Native Messaging limitations: https://chromium.googlesource.com/chromium/src/+/HEAD/extensions/docs/security_faq.md
- Grok Help, Products and models: https://grok.com/help/products-and-models
- X Help, Grok Bot in X Chat: https://help.x.com/en/using-x/about-grok

The linked documentation supports the platform constraints; it does not prove that the proposed AIMC adapter exists or that the user's selected Bot is currently addressable through a stable web interface.
