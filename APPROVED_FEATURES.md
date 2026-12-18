# Dictator_gram — Approved Feature Register & Acceptance Matrix

**Owner instruction:** Consolidate every approved addition from the 2026-12-13 planning conversations. This register is binding for implementation and release review.
**Status:** Scope consolidated; implementation has not yet been proven. Never treat a listed feature as complete until its acceptance checks pass on-device and, where applicable, against Telegram's server.

## Product and UI
- Full independent Telegram Android client, not a name/icon-only fork.
- Distinct Dark Luxury design system; charcoal/black with restrained crimson and electric-blue accents.
- Arabic RTL and English; accessibility, scalable type, contrast, reduced motion, compact layout.
- Preserve upstream Telegram functionality and login/session compatibility.
- Optimized for low-resource Android devices; bounded memory/cache, lazy loading, pagination, data saver, controlled media preload.
- Personal-use APK. Keep all work off `main`; no merge or public release without owner approval.
- Follow SPEC → PLAN → BUILD → TEST → REVIEW → SHIP; maintain PROJECT_STATE.md.

## Accounts, identities, and sessions
- Multi-account support and fast switching; visible active identity before sending.
- Per-account settings, folders, theme, and search scope.
- Session Manager: list active sessions/devices for each personal account; revoke a selected session only through official Telegram API and only when permitted.
- Add multiple owned bot accounts by Bot Token; encrypted local token storage, edit/remove, switch between user accounts and bots.
- Clearly separate MTProto user-account capabilities from Telegram Bot API capabilities. A bot cannot act as a user, freely initiate conversations, join channels by itself, or use unsupported user-only methods.
- Unified Inbox for accessible personal-account and bot conversations; identify receiving identity and always send/reply using the correct identity.

## Bot Fleet / Smart Operations
- Smart Operations Center: account/bot overview, connection/status/last activity where available, selected-target actions, and unified operation history.
- Bot Fleet Control: add many owned bots, select/deselect all, select subsets, organize bot groups, execute a saved permitted task across selected bots.
- Per-target outcomes: success, failure, unsupported, missing permission; rate-limit safely, avoid duplicate sends, provide immediate stop, and retain redacted logs.
- Saved Commands: user-created reusable command/task sequences, manually triggered, with clear preview/target scope and stop control.
- No mass spam, fake engagement, coordinated reactions, or API/permission bypass. Only operations officially supported by Telegram and authorized for the relevant bot/account.

## Conversations, organization, and workspace
- Top-level People, Groups, Bots, Channels tabs and user-created custom lists.
- Saved Messages: pin/bookmark, folders/tags/categories, search, multi-select, Select All, Copy All; explicit selection scope and preserve original messages.
- Dictator Workspace: local-first notes, links/files, reminders, folders/tags/search/offline access associated with conversations without altering original messages.
- Universal Search across accessible sessions only; filters for sender, date, content/media/file type, links, chat and account; saved searches and recent searches.
- Smart message tools: reminders, reusable templates, selective copy, link/file extraction, scheduled sending only where supported.
- Blocked Users default list shows humans only; blocked bots remain blocked and are managed separately when classification is reliable; never guess unknown types.

## Stories, reactions, stickers, and emoji
- Improved story composer/privacy controls; local Story Vault/archive/tags/search; viewer/interaction details only while Telegram exposes them.
- Customizable quick-reaction bar and favorites; use Telegram's official reaction types and server limits.
- Channel reaction manager for channels the owner can administer: choose allowed standard reactions and supported custom-emoji reactions; use official setChatAvailableReactions path; test that changes appear from an independent official Telegram client.
- Add an "Add Sticker" / custom sticker picker to manage the owner's own sticker assets and sticker sets where Telegram permits.
- Add a contextual sticker action beside messages, allowing a selected sticker to be used in that message's context. Do not confuse this with a sticker picker beside the composer; define reply/send semantics in UI implementation and preserve normal message behavior.
- For channel custom reactions, prefer official custom-emoji reaction IDs when Telegram accepts them. Telegram currently distinguishes custom-emoji reactions from ordinary stickers; a random sticker/image cannot be forced into a server reaction. If not accepted by the channel/server/boost level, show the exact limitation and offer an in-app-only decoration only if clearly labeled as local and never counted as a Telegram reaction.
- Locked Premium/custom emoji or sticker assets must not be unlocked by bypassing Telegram entitlement or pack restrictions. Offer adding/importing user-owned assets through supported Telegram flows.

