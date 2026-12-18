# Dictator_gram — Product Specification

**Version:** 1.2  
**Status:** Owner-approved product direction; implementation and validation in progress  
**Platform:** Android  
**Network:** Official Telegram network

## Product vision
Build a full-featured personal Telegram client with an independent Dictator_gram identity. Learn from the interaction patterns and customization depth of Telegram X, Telegram Plus, Telegram Gold and similar clients, while retaining the approved Dictator_gram feature set. These are design references, not source-code or trademark reuse targets.

## 1. Visual identity and accessibility
- Distinct Dictator_gram interface, not merely a recolored stock client.
- Dark Luxury direction: charcoal/black foundation with restrained crimson and electric-blue accents.
- Arabic RTL and English support.
- Customizable navigation, density, typography, themes, and chat appearance.
- Reduced-motion and low-resource presentation options.

## 2. Accounts
- Support more than three accounts, subject to Telegram API/session constraints.
- Fast switching without losing current chat context.
- Open the same group or channel using a selected signed-in account.
- Clearly identify the active sending account before sending.
- Per-account display, theme, folder, and search settings; notification feature work is excluded.
- Never expose or export session credentials.
- Add a clearly labeled **Delete Telegram Account** entry in Settings/Account. Tapping it opens Telegram's official account-deletion page directly at `https://my.telegram.org/auth?to=delete` in the system browser; the app must explain that final deletion and authentication happen on Telegram's official website, not inside Dictator_gram. Do not collect the login code/password or attempt account deletion in-app.

## 3. Stories
- Improved story composer and privacy controls.
- Local Story Vault for selected story media.
- Local archive, tags, folders, and search.
- Viewer and interaction history for as long as Telegram provides the relevant data.
- Distinguish a locally archived copy from a story still published on Telegram.
- No promise of unlimited server-side story lifetime or permanent viewer data unless Telegram supports it.

## 4. Reactions
- Customizable quick-reaction bar and favorites.
- Clear display of reactions and counts.
- Multiple reactions on one post only where Telegram's current API, chat settings, and server accept them.
- Do not simulate server-side reactions locally.

## 5. Chat category tabs and custom lists — required behavior
- Provide top-level conversation tabs for **People**, **Groups**, **Bots**, and **Channels**.
- Allow the owner to create custom tabs/lists with a user-defined name and chosen conversations, and to rename, reorder, edit, and delete those custom lists.
- Keep list membership and tab preferences persistent locally and synchronized only where the underlying Telegram folder/list API supports it.
- Do not duplicate or lose conversations when switching filters; filters must not change membership or server-side state.
- Define clear behavior for chats that could fit multiple categories and for channels/groups with bot admins.

## 6. Saved Messages and message organization — required behavior
- In Saved Messages, allow pinning/bookmarking individual saved messages for quick access.
- Support user-defined categories/folders or tags for saved messages, with search and filtering.
- Support multi-select, **Select All**, and **Copy All** for the currently selected messages.
- Copy All must copy readable message text in a predictable order; explain when media, formatting, or unsupported content cannot be copied to the clipboard.
- Selection actions must be scoped to the current visible/filter result unless the user explicitly chooses all saved messages.
- Keep these local organization features from changing or deleting the original Telegram messages.

## 7. Chats, groups, and productivity
- Custom chat appearance, gestures, navigation, folders, and pinned-item organization where supported.
- Advanced search by sender, date, content type, and links.
- Cross-account search only over content accessible to signed-in sessions.
- Scheduled messages where supported.
- Translation, voice transcription, reminders, saved-message tools, and link/file extraction.
- Personal filters for noisy chats and senders.

## 8. Blocked users list — required behavior
- The default **Blocked Users** screen must display blocked human user accounts only.
- Blocked bots must not appear in that default people list.
- Hiding bots from the people list must never unblock them or change their server-side block status.
- Bot blocks remain effective and are managed separately in a dedicated **Blocked Bots** view/settings entry if the API exposes enough information.
- If Telegram does not expose a reliable bot/human classification for an entry, do not guess: show it in an explicitly labeled **Unclassified** section or preserve the upstream safe behavior until classification can be verified.
- Add tests covering people, bots, unknown account types, and unchanged block state.

