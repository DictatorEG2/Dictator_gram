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
- Provide a clearly separated Dictator AI assistant inside the existing app, with provider-neutral configuration for compatible HTTPS chat-completion APIs.
- The user supplies the endpoint, model name, and API key; no provider key is embedded in the APK and no paid provider is mandatory.
- Encrypt provider configuration and API keys at rest using Android Keystore-backed AES-GCM; never log secrets or include them in diagnostics/backups by default.
- Only text deliberately entered or pasted into the Dictator AI prompt may be sent, and only after the user explicitly presses Send. Disclose the selected endpoint before submission.
- Do not read, import, summarize, index, classify, translate, transcribe, train on, or otherwise process Telegram-originated chats, messages, media, contacts, or sessions while applicable Telegram API restrictions remain unresolved.
- No silent uploads, no automatic chat analysis, and no AI action that sends or changes Telegram messages. Non-Telegram user-provided files/text and assistant utilities may be added separately with explicit consent and policy review.
- If policy clearance is later obtained, re-evaluate Telegram-content use cases; do not silently enable them.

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



### 22.7 In-group personal-account quick switcher
- In a group, tapping the owner's own avatar/name/message opens a selector of the owner's already signed-in personal accounts.
- Selecting an account opens the same group as that account only if it has access, visibly changes the active sender identity, and preserves draft/reply/scroll/group context where possible.
- This is account switching, not impersonation. Bot API identities remain separate and cannot act as personal user accounts.

### 22.8 Dictator Saved Vault
- Upgrade Saved Messages with a local-first Vault: custom collections, names, icons/emojis, tags, pins/favorites, reorder/archive, search, bulk assignment, Select All, and Copy All.
- Allow an explicit “Save a copy to Vault” action for selected files/media; warn about storage and distinguish copied content from a reference to a Telegram message.
- Encrypt local data and provide encrypted export/restore, integrity validation, conflict preview/merge, and recovery-key handling.
- A local backup is not Telegram cloud storage and must not bypass Telegram bans, restrictions, or server-side deletion.

### 22.9 First-launch channel membership gate
- Show a branded first-launch welcome screen with a Join action for https://t.me/Dictator_channel2.
- The approved gate requires server-side membership verification by an authorized bot/admin; a local button tap is never proof.
- Keep bot tokens server-side, never ask for login codes/passwords, and expose not-joined/checking/verified/offline-retry/service-unavailable states.
- Do not falsely verify membership or lock an already verified user during transient outages. If secure verification is not configured, use a clearly labeled non-enforcing preview.

### 22.10 Manual encrypted email export
- Add a user-triggered backup-to-email flow for explicitly selected local Vault/workspace data: create an encrypted archive and open the Android mail app with an attachment where supported.
- The user must review and manually send. No per-message automatic email, silent mail sending, SMTP credentials in the APK, or server upload.
- Keep the recovery key separate from the email destination; handle attachment limits and retain local export as fallback.


## 23. Restored earlier approved scope and precedence

The owner-approved v1.1 direction also includes Dictator AI (within policy limits), a local library, Conversation Backup, Dictator Control Center, Activity Dashboard, and the complete common Telegram pain-point remedies. The authoritative detailed list and acceptance rules are in `APPROVED_FEATURES.md`.

**Precedence rule:** later explicit owner decisions override earlier drafts. Therefore the former Section 11 Notifications and all notification requirements in Sections 18 and 19 are cancelled: no notification center, quiet hours, notification history, per-account notification controls, notification diagnostics, push/Firebase integration, or notification enhancement work. Retain only upstream baseline compatibility if required for core operation. The Control Center must not include notification features.

Dictator AI remains an approved product direction for permitted user-provided/non-Telegram content and assistant utilities. AI/ML processing of Telegram-originated messages/media remains blocked until authoritative policy clearance. The local library and Conversation Backup must be local-first, encrypted, explicitly selected, integrity-checked, and clearly distinguished from Telegram cloud data.

## 24. Private-chat reaction and sticker filtering
- Add a dedicated local filter manager for private chats. A long press on a reaction or sticker should offer a clear “Hide this reaction”, “Hide this sticker”, or “Block this sticker pack” action, plus an undo path.
- Support blocking a specific reaction emoji such as 🔥 from the local reaction display and picker. Support blocking a single sticker and an entire sticker set from local message rendering, picker, and suggestions.
- Provide global private-chat defaults and per-chat overrides. Explicit allowlist exceptions override a broader blocked-pack or blocked-reaction rule.
- Store filter rules locally and persist them across restarts. Show blocked items in searchable management lists with scope and restore controls.
- Identify sticker packs using Telegram sticker-set metadata, not visual similarity. Keep sticker filters separate from standard/custom-emoji reaction filters.
- When hiding an incoming sticker, retain a readable placeholder/collapsed item so the conversation layout and message context remain understandable.
- This is a client-side presentation/selection filter only. It cannot remove a reaction/sticker from Telegram's server-side message, stop another participant from sending it, or affect what other clients display. Do not claim otherwise.
- Acceptance tests: block 🔥 and confirm it disappears from this app's relevant local UI; block one sticker and a complete pack; test allowlist and per-chat precedence; restart and verify persistence; restore rules; confirm an independent official Telegram client still displays the original server content.

## 25. Local sticker and reaction usage statistics
- Add a Settings destination for local sticker/reaction usage analytics with Today, Last 7 days, Last 30 days, and All time ranges, and a Private chats / Groups scope filter.
- Count only successful outgoing sticker sends and standard/custom-emoji reactions performed through this app. Increment only after the relevant Telegram send/reaction operation is accepted; exclude failed, cancelled, and pending operations.
- Never count received content as the owner's usage, and never claim to know historical usage from another Telegram client/device or before this installation recorded events.
- Show the most-used sticker pack, top 10 packs, top stickers within a selected pack, and most-used reaction emoji in separate sections.
- Resolve sticker-pack identity from Telegram sticker-set metadata; place unavailable metadata in an explicit Unknown/Unattributed group rather than guessing.
- A pack detail view may link to local sticker filter management (block/allow), but statistics must not mutate filter rules automatically.
- Keep all metrics on-device. Persist only minimum event metadata (event type, sticker/reaction identifier, pack identifier when known, timestamp, and private/group scope); do not retain message bodies/media or upload analytics.
- Provide a confirmed reset. Use device-local calendar boundaries for date-range selection and handle timezone changes without rewriting original event timestamps.
- Keep aggregation and detail queries bounded and efficient for low-memory Android devices.
- Test event success/failure boundaries, received-vs-sent separation, sticker/reaction separation, private/group scopes, custom emoji, unknown pack metadata, date ranges, rankings, reset, and persistence.
