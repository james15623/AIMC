# GPT-to-Windows Task Transport — Options and Decision Record

> Record date: 2027-01-02  
> Status: **RESEARCH / DESIGN ONLY**  
> Implementation: **NOT APPROVED / NOT STARTED**  
> Live Grok send: **NOT SENT**  
> Phase 1A: **NOT ACCEPTED**  
> Phase 1B: **NOT EXECUTED / NOT AUTHORIZED**  
> Cost policy: **FREE-ONLY; no API keys, paid calls, or new subscriptions**

## 1. Executive decision

The transport question has two distinct layers:

1. **GPT task orchestration:** how the ChatGPT agent creates and hands off a bounded task.
2. **Windows execution:** how a local, permissioned component receives that task and interacts with the user's selected Chrome/Grok surface.

The current ChatGPT web session does not expose a documented local-computer control or task-submit operation. Its available Browser operations in this run are limited to listing tabs and reading tab context. It cannot write the Grok composer, activate Send, or verify a newly sent message.

OpenAI's current Computer Use documentation explicitly describes graphical control of apps on supported Windows and macOS desktop-app installations. On Windows, the target app must remain visible on the active desktop and Computer Use operates in the foreground. The user must inspect Settings → Computer use to determine whether `Any App` or a narrower Chrome control is available, and grant app access explicitly. Availability depends on supported region, app version, account/workspace policy, and actual settings. This does not establish that Computer Use is enabled on the user's current Free account. On Windows, the target app must remain visible on the active desktop and Computer Use takes over foreground interaction. Computer Use cannot automate ChatGPT itself, so it must not be treated as a way to control ChatGPT's own UI. Cloud Browser remains a separate cloud computer and is not a local Chrome bridge.

**Recommendation:** first perform a read-only capability check in the new ChatGPT desktop app, if the user chooses to open it. Do not install or implement a Chrome adapter until the actual desktop tool set and permissions are verified. If no supported local computer-use path is exposed, retain manual handoff as the interim route. A separate relay is a later architecture decision, not a shortcut around existing phase gates.

## 2. Fresh environment observations

### 2.1 ChatGPT host

Observed in this run:

- Current interface: ChatGPT web in Chrome.
- Account plan context available to this run: Free.
- Browser tab inventory: available.
- Browser page-context read: available.
- Browser composer write: not available.
- Browser Send activation: not available.
- Fresh outgoing-message readback after a send: not available.
- Local Windows computer-use tool: not exposed in this ChatGPT web session.
- ChatGPT desktop app local-control capability: not tested on the user's Windows machine.
- Official Computer Use documentation: Windows support is documented; actual account/app availability remains UNKNOWN until checked locally.

The absence of a tool in this run is a host capability limitation, not proof that no other ChatGPT product surface can ever provide it.

### 2.2 Grok target

A fresh read-only inspection of the open Chrome tab showed:

- The active page is a Grok conversation titled **“AIMC Desktop Bridge Phase 1 Mock 審查”**.
- The page's navigation includes a separate **Grok Bot** entry, but the inspected conversation itself is displayed under the ordinary Chats area.
- The user has explicitly confirmed that **this exact conversation is the intended AIMC review target**. The target-selection ambiguity is therefore closed at the user-intent level.
- The page includes an existing review history and composer, but no new message was sent.
- The read-only page inspection displayed the conversation under the ordinary Chats area. This UI observation does not override the user's explicit selection; it only means we should not make unsupported claims about the underlying Bot implementation.

Before any future send, verify the current account, exact conversation/thread, and origin from fresh UI state. The conversation title is a useful human-readable label, but delivery verification must bind to the actual selected thread.

## 3. Transport options

