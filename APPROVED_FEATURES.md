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
- **IMPLEMENTATION ADDED — validation pending:** Dictator AI Settings entry and provider-neutral HTTPS chat-completion client are now generated by the Android overlay. Provider configuration is encrypted with Android Keystore AES-GCM; only text explicitly submitted through the AI prompt is sent. Telegram-originated content remains excluded. This is not marked complete until the overlay passes CI compilation and the provider flow is tested on-device.
- **OPEN:** All remaining requirements stay open until implemented and tested. Documentation updates, CI build success, and branding do not count as feature completion.

## 9. Explicitly reconfirmed owner requirements — 2026-12-18

These requirements are mandatory parts of the same existing Dictator_gram app. They are not optional ideas and are not satisfied by generic placeholder screens.

### 9.1 In-group personal-account quick switcher
- While viewing a group, tapping the current user's own avatar/name/message opens a quick switcher for the owner's already signed-in personal Telegram accounts.
- Selecting another account opens the same group as that account, if that account has access, and makes the active identity unmistakable before sending.
- Preserve the current draft, reply target, scroll position, and group context when switching where technically possible; never impersonate another member or fabricate a sender identity.
- Do not confuse personal user accounts with Bot API bots; bots are separate identities with separate permissions.

### 9.2 Dictator Saved Vault
- Upgrade Saved Messages with a local-first Dictator Saved Vault: collections/folders, custom names/icons/emojis, tags, pin/favorite, rename, reorder, archive, search, and multi-collection assignment.
- Support multi-select, Select All, Copy All, bulk collection assignment, and predictable ordering without mutating original Telegram messages.
- Distinguish a saved reference from an actual local copy. A separate explicit “Save a copy to Vault” action may copy selected media/files and must warn about storage use.
- Encrypt local Vault metadata and copied content; provide encrypted export/restore, integrity checks, conflict preview/merge, and clear recovery-key behavior.
- Local Vault/backup access must remain distinct from Telegram cloud access. It must not bypass Telegram account bans, account restrictions, or server-side deletion.

### 9.3 First-launch welcome — membership is optional
- First launch may show a branded welcome/onboarding screen with an optional Join action for https://t.me/Dictator_channel2.
- Channel membership is **not required** to use Dictator_gram. Never block app access or features based on channel membership.
- Do not add membership verification, bot-token infrastructure, or server-side membership checks for this requirement.
- The Join action opens the official channel; dismissing or skipping onboarding continues normally.

### 9.4 Manual encrypted email backup — no server
- Provide an optional user-initiated “Back up to email” action for explicitly selected Dictator Saved Vault/local workspace data only.
- Create an encrypted archive locally and open the installed Android mail app with the archive attached where supported; the user reviews and manually presses Send.
- Never automatically email every Telegram message, silently send mail, embed SMTP credentials, or upload private Telegram chats.
- The recovery password/key is separate from the email destination. Handle attachment-size limits and provide a local export fallback.
- If the Android mail attachment flow is unreliable or too costly to maintain, keep encrypted local export rather than introducing a paid backend.

### 9.5 AI and remaining approved modules
- Dictator AI remains a first-class feature for user-entered text, permitted user-provided files, help, drafting, and non-Telegram content, with explicit provider disclosure and no mandatory paid service.
- Telegram-originated chat/media processing remains disabled while applicable API policy restrictions are unresolved.
- Theme Studio, Workspace, Control Center, Activity Dashboard, bot fleet, Session Manager, Story Vault, channel reactions, downloads/storage, privacy controls, and all approved pain-point remedies remain in the full implementation scope.
- No notification feature work is authorized.


## Release acceptance gate
For each feature: record execution boundary (Local / Telegram API-server / Android-device / External-policy-gated), implementation commit, test case, result, known limitations, and device/API evidence. Critical server-backed features must be tested with an independent official Telegram client/account. Build success alone is not feature acceptance. Any unimplemented item remains visibly OPEN; release cannot be described as complete while an approved required item is missing.

## 7. Earlier approved v1.1 scope and full pain-point coverage

This section restores and makes explicit the earlier owner-approved v1.1 scope. It is additive to the detailed requirements above; it does not override later exclusions.

### Dictator AI — approved direction, policy-gated content
- Include a clearly separated Dictator AI assistant area for permitted assistant utilities, user-provided text/files, help, and non-Telegram data.
- Support provider-neutral HTTPS chat-completion endpoints; the user chooses the endpoint/model and supplies their own key. No provider is mandatory or embedded in the APK.
- Encrypt endpoint/model/key configuration at rest with Android Keystore-backed AES-GCM; redact secrets from logs and exclude them from ordinary backup/export.
- Only text deliberately entered into the assistant prompt may be sent, after explicit user action. Show the destination/privacy disclosure before sending.
- AI must not ingest, summarize, index, classify, translate, transcribe, train on, or otherwise process Telegram-originated chats, messages, media, contacts, or sessions while applicable API restrictions remain unresolved.
- No automatic external upload, hidden processing, chat scraping, or AI-driven Telegram sends/edits. User-provided non-Telegram files/text and assistant utilities require explicit consent.
- If policy clearance is later obtained, re-evaluate blocked Telegram-content use cases; do not silently enable them.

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