## Profile, caption, and account controls
- Extended Bio editor: remove arbitrary local 74-character UI restriction and let the user draft longer text. Telegram server validation still controls what can be saved to the account; if longer text is rejected, offer a clearly marked local-only extended profile note rather than claiming the server bio changed.
- Smart Caption: maximize usable caption text when attaching media. Respect Telegram's server caption limit; offer safe split/send continuation for overflow, preserving all text and previewing exactly what will be sent. Never silently truncate.
- Settings > Delete Telegram Account opens the official page directly: https://my.telegram.org/auth?to=delete. Authentication/final deletion remain on Telegram's site.

## Privacy and security
- Dictator Privacy Shield: app lock, hidden previews, encrypted local library/backups, local metadata minimization, redacted diagnostics, suspicious-link checks and transparent warnings.
- Anti-OSINT goal: username remains visible; minimize data Dictator_gram itself exposes or retains. Do not claim a client can hide server-visible membership in public Telegram groups/channels from external bots or change Telegram server visibility. No scraping, hidden-phone discovery, privacy bypass, deception or evasion of Telegram controls.
- Smart Backup: encrypted backup/restore for local app settings, themes, lists, workspace and other explicitly selected local data; integrity checks and clear recovery-key behavior. Never silently include session credentials, API hashes or bot tokens; sensitive secrets require a separate explicit secure design and must not be exported by default.
- AI/ML processing of Telegram-originated chat content remains disabled while applicable Telegram API policy restrictions are unresolved. No silent upload of private content.

## Downloads, media, and reliability
- Unified download queue, pause/resume where supported, concurrency/auto-download controls, storage dashboard by category/chat, cache inspection and safe cleanup preview.
- Media gallery/player controls only where Android and upstream components support them.
- Clear loading/offline/retry/error states, draft protection, explicit confirmation for destructive/bulk actions, non-sensitive diagnostic export.
- No N+1 queries or unbounded loading; paginate large collections and use bounded/batched operations.

## Explicit exclusions and policy boundaries
- **No notification feature work**: no notification center, notification diagnostics, notification settings enhancements, push/Firebase integration or notification history. Preserve only upstream baseline behavior if needed for core client compatibility; do not spend project effort on notifications.
- No mandatory paid service or new paid dependency without explicit approval.
- No changes to `main`, no publishing/merging, and no release signing-key replacement without explicit approval.
- No claim of universal support where Telegram server, Android OS, account permissions, Premium/boost level, or device vendor controls behavior.
- No fake local reaction presented as a server reaction; no fabricated success.
- Keep upstream GPL and third-party license notices and required source disclosures.

## Implementation status snapshot — 2026-12-13
- **PARTIAL — CI build passed; device validation pending:** Dictator Hub Settings entry and local private-notes vault (create/search/browse/edit/delete) added in the overlay. Vault payload is AES-GCM encrypted using Android Keystore. Scope is manually entered text only; it is not a Telegram message importer or conversation backup. Build #34 compiled and uploaded successfully; runtime, persistence, and encryption behavior still require device tests.
- **PARTIAL — CI build passed; server/device validation pending:** Channel custom-reaction editor has an Add custom emoji / sticker pack entry point; actual server-side reaction acceptance still depends on Telegram's custom emoji, channel permissions and boost rules and requires independent-client verification.
- **OPEN:** All other requirements remain open until implemented and tested. Documentation updates, CI build success, and branding do not count as feature completion.

## Release acceptance gate
For each feature: record execution boundary (Local / Telegram API-server / Android-device / External-policy-gated), implementation commit, test case, result, known limitations, and device/API evidence. Critical server-backed features must be tested with an independent official Telegram client/account. Build success alone is not feature acceptance. Any unimplemented item remains visibly OPEN; release cannot be described as complete while an approved required item is missing.

## 7. Earlier approved v1.1 scope and full pain-point coverage

This section restores and makes explicit the earlier owner-approved v1.1 scope. It is additive to the detailed requirements above; it does not override later exclusions.

### Dictator AI — approved direction, policy-gated content
- Include a clearly separated Dictator AI area for permitted assistant utilities, user-provided files/text, help, and non-Telegram data.
- AI must not ingest, summarize, index, classify, translate, transcribe, train on, or otherwise process Telegram-originated chat content while the applicable Telegram API Terms restriction remains unresolved.
- No automatic external upload, hidden processing, or mandatory paid AI provider. Disclose processing destination and require explicit user action for any permitted external processing.
- If policy clearance is later obtained, re-evaluate the blocked Telegram-content use cases; do not silently enable them.