## 9. Privacy and security
- App lock and optional per-folder or per-chat local lock.
- Hide message previews and sensitive local content.
- Spam and unknown-sender filtering.
- Suspicious-link warnings using transparent, privacy-conscious checks.
- Encrypted local library and backups.
- Secure storage for credentials and session data.
- Do not silently upload private chats. AI processing of Telegram-originated content remains disabled unless the applicable Telegram terms are authoritatively clarified.

## 10. Downloads and storage
- Unified download queue with pause/resume when supported by the underlying transfer implementation.
- Concurrency and media auto-download controls.
- Cache and storage inspection by category/chat.
- Safe cleanup that never deletes user files without confirmation.
- Bounded resource use and clear download status.

## 11. Notifications — excluded by later owner decision
- No notification-center, notification-history, quiet-hours, notification-diagnostics, per-account notification enhancement, push, or Firebase implementation.
- Retain upstream baseline notification compatibility only if required for core Telegram operation; no project work is allocated to notifications.

## 12. Dictator AI
- AI features may operate only on data sources and use cases permitted by applicable platform terms.
- Do not process Telegram-originated chat content with AI/ML while the current Telegram API Terms restriction remains unresolved.
- No mandatory paid provider; never silently upload private content.
- Non-Telegram user-provided content may be evaluated separately with explicit consent.

## 13. Local library and backups
- Save selected messages and media locally.
- Folders, tags, search, and offline access.
- Encrypted backup and restore with integrity checks.
- Respect Telegram export and API access limits.
- Do not represent local copies as cloud-synced or server-published content.

## 14. Control center and performance
- Dictator Control Center for accounts, stories, privacy, themes, downloads, local library, workspace, backups, and storage; exclude notifications.
- Activity dashboard with privacy-conscious local metrics.
- Performance Mode for low-RAM devices: reduced animations, controlled media preloading, bounded caches, and minimized background work.

## Acceptance principles
- Feature parity inspiration must not remove any approved Dictator_gram feature.
- Every feature needs feasibility notes, implementation tests, and known-limitations notes.
- No unverified claims.
- No paid services or feature removals without explicit approval.
- Preserve Telegram's server-side rules and security semantics.

## 15. Dictator Workspace — personal organization
- Provide a local-first workspace for messages the owner chooses to keep track of, important links/files, notes, and reminders.
- Allow notes and reminders to be associated with a conversation without modifying the original Telegram message.
- Support search, folders, tags, pinning, and offline access for locally saved items.
- Clearly distinguish local notes/copies from Telegram messages and cloud-synced content.
- Never silently upload workspace content; protect it with the app's local security and backup controls.

## 16. Theme Studio and customization depth
- Provide a Theme Studio for app-wide and per-chat colors, backgrounds, typography, message bubbles, density, and navigation appearance.
- Allow saving, previewing, importing/exporting, and switching user-created themes where technically safe.
- Preserve readable contrast, Arabic RTL layout, accessibility, and reduced-motion options.
- Never imitate another client's trademarks, logos, or proprietary assets.

## 17. Smart search and message tools
- Build one search entry point across accessible chats and signed-in accounts, with filters for sender, date range, media/file type, links, and conversation.
- Provide clear search scope and account indicators; do not imply results include chats the active account cannot access.
- Add message reminders, reusable text templates, selective text copying, link/file extraction, and scheduled sending where supported.
- Make destructive or externally visible actions explicit and reversible where Telegram permits; show confirmation for bulk actions.
- Translation and transcription must be optional, disclose processing destination, and remain disabled for Telegram-originated content while the applicable AI/ML restriction is unresolved.

## 18. Common Telegram pain-point remedies
These are product requirements, not claims that the Telegram server can be overridden. Every remedy must identify whether it is local-only, API-supported, Android-dependent, or server-controlled.

### 18.1 Notification work — excluded
- No new notification controls, quiet hours, history, diagnostics, or push/Firebase work. This later owner decision supersedes the earlier pain-point draft.
- Offer digest/mute presets for noisy groups and channels, without silently changing Telegram's server settings.