### 9.6 Private-chat reaction and sticker controls — owner-approved 2026-12-18
- Add a local **Reaction & Sticker Filter** for private conversations, reachable from chat settings and a long-press/context action on a reaction or sticker.
- Allow the owner to hide/block an individual reaction emoji (for example 🔥) from the local reaction display and reaction-picker choices. Support restoring it at any time.
- Allow hiding an individual sticker and blocking an entire sticker pack from local display and picker/suggestion surfaces. Resolve pack identity from Telegram's actual sticker-set metadata; do not guess from the sticker image alone.
- Provide global private-chat rules plus per-chat overrides, with explicit allowlist exceptions that take precedence over broader blocked-pack rules.
- Include searchable management lists for blocked reactions, stickers and packs; show the source chat/scope and provide undo/restore.
- Local filter semantics: hide filtered items only in this Dictator_gram installation and prevent accidental selection from its picker where possible. Do not delete or alter the original Telegram message, change server-side reaction state, prevent another participant from sending an item, or claim the item is removed for other Telegram clients.
- If a filtered sticker is hidden in a message, preserve message layout with a clear local placeholder or collapsed-media affordance; never silently mutate message history. Keep accessibility labels and RTL/English parity.
- Distinguish standard reactions, custom-emoji reactions, and stickers; a sticker pack block must not accidentally block a matching emoji/reaction unless the owner separately chooses that rule.
- Acceptance: verify blocked 🔥 is absent from the local reaction UI but remains unchanged in an independent official Telegram client; verify one sticker and one full pack are filtered only locally; verify allowlist exceptions, per-chat overrides, persistence across restart, undo, and no impact on sent/server messages.
- Execution boundary: **Local UI filtering**. Telegram server state and other clients are unaffected. Feature remains OPEN until implemented and tested.

### 9.7 Local sticker and reaction usage statistics
- Add a Settings page named **Sticker & Reaction Statistics** with Today, Last 7 days, Last 30 days, and All time ranges, plus Private chats / Groups filters.
- Count only successful outgoing sticker sends and successful outgoing standard/custom-emoji reactions made through this Dictator_gram installation. Never count received stickers/reactions as the owner's usage; never infer activity from other clients or devices.
- Record the event only after Telegram accepts the send/reaction operation. Failed, cancelled, or still-pending sends must not increment counts.
- Show the most-used sticker pack, top 10 packs, and most-used individual stickers within each pack; separately show most-used reaction emoji. Keep sticker and reaction metrics distinct.
- Resolve pack identity from Telegram sticker-set metadata. If metadata is unavailable, use an explicit Unknown/Unattributed bucket; never guess a pack from the image.
- Tapping a pack opens its detail view and offers the existing local block/allow management actions. Do not silently change filter rules from a statistics screen.
- Keep usage records local and privacy-conscious. Do not upload statistics or store message text/media. Store only the minimum identifiers, timestamps, event type, and private/group classification needed for aggregation.
- Provide a clear reset action with confirmation. Define date boundaries consistently using the device's local timezone and preserve correct historical timestamps across timezone changes.
- Bound storage and query cost; aggregate efficiently, avoid N+1/SELECT *, and paginate or cap detail lists on low-resource devices.
- Acceptance tests: successful vs failed sends; sticker vs reaction separation; private vs group classification; custom emoji reactions; unknown pack metadata; all date ranges; top-10 ordering; per-pack details; reset; persistence after restart; and proof that received content is never counted.


## 9.8 Owner-confirmed inbox taxonomy, bot separation, and Vault categories — 2026-12-28

### Inbox tabs and automatic chat classification
- Add first-class top-level tabs: **People**, **Groups**, **Bots**, and **Channels**.
- People contains one-to-one human conversations only; exclude bots, groups, supergroups, and channels.
- Groups contains basic groups and supergroups; Channels contains broadcast channels; Bots contains conversations with Telegram bot accounts only.
- Classification must use Telegram's actual peer/user/chat metadata and flags, never display-name heuristics. Unknown or not-yet-loaded peers stay in the neutral/default view and must not be misclassified.
- Preserve Telegram folders, archive, unread counts, pinned order, filters, and account isolation. Add custom user lists without silently moving or changing server-side chats.

### Blocked users and bots
- The default **Blocked People** list shows human users only.
- Blocked bot accounts remain blocked, but appear in a separate **Blocked Bots** management view when Telegram metadata reliably identifies them as bots.
- Unknown peer types are not silently hidden or reclassified. Unblock actions use Telegram's official APIs and current account permissions.

### Dictator Saved Vault — actual categorized collections
- Organize saved items inside the Vault itself, not merely notes or Workspace links: user-created folders/collections with names, icons/emojis, tags, favorites/pins, archive, search, reorder, and multi-collection assignment.
- Provide sensible built-in categories such as **Photos**, **Videos**, **Files**, **Links**, **Music/Audio**, **Text/Notes**, and **Other**, derived from the actual saved message/media type; allow user-created categories too.
- Include multi-select, Select All, Copy All for eligible loaded content, bulk move/assign, and clear selection scope. Never mutate original Telegram messages.
- Distinguish saved Telegram references from actual locally copied media/files. Copying media requires explicit user action and storage-use warning.
- Keep Vault metadata and local copies encrypted, with export/restore and integrity/conflict checks; never include account sessions, API hashes, or bot tokens in ordinary backups.


## Usage time and Focus mode
- Local foreground-only usage tracking with configurable daily limits (15 minutes through 4 hours, including one hour), remaining-time display, a five-minute warning, and a voluntary break or five-minute continuation prompt at the limit.
- 25-minute focus sessions with an optional five-minute break prompt.
- Daily counter resets automatically at local midnight; user can reset today's counter manually.
- No cloud service, background tracking service, OS-level usage-access permission, forced lockout, or account/network dependency. Tracking is limited to Dictator_gram activities while the app is foregrounded.
