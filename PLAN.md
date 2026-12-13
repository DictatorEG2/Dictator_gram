# Dictator_gram — Implementation Plan

**Status:** Owner-approved direction; build pipeline bootstrap committed; first APK build still requires a verified Actions run.  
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
- Preserve reliable Telegram login, sessions, chats, groups, channels, media, and notifications.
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

## Phase 6 — Search, productivity, downloads, and notifications
- Advanced and cross-account search over accessible content.
- Download manager, pause/resume where supported, concurrency and storage controls.
- Unified notification center, quiet hours, and diagnostics.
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
- Working branch: `phase-0/source-audit`.
- GitHub Actions workflow and branding overlay are committed.
- No successful workflow run or APK artifact has yet been verified.
- SPEC v1.2 now includes the client-inspiration direction and the human-only default Blocked Users list behavior.
- Next immediate task: run the Android APK workflow, inspect logs, fix build failures, and verify the first installable debug APK.