### 18.2 Spam, scams, and unwanted contact
- Add configurable filters for unknown senders, repeated messages, suspicious links, and obvious spam patterns.
- Offer safe previews and warnings before opening suspicious links; never auto-open links or upload message contents to an external scanner without consent.
- Provide quick access to Telegram's native report/block controls. Do not claim to identify every scam or bypass Telegram's anti-spam systems.

### 18.3 Clutter, noisy chats, and channel overload
- Provide custom tabs/lists, smart local filters, per-chat mute presets, priority conversations, unread-only views, and a clean inbox mode.
- Make archived, muted, pinned, and unread states easy to understand; do not move or archive chats on the server without an explicit action.
- Allow users to hide selected interface sections locally while keeping the underlying chats intact.

### 18.4 Weak search and hard-to-find information
- Provide Universal Search filters, recent searches, saved filters, and a clear current-account/current-chat scope.
- Index only data the signed-in session can access; keep local indexes protected and provide a way to clear them.

### 18.5 Storage growth and confusing downloads
- Provide a storage dashboard by media type and chat, cache-size visibility, configurable auto-download, download queue controls, and safe cleanup previews.
- Separate disposable cache from user-saved files; require confirmation before deleting user content.
- Support pause/resume and background continuation only where Android and the underlying Telegram transfer implementation permit.

### 18.6 Multi-account confusion
- Keep account identity visible in the account switcher and before sending; provide per-account folders, display preferences, and search scope.
- Prevent accidental sends from the wrong account with an optional confirmation or account-color indicator.
- Keep account sessions isolated and never expose session files or credentials.

### 18.7 Accidental sends, edits, deletes, and forwarding
- Provide an optional send confirmation for selected chats, a short configurable undo window only where the client can safely cancel before transmission, and clear edit/delete scope prompts.
- Before forwarding, show destination and account; expose privacy/attribution options only when Telegram supports them.
- Never promise recall or undo after the server has accepted an action.

### 18.8 Group and channel administration friction
- Add quick access to available moderation tools, member/admin context, report/block controls, and local moderation notes.
- Offer configurable local views for mentions, replies, pinned posts, and pending admin attention where API data exists.
- Respect the current user's role and Telegram permissions; do not bypass slow mode, admin rights, membership restrictions, or server moderation.

### 18.9 Media and conversation usability
- Offer consistent media galleries, file-type filters, playback speed and picture-in-picture only where Android/media components support them, and clear controls for autoplay and preload.
- Add optional compact/comfortable chat density, font scaling, one-handed reachability, and accessible touch targets.
- Keep media loading bounded and offer a data-saver mode for limited connections.

### 18.10 Connectivity, battery, and low-end device performance
- Provide a connection/status panel, retry controls for failed transfers, data-saver mode, bounded caches, reduced animations, and controlled background work.
- Avoid repeated polling and unnecessary wakeups; use pagination and batch operations.
- Explain when an issue is caused by connectivity, Android restrictions, Telegram servers, or the device rather than presenting a false fix.

### 18.11 Contact and privacy discomfort
- Provide transparent controls and explanations for local contact syncing, contact suggestions, profile/preview visibility, app lock, and sensitive-content hiding where supported.
- Do not scrape users by username/phone, expose hidden phone numbers, or infer private account data.
- Keep local-only privacy controls distinct from Telegram account privacy settings.

### 18.12 Accessibility, language, and interface consistency
- Ensure Arabic RTL and English layouts, scalable text, screen-reader labels, contrast options, reduced motion, and consistent navigation.
- Avoid sudden layout changes and preserve user-selected appearance across updates.
- Provide a compact mode for small screens without hiding essential actions.

### 18.13 Reliability and user trust
- Add clear empty, loading, offline, retry, and error states; never show success before the server confirms an operation.
- Protect drafts against accidental loss where feasible and clarify whether drafts are local or server-synced.
- Provide a privacy-conscious diagnostics screen and exportable non-sensitive bug report; redact tokens, phone numbers, message bodies, and session data by default.
- Use regression tests for account switching, identity safeguards, downloads, bulk selection, privacy controls, and server-state invariants.

