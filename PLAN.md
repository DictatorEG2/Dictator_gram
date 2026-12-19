# Dictator_gram — Implementation Plan

**Status:** Full scope reconciled; implementation incomplete. Build #34 succeeded for the current feature overlay; no feature-complete APK exists.  
**Workflow:** SPEC → PLAN → BUILD → TEST → REVIEW → SHIP

## Product direction
Create a personal Android Telegram client inspired by the usability, speed, customization, and feature depth of Telegram X, Telegram Plus, Telegram Gold, and similar clients. Keep the independent Dictator_gram identity and preserve every approved Dictator_gram feature. Inspiration does not mean copying another app's branding or assuming its private implementation.

## Phase 0 — Source and build foundation
- Use the official Telegram Android source with recursive submodules.
- Keep upstream source pinned to a reviewed commit for reproducible builds before release.
- Maintain license notices and third-party attributions.
- Keep app identity separate: Dictator_gram name, custom icon, own package ID.
- Build through GitHub Actions so the user's phone does not need to compile the source.
- First deliverable: a debug APK artifact, verified by an actual successful workflow run and SHA-256.
- Do not replace or generate a release signing key without explicit approval.
- Keep all work on `phase-0/source-audit`; do not merge to `main` without approval.

## Phase 1 — Full independent UI foundation
- Replace the stock visual presentation progressively with a coherent Dictator_gram design system.
- Dark Luxury palette, Arabic RTL/English, responsive layouts, accessible controls.
- Rework navigation, chat list, chat screen, profile, settings, and account switcher.
- Borrow interaction ideas from Telegram X/Plus/Gold without copying branding/assets.
- Keep performance suitable for low-RAM Android devices.

## Phase 2 — Conversation tabs and Saved Messages
- Add People, Groups, Bots, and Channels tabs.
- Add custom user-named conversation lists with membership editing, reordering, rename, and delete.
- Add Saved Messages pin/bookmark controls, folders/tags, and search.
- Add multi-select, Select All, and Copy All with explicit selection scope and clipboard tests.
- Verify filters do not mutate Telegram chat membership or message state.

## Phase 3 — Core client and accounts
- Preserve reliable Telegram login, sessions, chats, groups, channels, and media; no new notification feature work.
- Multi-account support and fast account switching.
- Explicit active-account selection before sending.
- Per-account settings and session isolation tests.

## Phase 4 — Block list and privacy
- Default Blocked Users screen displays human accounts only.
- Blocked bots stay blocked but are hidden from the human list; manage them separately when the API exposes reliable classification.
- Never guess account type; provide an Unclassified fallback.
- App lock, local chat/folder lock, preview hiding, spam filtering, and suspicious-link warnings.
- Test that list filtering never changes actual block status.

## Phase 5 — Stories, reactions, and chat customization
- Story composer improvements and local Story Vault.
- Viewer history only while Telegram makes it available.
- Reaction favorites and custom quick-reaction bar within server rules.
- Chat customization, folders, gestures, and navigation.

## Phase 6 — Search, productivity, and downloads
- Advanced and cross-account search over accessible content.
- Download manager, pause/resume where supported, concurrency and storage controls.
- Translation, transcription, reminders, scheduling, and message tools where supported.

## Phase 7 — Local library and permitted AI
- Encrypted local library and backups.
- Do not use AI/ML on Telegram-originated content while the current Telegram API Terms restriction remains unresolved.
- Non-Telegram user-provided content may be evaluated separately with explicit consent.
- No mandatory paid provider or silent upload.

## Phase 8 — Control center and performance
- Dictator Control Center, Theme Studio, and local activity dashboard.
- Low-resource mode: reduced animation, bounded cache, controlled preloading, minimal background work.
- Profile on low-end Android hardware.

## Phase 9 — Verification and personal APK
- Unit, integration, UI, regression, security, and performance tests.
- Verify login with the user's own app-specific API credentials; never ask for secrets in chat.
- Verify APK install, package identity, and update compatibility.
- Verify SHA-256 and signing; preserve any existing user-owned signing key.
- Ship the APK artifact to the owner only after successful tests and review.

## Engineering rules
- No removing approved features.
- No mandatory paid services without approval.
- No claim of completion without test evidence.
- No bypassing Telegram server-side restrictions.
- No merge to `main` without owner approval.
- Maintain `PROJECT_STATE.md` at each meaningful checkpoint.

## Current checkpoint
- Working branch: `feature/full-approved-scope` (based on `phase-0/source-audit`).
- GitHub Actions workflow and branding overlay exist; the branding-only APK is not accepted as product delivery.
- A narrow custom channel-reaction UI overlay is committed; it is not the full feature set.
- Full historical scope is consolidated in APPROVED_FEATURES.md. Build #34 succeeded and uploaded the feature-overlay APK; build success alone is not feature acceptance.
- Next task: implement the independent UI foundation and feature modules, then verify them individually.