### Local library and Conversation Backup
- Provide a local library for user-selected Telegram messages, media, files, links, and references, with folders, tags, search, pinning, and offline access.
- Provide encrypted Conversation Backup for explicitly selected conversations/items and local app data where export/API access permits. Clearly label local snapshots versus live Telegram data.
- Integrity-check backups and test restore. Exclude account session keys, API hash, bot tokens, and other secrets by default. Never imply backup is a Telegram cloud backup.
- Preserve user control over retention, deletion, and export.

### Dictator Control Center and Activity Dashboard
- Searchable settings hub for accounts, privacy, themes, storage, downloads, workspace, library, backup, and performance.
- Local activity dashboard for relevant app actions, operation outcomes, storage and resource trends; privacy-conscious, non-invasive, clearable, and never a covert behavior tracker.
- No notification controls, notification history, notification diagnostics, push/Firebase work, or notification-center module.

### Common Telegram pain-point remedies — complete approved categories
- Spam/scams: configurable unknown-sender and repeated-message filters, suspicious-link checks, transparent warnings, safe previews, and native report/block shortcuts. Never silently send private message content to scanners.
- Inbox overload: priority views, unread filters, mute/declutter presets that do not silently mutate server settings, custom lists and category tabs.
- Search: unified search over accessible accounts/chats, filters (sender/date/content/media/file/link/chat/account), saved/recent searches, clear scope indicators, protected local indexing.
- Storage/downloads: queue, progress, pause/resume where supported, concurrency/auto-download controls, storage by category/chat, cache inspection, cleanup preview and explicit deletion confirmation.
- Account confusion: visible active identity in chat list, conversation header and before sending; per-account folders/theme/search scope; no cross-account message leakage.
- Send/edit/delete/forward safety: optional send confirmation, preserve drafts, clear recipient/chat identity, preview and scope for bulk actions, explicit destructive-action confirmation, and undo only when technically/server-side possible. Never promise a server-side undo that Telegram does not support.
- Groups/channels: role-aware admin shortcuts and settings; all actions constrained by current account role and Telegram API/server permissions.
- Media/conversation usability: reliable gallery/player controls where supported, compact and one-handed modes, gestures/navigation customization, readable media/file status and error handling.
- Connectivity/reliability: offline/retry states, connection diagnostics, resumable transfers where supported, draft protection, no false success before server acknowledgement.
- Data/battery/performance: data-saver and battery-conscious presets, bounded caches, lazy loading, pagination, controlled media preloading, reduced animation, minimal background work.
- Contacts/privacy: transparent contact-sync controls and explanations, local privacy locks, hide previews, local metadata minimization, redacted diagnostics.
- Accessibility/language: Arabic RTL and English parity, scalable typography, contrast, accessibility labels, reduced motion and consistent layouts.
- Diagnostics/trust: exportable non-sensitive bug report with phone numbers, message bodies, tokens, session data and credentials redacted by default.

### Explicitly superseded requirements
The original v1.1 draft included notification-center, notification-history, quiet-hours, per-account notification controls, and notification diagnostics. The owner later explicitly excluded all notification feature work and push/Firebase integration. These earlier notification requirements are therefore **cancelled**, not pending implementation. Preserve upstream baseline notification compatibility only if removing it would break core Telegram operation; do not develop notification features.

## Owner-requested addition — In-Group Quick Account Switcher (2026-12-18)
- While viewing a group, tapping the current user's own message avatar/name or the composer identity control opens a compact picker of the user's already signed-in personal accounts.
- Selecting another account switches the active Telegram identity and reopens the same group at the same scroll position, without requiring navigation back to the global account menu.
- The composer, reply target, draft, and send action must clearly show the selected account; the outgoing message must be sent by that account's actual Telegram session.
- Show only accounts that are already signed in and have access to the group. If the selected account is not a member or cannot access the group, explain that and offer no impersonation or automatic joining.
- Keep each account's identity, permissions, mute state, and session isolated. Never combine sessions or make one account appear to be another.
- Provide a visible active-account chip/avatar and an optional confirmation guard to reduce wrong-account sends. Preserve the current account's draft and restore it when switching back.
- Execution boundary: Local UI/session selection plus official Telegram session operations. Acceptance: test with two owned accounts in the same group; verify each message's sender identity in an independent official Telegram client; test non-member account, draft preservation, back navigation, and rapid switching.
- Status: **OPEN — specification only; not implemented or device-tested.**