## 19. Dictator Control Center and Activity Dashboard
- Centralize account, privacy, theme, storage, download, workspace, local library, backup, and performance settings in a searchable Control Center.
- Provide a local activity dashboard for relevant app actions and resource/storage trends without creating invasive behavioral tracking.
- Make all metrics understandable and allow clearing local history.

## 20. Performance and compatibility requirements
- Treat low-RAM Android phones as a first-class target: bounded caches, lazy loading, pagination, reduced animation, controlled media preloading, and minimal background work.
- Provide data-saver and battery-conscious presets.
- Test on Android 13 and a low-resource device profile; record memory, startup, scrolling, and download behavior.
- Features that depend on Telegram API, server permissions, Android OS, or device-vendor behavior must expose graceful fallbacks and documented limitations.

## 21. Feasibility and trust labels
For every feature, document its execution boundary:
- **Local:** works entirely on-device and does not change Telegram server state.
- **Telegram API/server:** requires official API support and server acceptance.
- **Android/device:** depends on OS permissions, background execution, or hardware.
- **External/policy-gated:** requires an explicitly approved provider or policy clarification.
Do not advertise a feature as available until its implementation and relevant tests pass.



## 22. Consolidated approved additions — authoritative register
See **APPROVED_FEATURES.md** for the complete owner-approved feature register and acceptance gate. This register supersedes conflicting older draft language where the owner later narrowed scope.

### 22.1 Bot accounts and multi-bot fleet
- Add multiple owner-controlled bot accounts using Bot Tokens; encrypt tokens locally and never print them in logs.
- Provide a bot/user identity switcher and a unified inbox that clearly labels which account received each message and sends from that exact identity.
- Add Smart Operations Center, bot fleet selection/groups, saved commands/tasks, per-bot result reporting, rate limiting, duplicate prevention, and immediate stop.
- Enforce Bot API vs MTProto capability boundaries. Only supported, authorized operations may execute; no spam, fake engagement, or user-account impersonation.

### 22.2 Session manager and backup
- Show active personal-account sessions/devices and revoke only via supported official Telegram methods.
- Encrypted local backup/restore for selected settings, themes, lists, and workspace data with integrity checks. Never include credentials/tokens by default.

### 22.3 Channel reactions and contextual stickers
- Provide a channel reaction manager for channels the owner administers, using official Telegram standard/custom-emoji reaction types and the official server method. Confirm server acceptance and verify from an independent official client.
- Add an Add Sticker/custom sticker picker and a sticker action beside messages for contextual use.
- A custom emoji may be a valid official reaction when Telegram accepts its custom-emoji document ID; ordinary arbitrary sticker files cannot be forced into official reaction slots. Respect Premium, sticker-pack, channel boost, permission and server restrictions. Local-only decoration must never be represented as a server reaction.

### 22.4 Bio, captions, and deletion
- Allow longer bio drafting in the local editor; server-side Telegram limits remain authoritative. Offer local-only extended profile note if rejected.
- Smart Caption must preserve overflow text and offer a previewed follow-up send instead of silent truncation; respect server caption limits.
- Settings account deletion shortcut opens https://my.telegram.org/auth?to=delete; final deletion stays on Telegram's official website.

### 22.5 Privacy / Anti-OSINT
- Add local privacy hardening, app lock, protected local metadata, encrypted local data and safe diagnostics.
- Keep the public username visible. Do not claim the app can hide membership in public Telegram groups/channels from external OSINT bots or override Telegram server visibility.

### 22.6 Explicit scope exclusion
- Owner explicitly excluded notifications from project effort. Do not implement new notification center, notification enhancements, diagnostics, push/Firebase work or notification history. Baseline upstream notification code may remain if required by upstream app stability.



## 23. Restored earlier approved scope and precedence

The owner-approved v1.1 direction also includes Dictator AI (within policy limits), a local library, Conversation Backup, Dictator Control Center, Activity Dashboard, and the complete common Telegram pain-point remedies. The authoritative detailed list and acceptance rules are in `APPROVED_FEATURES.md`.