## Phase 10 — Dictator Workspace and Theme Studio
- Implement local-first Workspace for saved references, links, files, notes, and reminders associated with conversations.
- Implement Theme Studio with preview, per-chat customization, import/export, accessibility, and RTL regression tests.
- Clearly label local data versus Telegram-synced data; protect workspace data and backups.

## Phase 11 — Telegram pain-point remediation
Implement the common-friction requirements in SPEC.md as independently testable modules:
1. Notification work is explicitly excluded by the owner; preserve baseline upstream compatibility only if required.
2. Spam/suspicious-link filtering and native report/block shortcuts.
3. Inbox decluttering, priority views, unread filters, and custom lists.
4. Universal Search filters, saved searches, and protected local indexing.
5. Storage dashboard, download queue, data saver, and safe cleanup preview.
6. Account identity safeguards and per-account settings.
7. Optional send confirmation, safe pre-transmission undo where feasible, and explicit edit/delete/forward scope.
8. Group/channel admin shortcuts constrained by Telegram roles and API permissions.
9. Media gallery/player controls, accessibility, compact mode, and one-handed usability.
10. Connection diagnostics, retry states, low-resource/battery profiles, and reliable draft handling.
11. Contact-sync transparency and local privacy controls.
12. Privacy-conscious diagnostics and redacted bug reports.

For each module:
- Mark each behavior Local, Telegram API/server, Android/device, or External/policy-gated.
- Implement the local safe subset first; do not fake server capabilities.
- Add unit/UI/regression tests and document unsupported cases.
- Do not add paid services or external processing without approval.

## Phase 12 — Integration, profiling, and acceptance
- Integrate Workspace, Theme Studio, Control Center, and pain-point modules without duplicating settings or background services.
- Profile startup, scrolling, memory, battery/background activity, storage, and download behavior on a low-resource Android profile.
- Test Arabic RTL/English, accessibility, offline/retry/error states, account isolation, privacy boundaries, and update compatibility.
- Review every feature against SPEC.md acceptance principles before personal APK delivery.



## Phase 13 — Consolidated additions and Telegram capability verification
- Implement bot-account storage and identity separation, unified inbox, Smart Operations Center, bot fleet, saved commands and redacted operation logs.
- Implement Session Manager using official session APIs; add confirmation and revoke-result handling.
- Implement official channel reaction management including custom emoji IDs where the channel/server accepts them; verify with a second official Telegram client.
- Implement sticker picker and contextual per-message sticker action; distinguish normal sticker replies from official reactions.
- Implement extended local bio editor with server-limit handling, Smart Caption overflow preservation, and official account-deletion shortcut.
- Implement Dictator Privacy Shield local protections and document the hard boundary around public-group membership visibility.
- Implement encrypted backup/restore with integrity checks and explicit exclusions for credentials.
- Add tests for each supported/unsupported state and every failure path.

## Phase 14 — UI rebuild and feature completeness
- Replace the stock upstream presentation with a distinct Dictator_gram interface across chat list, conversation, profiles, settings, accounts, and channel administration.
- Ensure every approved feature in APPROVED_FEATURES.md has an implementation status, test evidence and limitations record.
- Do not treat branding-only APKs or a successful compile as feature delivery.

## Phase 15 — Independent verification and release candidate
- Build and install on Android 13 / low-resource target profile.
- Run unit, integration, UI and regression tests; validate Arabic RTL/English and account isolation.
- Test Telegram server-backed behavior from a second official client/account.
- Produce a release checklist mapping every approved feature to test evidence. Any required missing/failed feature blocks "complete" delivery.
- Keep the branch isolated; no merge to main or release publication without owner approval.



## Implementation checkpoint — Dictator Hub foundation
- **PARTIAL — CI build passed, device validation pending:** Settings entry for Dictator Hub; local private-notes vault with AES-GCM encryption via Android Keystore; create, search, browse, edit and delete operations for user-entered text.
- **Not included in this checkpoint:** Telegram message import, conversation backup/restore, AI processing, activity analytics, or cloud sync. Do not label these complete.
- Next: install and exercise Build #34 on-device, test create/search/browse/edit/delete and data persistence, then expand the hub into the approved local library, workspace, backup and activity modules.