| Option | Data path | Advantages | Limitations / risks | Current decision |
|---|---|---|---|---|
| A. ChatGPT desktop local Computer Use / Work | ChatGPT desktop agent → local Windows apps/browser | Potentially avoids a custom GPT-to-Windows relay; uses a supported product surface if enabled | Actual capability and permissions must be checked in the user's installed app; not exposed in this web session; local actions and data may be shared with cloud task context | **First candidate for read-only capability check; not yet verified** |
| B. ChatGPT Cloud Browser | ChatGPT cloud browser → website | Supported cloud website navigation and interaction on eligible plans | Runs on a separate cloud computer; does not automatically reach the user's local Chrome profile or Windows Bridge; unavailable on Free/Go according to current Help Center | **Not suitable as the current Free-only local transport** |
| C. AIMC authenticated task relay | GPT/AIMC task producer → authenticated relay/queue → Windows Bridge | Can be designed around explicit task envelopes, expiry, replay protection, audit, and local policy | Requires a separately approved network architecture, issuer/authentication design, connectivity, and threat model; outside current loopback-only Phase 1B boundary | **Deferred; no endpoint, tunnel, polling service, or relay to be created now** |
| D. Chrome extension + Native Messaging only | Chrome extension ↔ Native Messaging host ↔ local Bridge | Narrow local browser-to-native IPC; fixed schemas and operations can be enforced | Solves the browser-to-local-host leg only; does not itself deliver a GPT task to Windows; Native Messaging is not a complete security boundary | **Retain as a possible local adapter, not an end-to-end transport** |
| E. Manual reviewed handoff | GPT prepares exact message → user/operator pastes into verified Grok target → result returned to GPT | No new transport or software; clear human control; compatible with free-only policy | Not direct automation; depends on operator handoff | **Safe interim fallback** |

## 4. Product capability interpretation

### 4.1 ChatGPT desktop app is not the same as the current web connector

OpenAI's product announcement describes a new Windows/macOS desktop app that combines Chat, Work, and Codex. It also describes desktop Computer Use as a capability for interacting with apps and browsers. The same announcement says the new desktop app is available on all plans, including Free.

This does **not** establish that every plan has every Work tool, that local Computer Use is enabled for this account, or that this session can control the desktop app. Product availability, rollout, workspace settings, and actual host-exposed tools must all be checked.

### 4.2 Cloud browser is not a local Chrome bridge

OpenAI's Cloud Browser runs on a separate computer and can interact with supported websites. The Help Center says it is available on supported paid plans and not included on Free or Go. It must not be treated as a path into the user's local Chrome profile, localhost, or Windows filesystem.

### 4.3 Native Messaging is a local IPC mechanism, not GPT transport

Chrome Native Messaging allows a registered extension to communicate with a native application. The extension's service worker, rather than a content script, invokes the Native Messaging API. Chrome requires an extension-origin allowlist, but Chromium explicitly warns that Native Messaging is not itself a secure channel against local processes. The native host therefore needs its own request authentication, authorization, schema validation, and replay protection.

Consequently, the end-to-end path still needs a separately verified GPT-to-Windows handoff. Native Messaging cannot fill that gap by itself.

## 5. Recommended staged decision process

### T0 — Read-only desktop capability discovery

Only if the user opens or already has the new ChatGPT desktop app:

1. Confirm the app identity and signed-in account without exposing credentials.
2. Inspect whether ChatGPT desktop exposes Work and/or Computer Use on this account.
3. Inspect the current tool descriptions and permission prompts.
4. Determine whether it can identify the intended Chrome window/tab, read the page, read the composer, prepare text, activate Send, and read back the outgoing message. These must be separate observed capabilities; do not infer Send/readback from basic screen access.
5. Record each capability as AVAILABLE / NOT AVAILABLE / UNKNOWN with evidence.
6. Do not click Send, change the Grok page, install extensions, or enable broad permissions during this discovery.

A desktop app menu or product label alone is not proof that a particular operation is available.

### T1 — Target identity verification

The user has confirmed the exact intended target conversation: **“AIMC Desktop Bridge Phase 1 Mock 審查”**. Do not ask the user to choose between this thread and another Bot/chat. Before a future send, perform a fresh read-only check of the account, origin, and selected thread so the automation cannot silently switch to a different conversation.

### T2 — Select transport

- If a supported desktop local-control path exposes all required operations and policy checks, prepare a separate narrowly scoped operating proposal.
- If only read access is exposed, retain manual handoff.
- If no supported local path exists and direct automation remains necessary, prepare a separate AIMC relay architecture proposal. Do not implement it under the current phase.

### T3 — Separate authorization gates