**Precedence rule:** later explicit owner decisions override earlier drafts. Therefore the former Section 11 Notifications and all notification requirements in Sections 18 and 19 are cancelled: no notification center, quiet hours, notification history, per-account notification controls, notification diagnostics, push/Firebase integration, or notification enhancement work. Retain only upstream baseline compatibility if required for core operation. The Control Center must not include notification features.

Dictator AI remains an approved product direction for permitted user-provided/non-Telegram content and assistant utilities. AI/ML processing of Telegram-originated messages/media remains blocked until authoritative policy clearance. The local library and Conversation Backup must be local-first, encrypted, explicitly selected, integrity-checked, and clearly distinguished from Telegram cloud data.

## 23. In-Group Quick Account Switcher
- In a group conversation, tapping the current user's own message avatar/name (or a dedicated identity chip beside the composer) opens a compact picker of already signed-in personal accounts.
- Selecting an account that is already a member of the group switches the active session and returns to the same group, preserving scroll position and the current draft. The user can then reply/send from that account without leaving the conversation for the global account menu.
- The active sending account must remain clearly visible beside the composer and in the send confirmation/preview. Sending must use the selected account's real Telegram session and identity.
- Only show eligible signed-in accounts; if an account is not a group member or lacks access, explain why it cannot send there. Do not silently join it, impersonate another identity, or bypass group restrictions.
- Preserve per-account session isolation, permissions, drafts, and settings. Switching back restores that account's own draft and context.
- Keep a one-tap route to the full account manager for adding/removing accounts; this quick picker is for switching among existing sessions, not account creation.
- Acceptance tests: two owned accounts in the same group; confirm sender identity from an independent official Telegram client; non-member account fallback; draft/scroll preservation; reply-to correctness; rapid repeated switching; Arabic RTL and small-screen layout.
- Boundary: Local UI/session selection using official Telegram account sessions; group membership and sending remain Telegram API/server-controlled.
- Status: OPEN until implemented and tested.


## 24. Dictator Bot Fleet — owner-approved configuration (2026-12-18)
- Provide a unified Bot Fleet control center for multiple owner-controlled Telegram bots authenticated with BotFather Bot API tokens. A bot token is not a personal Telegram account login/session and must never be presented as one.
- **Capacity: unlimited in product terms.** Do not impose an arbitrary fixed bot-count cap. Practical limits remain device resources, Telegram Bot API limits, and safe operational limits. Use paginated/virtualized lists, lazy loading, bounded polling, and per-bot enable/disable to protect low-RAM devices.
- Bot Vault: validate tokens using the supported Bot API identity check; store tokens encrypted at rest with Android Keystore-backed protection; redact them from logs, crash reports, diagnostics, and UI after save. Support replacing/disconnecting tokens and explain revocation/rotation. Do not transmit tokens to third parties without separate explicit approval.
- Fleet dashboard: show bot identity, validity/status, assigned groups, membership presence, and missing permissions. Each bot must be explicitly added to a group or use a supported Telegram guest interaction; joining a group with the human account must not silently add bots.
- Per-group profiles: configure eligible bots, supported commands/replies, message sending, reactions, cooldowns, and pause state independently for each group and bot.
- **Sending supports both modes:** (A) manually select one or more bots for each composed message; (B) configure a per-group bot preset. Both modes require a clear preview of the destination and each bot identity, followed by explicit confirmation before sending. Show per-bot results and allow retry only for failed sends.
- **Reactions support both modes:** (A) manually choose target message, supported reaction, and one or more bots; (B) optional reaction-follow mode that mirrors the owner's own reaction only when Telegram delivers the required update and the bot has the necessary administrator permission and update configuration. Reaction-follow is OFF by default and separately enabled per bot/group. Do not mirror bot-originated reactions or create repetitive engagement.
- Include an emergency stop, activity ledger, duplicate prevention, rate/cooldown limits, health checks, templates, command shortcuts, group presets, and encrypted configuration backup excluding plaintext credentials.
- Never promise that bots can automatically accompany the user into every group, read every message, act without permissions, use paid reactions, evade limits, impersonate human accounts, or perform mass/repetitive engagement. No unsolicited bulk messaging or hidden activity.
- Keep all operations transparent and owner-controlled. No mandatory paid membership/service is authorized by this scope.
- Acceptance: large-fleet performance on the target low-resource Android device; encrypted token storage and log redaction; group membership/permission handling; explicit preview/confirmation; both message modes; both reaction modes; emergency stop; rate limits; per-bot error handling; independent verification of actual bot identities and server-side outcomes.
- Status: APPROVED FOR SPEC/PLAN ONLY; implementation has not started and requires the owner's subsequent approval after reviewing the updated SPEC and PLAN.