## Phase 16 — Restore complete v1.1 approved scope
- Extend and verify the Dictator AI assistant: provider-neutral HTTPS configuration, encrypted key storage, explicit user-submitted prompts, provider error handling, response display/copy, and tests. Keep Telegram-originated chat/media processing disabled pending authoritative policy clearance.
- Current implementation checkpoint: an overlay adds the Dictator AI Settings entry and initial text-prompt/provider request flow. Build compilation, Android runtime, encrypted persistence, network failure handling, and real compatible-provider testing remain pending.
- Implement local library for selected messages/media/files/links with folders, tags, search, pinning and offline access.
- Implement encrypted Conversation Backup, integrity verification and restore for explicitly selected data; exclude secrets by default and distinguish local snapshots from Telegram cloud state.
- Implement searchable Dictator Control Center and privacy-conscious local Activity Dashboard.
- Complete every pain-point category in APPROVED_FEATURES.md: spam/scams, inbox overload, search, downloads/storage, identity confusion, send/edit/delete/forward safety, group/channel administration, media usability, connectivity/retry, data/battery/performance, contact-sync transparency, accessibility/RTL and trustworthy diagnostics.
- Do not implement any notification-center, quiet-hours, notification-history, notification-diagnostic, per-account notification enhancement or push/Firebase feature. This later owner decision supersedes all earlier plan text.
- Each module must have implementation evidence and unit/UI/integration/regression tests; server-backed operations require independent official-client verification.

## Phase 16.5 — Reconfirmed owner requirements and integrated acceptance
- Implement the in-group personal-account switcher from the user's own avatar/name/message, preserving group context and clearly identifying the selected account.
- Complete Dictator Saved Vault collections, tags, custom icons, pin/archive/reorder, bulk actions, encrypted local copies, export/restore, integrity checks, and recovery/conflict flows.
- Implement the first-launch official-channel membership gate only with real server-side bot/admin verification; otherwise keep a clearly labeled non-enforcing preview.
- Implement manual encrypted Vault/workspace email export through the Android mail app; never auto-email Telegram messages or add SMTP secrets/backend.
- Integrate these with Theme Studio, Workspace, Bot Fleet, Session Manager, Story Vault, Control Center, Activity Dashboard, privacy, downloads, and the full approved pain-point matrix.
- Preserve the explicit notification exclusion. Do not trigger APK builds on feature/documentation commits; run overlay validation separately and perform the consolidated APK build only after the integrated scope is ready.


## Phase 17 — Full-scope audit closure
- Walk every requirement in APPROVED_FEATURES.md against the actual source tree and implementation, one by one.
- Mark each requirement IMPLEMENTED / PARTIAL / BLOCKED / NOT STARTED with commit and test evidence; no blanket completion labels.
- Verify the distinct Dictator_gram design across app navigation, chat list, conversation, profile, settings, accounts, channel administration and all new modules.
- Verify all supported features on Android 13 and a low-resource device profile, including account isolation, Arabic RTL/English, accessibility, offline behavior, storage and restore.
- Do not create a release candidate while any required feature remains unimplemented or untested.

## Phase 18 — Private-chat reaction and sticker filters
- **Incremental implementation added (validation pending):** the private-chat standard-emoji display filter has separate Blocked emoji and Always show (allowlist) editors; allowlist entries take precedence. Rules are stored as AES-GCM encrypted data using an Android Keystore key, cached in memory for rendering, and migrated from the prior plaintext preference keys only after successful encrypted persistence. Decryption failure fails open (reactions remain visible) and prevents overwriting the unreadable rule store. This is local-only and does not alter Telegram server state.
- Remaining: audit pinned upstream rendering and picker paths for standard reactions, custom-emoji reactions, individual stickers, and sticker-set metadata before changing UI code.
- Implement a local encrypted/persisted filter rules store with global private-chat rules, per-chat overrides, explicit allowlist precedence, and searchable restore/undo management.
- Add contextual long-press actions for hiding a reaction, hiding one sticker, or blocking its sticker pack; integrate picker/suggestion filtering without altering Telegram server data.
- Render a clear local placeholder for filtered incoming stickers; preserve message context, accessibility, and Arabic RTL/English parity.
- Add unit and UI tests for emoji blocking (including 🔥), single-sticker and full-pack filtering, pack identity, precedence, persistence, undo, and unaffected server state.
- Verify with an independent official Telegram client that filters are local only. Do not mark complete until build, UI tests, and device verification pass.

## Phase 19 — Local sticker and reaction usage statistics
- Audit upstream successful-send callbacks for stickers and standard/custom-emoji reactions; identify the exact acceptance point before counting. Do not count received events, queued attempts, failures, or cancelled actions.
- Add a bounded local event store containing only event type, relevant sticker/reaction ID, known pack ID, timestamp, and private/group scope. Do not store message bodies/media or transmit analytics.
- Implement Today / Last 7 days / Last 30 days / All time and Private chats / Groups filters, top pack, top 10 packs, per-pack top stickers, and separate reaction rankings.
- Resolve pack labels from authoritative sticker-set metadata; show Unknown/Unattributed when unavailable.
- Link pack detail to local filter management without changing rules implicitly; add confirmed reset and persistence tests.
- Validate date-boundary/timezone behavior, successful vs failed sends, event separation, rankings, reset, storage bounds, and low-memory query performance.
- Do not claim complete until the feature is integrated into the existing app, built, and tested on-device.