Before any implementation or live send, require:
- explicit approval for the exact implementation scope;
- exact Bot/conversation identity;
- read, compose, send, and readback capabilities independently evidenced;
- a single shared delivery journal and UNKNOWN_OUTCOME reconciliation rule;
- security review and cost proof;
- preservation of Phase 1A/1B gates.

## 6. Security invariants

Any future design must preserve these invariants:

- No arbitrary shell, Python, URL, script, or executable supplied by task payload.
- No broad all-sites Chrome permission or debugger permission by default.
- No credentials, cookies, session tokens, API keys, or one-time codes in chat, logs, or task envelopes.
- No public listener, tunnel, remote desktop, or cloud polling service under the current authorization.
- Separate read, prepare, send-once, and readback capabilities.
- Exact target and message digest binding.
- One sender and one delivery journal.
- Reserve before send; verify from fresh outgoing-message readback.
- Ambiguous send becomes UNKNOWN_OUTCOME; never blindly retry.
- A Grok acknowledgement is not implementation verification or phase acceptance.

## 7. Decision matrix

| Criterion | Desktop local Computer Use | Cloud Browser | AIMC relay | Manual handoff |
|---|---|---|---|---|
| Uses local Chrome session | Potentially, if supported and permissioned | No; separate cloud browser | Only if Windows-side adapter uses local Chrome | Yes, user operates it |
| GPT-to-Windows transport | Potentially integrated | No | Must be designed | Human handoff |
| Free-only fit | Unverified; must check actual access and usage | No for Free plan | Possible only if infrastructure is genuinely free and approved | Yes |
| Custom software required | Possibly no | No | Yes | No |
| Current authorization | Discovery only | Not applicable / not selected | Not authorized | Available as manual fallback |
| Current status | Not tested | Not selected | Deferred | Safe interim path |

## 8. Current decision and status

**Decision:** the Grok target is user-confirmed. Investigate ChatGPT desktop Computer Use first, in read-only mode only. On the user's Windows machine, check Settings → Computer use for `Any App` and/or a Chrome-specific control, and verify the app permission state. Do not enable broad permissions or start a live send during discovery. If the control is unavailable, retain manual handoff and defer a custom relay to a separate review.

| Item | Status |
|---|---|
| Current ChatGPT web Browser read access | VERIFIED |
| Current ChatGPT web composer/send capability | NOT AVAILABLE |
| New ChatGPT desktop app | Product documented; not tested on this machine |
| Desktop local Computer Use on this account | UNKNOWN / NOT VERIFIED |
| Cloud Browser on current Free plan | NOT AVAILABLE per current Help Center |
| Intended AIMC review conversation | USER-CONFIRMED |
| Fresh account/origin/thread binding before any send | REQUIRED |
| Underlying Grok Bot implementation identity | Not required to resolve user intent; do not infer from UI label |
| GPT-to-Windows transport | OPEN |
| Chrome extension / Native Messaging implementation | NOT APPROVED / NOT STARTED |
| Live Grok send | NOT SENT |
| Phase 1A | NOT ACCEPTED |
| Phase 1B | NOT EXECUTED / NOT AUTHORIZED |

This record is documentation-only. It does not authorize software installation, local service startup, network exposure, API usage, live Grok messaging, or any Desktop Bridge phase transition.

## 9. Sources

- OpenAI, “ChatGPT is now a partner for your most ambitious work”: https://openai.com/index/chatgpt-for-your-most-ambitious-work/
- OpenAI Help Center, “Computer Use”: https://learn.chatgpt.com/docs/computer-use
- OpenAI Help Center, “Agentic tools in ChatGPT”: https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt
- OpenAI Help Center, “Using cloud browser in ChatGPT”: https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt
- OpenAI Help Center, “Using the built-in browser in the ChatGPT desktop app”: https://help.openai.com/en/articles/20001277-using-the-built-in-browser-in-the-chatgpt-desktop-app
- OpenAI Help Center, “Moving to the new ChatGPT desktop app”: https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app
- Chrome for Developers, “Native messaging”: https://developer.chrome.com/docs/extensions/develop/concepts/native-messaging
- Chrome for Developers, “Stay secure”: https://developer.chrome.com/docs/extensions/develop/security-privacy/stay-secure
- Chromium, “Extensions Security FAQ”: https://chromium.googlesource.com/chromium/src/+/HEAD/extensions/docs/security_faq.md