## 25. First-run onboarding and required community membership — 2026-12-18
- First launch presents a branded Dictator_gram welcome/onboarding screen with a concise feature tour and a prominent join-channel action for the owner's official channel: https://t.me/Dictator_channel2.
- Access to the main app is gated until membership is verified, as explicitly requested by the owner. Show clear states: not joined, checking, verified, offline/retry, and verification service unavailable. Never claim membership was verified when the service is unreachable.
- Membership verification must be server-side through a Telegram bot that is an administrator of the channel and has the required permission to inspect member status. Never embed the bot token in the APK. The app must not pretend a local button click proves membership.
- The verification design must minimize personal data, explain what is checked, avoid collecting Telegram login codes/passwords, and provide a retry path. Decide and document whether verification is one-time or periodically rechecked before implementation; do not unexpectedly lock out an already verified user during a service outage.
- If no secure verification backend and administrator bot are configured, only a clearly labeled non-enforcing preview can be shipped; do not ship a fake mandatory gate.

## 26. Command Center and productivity features — 2026-12-18
- Dictator Command Center: one dashboard for accounts, bot fleet, groups, workspaces, saved lists, backups, storage, and shortcuts. Notifications remain excluded.
- Workspaces: separate local-first spaces (work, study, projects, friends) with independent saved references, folders, tags, notes, and search. Never silently move or mutate Telegram chats.
- Clipboard Manager: encrypted local snippets, copied links/text, favorites, search, and manual clear controls. Do not read the system clipboard continuously or upload it.
- Privacy Profiles: local privacy presets for app lock, hidden previews, private workspace protection, and quick concealment of sensitive local UI. Do not claim to hide public Telegram membership or usernames from external lookup tools.
- Message Studio: reusable templates, formatting helpers, draft staging, and scheduling only where official Telegram capabilities support it. Always preview and confirm the selected sending account before sending.
- Smart Storage: inspect cache/media usage, identify large and duplicate local files where safely detectable, protect user-selected files, and require confirmation before deletion.
- Safety refinements: wrong-account warning, pre-send review, draft recovery, and Undo only for a locally cancellable pending action; never promise recall after Telegram has accepted a message.

## 27. Update and source-delivery architecture — 2026-12-18
- Preserve a pinned, reproducible Telegram upstream source baseline and the Dictator_gram overlay as versioned source. Do not silently build against a moving upstream master branch.
- Separate source acquisition, dependency caches, compilation, artifact publication, and user-device update delivery. Documentation-only commits must not trigger APK builds.
- Cache the pinned source checkout and Gradle/Android build dependencies on GitHub Actions; restore the cache before fetching only the missing source revision. Cache eviction or cache misses must fall back safely to a clean checkout. Never assume GitHub-hosted runners retain a workspace between jobs.
- Build only when app code, build scripts, dependencies, or workflow inputs change. Changes to SPEC/PLAN/project notes alone must not start a full Android build.
- Publish a signed update manifest containing package ID, version code/name, minimum supported version, artifact URL, full artifact SHA-256, release notes, and optional delta metadata. Verify manifest and artifact integrity before offering installation.
- Prefer small remote configuration/content packs for changes that do not require native code. Native Java/Kotlin/resources/native-library changes still require a new Android package.
- Evaluate binary delta packages only as an optimization: generate against an exact prior signed APK, verify the base APK hash and target hash, apply atomically, validate the resulting APK signature/package/version, and fall back to the full APK on any mismatch. Never apply arbitrary executable patches.
- Android's normal package installer remains responsible for installation. The app can notify, download, verify, and launch the installer, but cannot promise silent unattended installation on ordinary non-managed Android devices. User confirmation may be required.
- Keep the existing application ID and signing identity stable. Never generate or rotate the signing key without explicit owner approval. Maintain a recoverable full-APK fallback and preserve local user data.
- No update is released merely because CI compiled: require APK signature/hash checks, install/upgrade test from the previous accepted build, data-preservation test, runtime smoke test, and release notes.


