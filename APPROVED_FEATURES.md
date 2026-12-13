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

## Release acceptance gate
For each feature: record execution boundary (Local / Telegram API-server / Android-device / External-policy-gated), implementation commit, test case, result, known limitations, and device/API evidence. Critical server-backed features must be tested with an independent official Telegram client/account. Build success alone is not feature acceptance. Any unimplemented item remains visibly OPEN; release cannot be described as complete while an approved required item is missing.
