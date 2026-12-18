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
- Implement Dictator AI shell and permitted assistant utilities for user-provided/non-Telegram content only; keep Telegram-originated chat/media processing disabled pending authoritative policy clearance.
- Implement local library for selected messages/media/files/links with folders, tags, search, pinning and offline access.
- Implement encrypted Conversation Backup, integrity verification and restore for explicitly selected data; exclude secrets by default and distinguish local snapshots from Telegram cloud state.
- Implement searchable Dictator Control Center and privacy-conscious local Activity Dashboard.
- Complete every pain-point category in APPROVED_FEATURES.md: spam/scams, inbox overload, search, downloads/storage, identity confusion, send/edit/delete/forward safety, group/channel administration, media usability, connectivity/retry, data/battery/performance, contact-sync transparency, accessibility/RTL and trustworthy diagnostics.
- Do not implement any notification-center, quiet-hours, notification-history, notification-diagnostic, per-account notification enhancement or push/Firebase feature. This later owner decision supersedes all earlier plan text.
- Each module must have implementation evidence and unit/UI/integration/regression tests; server-backed operations require independent official-client verification.

## Phase 17 — Full-scope audit closure
- Walk every requirement in APPROVED_FEATURES.md against the actual source tree and implementation, one by one.
- Mark each requirement IMPLEMENTED / PARTIAL / BLOCKED / NOT STARTED with commit and test evidence; no blanket completion labels.
- Verify the distinct Dictator_gram design across app navigation, chat list, conversation, profile, settings, accounts, channel administration and all new modules.
- Verify all supported features on Android 13 and a low-resource device profile, including account isolation, Arabic RTL/English, accessibility, offline behavior, storage and restore.
- Do not create a release candidate while any required feature remains unimplemented or untested.

## Phase 18 — In-Group Quick Account Switcher
- Add a compact account picker reachable from the user's own message avatar/name and from a dedicated composer identity control in group conversations.
- List only signed-in personal accounts; indicate which accounts can access the current group.
- On selection, switch the active session and return to the same group/scroll position without navigating through the global account menu.
- Keep active sender identity visible at the composer; preserve separate drafts, reply targets, permissions, and session state per account.
- Do not auto-join accounts, impersonate identities, or bypass Telegram restrictions.
- Test two owned accounts in one group and verify actual sender identity from an independent official Telegram client; test non-member fallback, draft/scroll preservation, reply correctness, RTL, and rapid switching.
- This phase is documentation/planning only until implementation is separately started; no claim of completion.


## Phase 19 — Dictator Bot Fleet (approved for planning; not yet implemented)
- Build a Bot Vault for BotFather tokens with Telegram identity validation, Android Keystore-backed encryption, strict log/crash redaction, token replacement/disconnect, and safe credential handling.
- Support an unlimited number of configured bots in product terms; do not impose an arbitrary fixed count. Implement paginated/virtualized lists, lazy loading, bounded status polling, and resource-aware operation so large fleets remain usable on low-RAM devices. Actual safe capacity is constrained by device resources and Telegram API limits.
- Build a fleet dashboard showing bot identity/status, token validity, assigned groups, membership, and missing permissions. Never assume bots join groups with the human account; require explicit group addition or a supported Telegram guest flow.
- Add per-bot/per-group action profiles, enable/disable controls, templates, commands, activity ledger, cooldowns, deduplication, per-bot result reporting, and a global Emergency Stop.
- Message sending must support both (A) manual selection of one or more bots for each send and (B) per-group bot presets. Both paths require destination/bot preview and explicit confirmation before any send.
- Reactions must support both (A) manual target/reaction/bot selection and (B) optional reaction-follow mode. Follow mode is OFF by default, separately opt-in per bot/group, and only operates when Telegram supplies the required reaction update and permissions. Never mirror bot-originated reactions or create repetitive engagement.
- Enforce Bot API boundaries: no userbot behavior from bot tokens, no automatic group joining, no hidden actions, no unsolicited bulk messaging, no paid-reaction bypass, no limit/permission evasion, and no promise of full group-message visibility.
- Acceptance tests: large-fleet performance and bounded polling; encrypted tokens/redacted diagnostics; bot membership and permissions; both message modes; both reaction modes; explicit confirmations; rate limits/deduplication; emergency stop; independent official-client verification of sender identity and server outcomes.
- Keep the feature planning-only until SPEC and PLAN are reviewed and the owner separately authorizes implementation. No changes to main; no paid service or membership billing.


## Phase 20 — Onboarding and required channel verification
- Design the welcome screen and channel join/verify states.
- Confirm the channel bot is an administrator with permission to inspect membership; provision backend secrets outside the APK.
- Implement privacy-minimized verification, retry/offline behavior, and verified-state persistence only after the backend contract is tested.
- Acceptance: joined, not joined, left channel, unavailable backend, offline, and bot permission failure are all handled without false-positive access.

## Phase 21 — Command Center and quality-of-life modules
- Implement Command Center, Workspaces, encrypted Clipboard Manager, Privacy Profiles, Message Studio, and Smart Storage as separate modules.
- Add wrong-account warnings, draft recovery, pre-send review, and safe Undo only for cancellable local pending actions.
- Keep local-only functions independent of Telegram server state; require confirmation for destructive actions.
- Profile memory, startup, scrolling, storage and background work on a low-RAM Android device.

## Phase 22 — Reproducible source and incremental update pipeline
- Pin Telegram upstream source revisions and retain the Dictator_gram overlay as versioned source; no moving-master builds.
- Fix workflow path filters so docs-only changes never trigger APK builds.
- Add cache restore/save for the pinned source tree and Gradle/Android dependencies, with clean-checkout fallback and cache validation.
- Publish signed update manifests and verified artifacts with full APK fallback. Evaluate delta delivery only after exact-base hash, patch integrity, APK signature, package ID, and version checks are implemented.
- Add in-app update discovery, release notes, download progress, integrity verification, and Android Package Installer handoff.
- Acceptance: upgrade from the last accepted APK preserves data and signing identity; corrupted/incorrect deltas fall back to the full APK; unsupported silent installation is never promised.

## Phase 23 — Release gates and regression prevention
- Run unit/static checks before Gradle compilation; preserve actionable failure logs and identify the failing Gradle task.
- Require successful build, APK SHA-256, APK signature verification, package/version inspection, clean install, in-place upgrade, and device smoke tests.
- Keep main untouched until owner review; no branding-only build may be presented as a feature release.


## Phase 24 — Dictator Saved Vault
- Build custom collections with emoji labels, pinning, ordering and archive controls.
- Add item-to-collection assignment, multi-collection membership, multi-select, bulk actions, search and per-collection views.
- Implement encrypted app-owned Vault storage and explicit copy-to-Vault behavior for content that must survive source-message loss.
- Implement encrypted export/restore with integrity checks, recovery-secret handling, conflict preview/merge and partial-restore reporting.
- Test device replacement, reinstall, account ban/deletion scenarios and verify that the feature never claims to recover Telegram cloud data after permanent account deletion.


## Phase 25 — Optional serverless email backup handoff
- Add a manual export action for the app-owned Saved Vault only.
- Create an encrypted archive and hand it to Android's email app using the system share/mail intent; user reviews and sends it.
- Keep the recovery secret separate from the archive email; enforce attachment-size handling and local export fallback.
- Do not implement per-message auto-email, silent sending, SMTP credentials in the APK, or email-based identity/account recovery.
- Acceptance: export with no mail app installed, with multiple mail apps, with large attachments, and with incorrect/missing recovery secret; no message is sent without the user's explicit Send action.