## 28. Dictator Saved Vault — categorized resilient archive (2026-12-18)
- Upgrade Saved Messages organization into a local-first library called Dictator Saved Vault, while preserving the Telegram Saved Messages experience and avoiding destructive changes to Telegram cloud data.
- Users can create, rename, reorder, archive and delete custom collections (examples: Programming, Experiments, Books, Links). Each collection supports a user-selected emoji/icon and optional pin/favorite status.
- Users can assign a saved message, link, file or supported media reference to one or more collections; support multi-select and bulk assignment. Opening a collection shows only its assigned items, with search, sort, pinning, copy/share and select-all actions where supported.
- Store collection metadata, tags, pins and app-owned saved-item references in the local encrypted database. Where content must remain available after the source message disappears, provide an explicit "Save a copy to Vault" action and explain storage/size implications; do not silently duplicate large media.
- Provide encrypted export/backup and restore so a user can recover the app-owned Vault after device replacement, app reinstall, Telegram account ban, or loss of access to the Telegram account. Backups must be user-controlled, integrity-checked, and protected by a user-held recovery secret or equivalent secure mechanism; never store plaintext credentials or Telegram login codes.
- Keep the Vault logically separate from Telegram cloud Saved Messages. Do not claim that a deleted Telegram account or Telegram's server-side Saved Messages can be restored by Dictator_gram. Only data already copied into the app-owned Vault and included in a valid backup can be restored.
- For a banned account, the app may allow access to locally available Vault data and restore a valid backup, but must not bypass Telegram restrictions, impersonate the account, or promise access to cloud messages.
- Add clear empty, missing-media, corrupted-backup, wrong-password and partial-restore states. Restore should merge or preview conflicts rather than silently overwrite existing Vault content.
- Acceptance tests: create and emoji-label collections; pin/unpin; assign one item to multiple collections; search/filter; bulk assign/copy; export, reinstall and restore; restore with a different Telegram login; simulate banned/deleted account while verifying that only backed-up app-owned content is recovered; validate backup integrity and wrong-secret rejection.


## 29. Optional email-based Vault export — lightweight, no custom server (2026-12-18)
- Do not implement automatic per-message email delivery. A normal Android app cannot silently send email through the user's mail account without a mail-provider integration/backend or user-mediated mail-client action; embedding SMTP credentials or mail-provider secrets in the APK is prohibited.
- Provide a simple user-initiated "Back up to email" action from Dictator Saved Vault and Settings. It exports a portable encrypted archive of app-owned Vault collections, metadata, and selected saved copies, then opens the user's installed email app with a prefilled recipient (if configured), subject, and archive attachment. The user must review and press Send.
- Do not send every newly typed or received message to email. Do not automatically include private Telegram chats, account sessions, credentials, or content that the user has not explicitly saved to the Vault and selected for export.
- Let the user optionally save a backup email address locally as a convenience only; it is not proof of identity or account recovery and does not authenticate the user. No email verification or account-linking claim unless a separate secure provider flow is later approved.
- Encrypt the archive before handing it to the mail app. The recovery password/key must be chosen or retained by the user and must not be included in the same email as the encrypted archive. Warn about attachment-size limits; offer split/export-to-file fallback when too large.
- Keep this feature optional, manual, low-maintenance, and serverless. If encrypted archive creation or Android mail-client attachment sharing cannot be implemented reliably, omit the feature rather than adding a backend or complex email integration.
