# Dictator_gram — Project State

- **Owner:** DictatorEG2
- **Execution collaborator:** DictatorEG-coder (Write access)
- **Platform:** Android
- **Product:** Personal Telegram-compatible Android client with independent Dictator_gram identity and expanded client-side features
- **Repository:** https://github.com/DictatorEG2/Dictator_gram
- **Default branch:** main
- **Working branch:** feature/full-approved-scope (based on phase-0/source-audit)
- **Current phase:** Dictator Hub / encrypted local library foundation and full-scope implementation
- **Development status:** Full approved scope is consolidated on feature/full-approved-scope. Build #34 successfully compiled the pinned-source overlay containing the Dictator Hub encrypted-notes foundation and channel custom-reaction pack entry. The full approved feature set remains incomplete; on-device validation is still pending. The earlier branding-only APK is rejected as product delivery.

## Product direction
- Deliver a polished, full-featured personal client inspired by Telegram X, Telegram Plus, Telegram Gold, and similar clients.
- Inspiration is about usability, customization, speed, and feature depth; it does not authorize copying their branding or assets.
- Preserve all approved Dictator_gram features.
- App name: Dictator_gram.
- Visual direction: Dark Luxury, charcoal/black with restrained crimson and electric-blue accents; Arabic RTL and English.
- First deliverable: installable debug APK, then iterative UI and feature implementation.

## Approved scope
- Multi-account management and fast account switching.
- Stories and local Story Vault; viewer information only while Telegram provides it.
- Top conversation tabs: People, Groups, Bots, Channels, plus owner-created custom lists.
- Saved Messages: pin/bookmark important entries, organize by folders/tags, search, multi-select, Select All, and Copy All.

- Flexible reaction UI within Telegram API/server capabilities.
- Chat, group, navigation, and theme customization.
- Privacy and security controls, spam filtering, suspicious-link warnings.
- Download manager and storage controls.
- Notification feature work is explicitly excluded by the owner's later decision; upstream baseline compatibility only if required.
- Advanced and cross-account search over accessible content.
- Smart message tools where platform and policy permit.
- Encrypted local library and backups.
- Dictator Control Center and activity dashboard.
- Low-resource/performance mode for budget Android devices.
- **Blocked Users list requirement:** show human accounts only by default. Blocked bots remain blocked but are not shown in the people list; manage them separately if reliable classification/data is available. Unknown account types must not be guessed and must not be silently unblocked.

## Non-negotiable engineering rules
- Do not remove approved features without explicit approval.
- Do not introduce paid services or mandatory paid dependencies without approval.
- Do not claim a feature works until it has been tested.
- Protect account sessions, tokens, backups, and private local data.
- Avoid unnecessary background work, excessive memory use, and N+1 network/database patterns.
- Use pagination for large lists; prefer batches and bounded loading.
- Preserve signing keys and release credentials; never generate replacement app-signing keys without approval.
- Maintain this file as project state changes.
- Keep implementation on reviewed branches; do not publish to main without approval.

## Platform and policy limitations
- The app uses Telegram's official network; client-side changes cannot override server-enforced rules.
- Stories, viewer-history retention, reactions, sessions, and other server-controlled behavior remain subject to Telegram's API and account permissions.
- Local story archiving is not the same as keeping a story published on Telegram.
- AI/ML processing of Telegram-originated content remains disabled while the current Telegram API Terms restriction applies.
- Android background execution and notification delivery are affected by OS and device-vendor battery policies.

## Current checkpoint
1. Repository ownership and collaborator Write permission verified.
2. SPEC.md updated with inspiration direction, blocked-list behavior, custom conversation tabs/lists, and Saved Messages pin/organize/select/copy requirements.
3. PLAN.md updated with staged implementation for conversation tabs/custom lists and Saved Messages controls; first APK verification remains the immediate build task.
4. Working branch: `feature/full-approved-scope`; no changes merged to main.
5. GitHub Actions workflow: `.github/workflows/android-apk.yml`.
6. Branding script: `tools/apply_branding.py`.
7. Workflow builds Telegram Android afatDebug with JDK 17 / Android SDK 36 / NDK 27.2.12479018 / CMake 3.22.1 and applies Dictator_gram branding.
8. The feature-overlay workflow succeeded in Build #34 and uploaded `Dictator_gram-debug-34`; device installation and feature acceptance are not yet verified.
9. The debug package uses `com.dictator.gram.beta` due upstream debug suffix; release package identity must be checked before release.
10. Own Telegram API credentials and stable signing configuration remain to be configured securely. Never paste secrets into chat.
11. AI/ML over Telegram-originated content remains disabled pending authoritative clarification.
12. Do not merge to main or claim a release APK exists until successful build, install, and review.

## Expanded owner-approved requirements — 2026-12-13
The owner approved adding the latest proposed features and a broader set of remedies for common Telegram user frustrations. These are now part of the product scope; they are not yet proof of implementation.

### New approved scope
- **Dictator Workspace:** local-first space for important references, links/files, notes, and reminders associated with conversations, with folders/tags/search and offline access.
- **Theme Studio:** app-wide and per-chat appearance customization, preview, saved themes, and safe import/export.
- **Universal Search and Smart Message Tools:** richer filters, saved searches, reminders, templates, selective copy, and supported scheduling.
- **Expanded pain-point remedies:** spam and suspicious-link protection; inbox decluttering; improved search; storage/download controls; account identity safeguards; safer send/edit/delete/forward flows; group/channel admin shortcuts; media usability; connectivity/retry and data-saver controls; contact-sync transparency; accessibility and RTL consistency; reliable error/draft handling; privacy-conscious diagnostics.
- **Control Center and Activity Dashboard:** searchable settings hub and local, non-invasive activity/resource metrics.

### Important implementation boundaries
- Local organization must not silently mutate Telegram server state.
- Server-dependent functions must use official API capabilities and respect account permissions.
- Android background execution, media playback, and device-vendor restrictions must be explained and tested rather than promised away.
- No scraping, hidden phone-number discovery, privacy bypass, moderation bypass, or fabricated read/undo guarantees.
- No external processing of private Telegram content without explicit approval and policy clearance. AI/ML over Telegram-originated content remains disabled while the current Telegram API Terms restriction applies.
- Every feature must be labeled Local, Telegram API/server, Android/device, or External/policy-gated, and must not be called complete until tested.

### Roadmap extension
- Phase 10: Dictator Workspace and Theme Studio.
- Phase 11: modular implementation of common Telegram pain-point remedies.
- Phase 12: integration, low-resource profiling, accessibility/RTL, privacy, regression, and acceptance testing.

These additions are approved scope only. They do not mean the new features have been implemented or tested. The active working branch is feature/full-approved-scope; do not merge to main without owner approval.



## Owner-approved full-scope restart — 2026-12-13
- New isolated working branch: `feature/full-approved-scope`, based on the latest `phase-0/source-audit` head. `main` remains untouched.
- `APPROVED_FEATURES.md` is the consolidated acceptance register for every approved addition. It is scope, not evidence of implementation.
- Build #14 (run `49060491234`, commit `3feb113dda6627805eb19f3b6e855e8f56fe1847`) succeeded and produced a branded upstream debug APK. It did **not** implement the product feature set or replace the stock Telegram UI with the promised independent client. The owner installed it and identified it as effectively upstream Telegram with changed name/icon and a bug; it is not accepted as product delivery.
- Current build workflow fetches Telegram upstream dynamically from `master` and applies branding. It is not yet a reproducible, pinned-source feature build.
- Do not ask the owner to install another branding-only APK. Next APK must contain meaningful, testable Dictator_gram UI/feature work.
- Owner explicitly excludes notification work. Do not spend effort on notification center, notification diagnostics, push/Firebase or notification history; baseline upstream compatibility may remain.
- The known bug from the installed APK has not yet been described precisely; do not guess its cause or mark it fixed.
- Keep Telegram API ID/hash in repository Actions secrets only; never request the API hash in chat. Preserve existing signing configuration and keys.
- AI/ML over Telegram-originated chat content remains disabled pending authoritative policy clarification.
- Feature completion requires independent official-client verification for server-backed features, tests and a feature-by-feature release matrix.
- Sticker UI intent is recorded as a contextual sticker action beside messages; implementation must make clear whether it sends a sticker in reply/context and must not falsely label a normal sticker as a reaction.
- The current source audit remains open. Do not claim Phase 0 complete merely because Build #14 succeeded.



## Build #34 verification — 2026-12-13
- Workflow run: #34, ID `49145196844`, conclusion `success`.
- Commit: `134b5d456250762c8b3c340e21ae31cad6d21257` (`Fix Dictator Hub dialog view API`).
- Working branch: `feature/full-approved-scope`; `main` untouched.
- Pinned Telegram upstream revision in the workflow: `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7`.
- All build steps completed, including overlay validation, feature patch application, Gradle `assembleAfatDebug`, and artifact upload.
- Artifact: `Dictator_gram-debug-34`, artifact ID `16691334972`, 145,937,513 bytes; artifact ZIP digest `sha256:cb6ccec479a52f401faa7e14c0b5a823ade08b1e9f1322698048093edcdadbe0` (this is the ZIP digest, not the APK's internal SHA-256).
- The build proves compilation and artifact creation only. It does not prove installation, runtime stability, encryption behavior, UI quality, or server-side reaction acceptance. Keep the two features PARTIAL until device and independent-client tests pass.

## Full historical scope reconciliation — 2026-12-13
- Rechecked prior approved v1.1 conversations. In addition to the expanded scope, the original approval explicitly includes Dictator AI (policy-gated), local library, Conversation Backup, Control Center, Activity Dashboard, and all common Telegram pain-point remedies. These are now enumerated in APPROVED_FEATURES.md and Phase 16/17 of PLAN.md.
- Earlier v1.1 notification requirements are superseded by the owner's later explicit instruction: no notification feature work, no push/Firebase. The Control Center excludes notifications. Baseline upstream notification compatibility may remain only where required by core app operation.
- The pain-point scope includes scam/spam filtering, inbox decluttering, advanced search, storage/downloads, account identity safeguards, safe send/edit/delete/forward flows, admin shortcuts, media usability, connectivity/retry, data/battery saving, contact-sync transparency, accessibility/RTL, draft/error reliability and privacy-conscious diagnostics.
- This reconciliation updates scope only. It does not imply these features have been implemented. The branding-only Build #14 remains rejected as product delivery; the feature overlay currently under test is only a narrow initial change, not the full product.

## Documentation checkpoint — In-Group Quick Account Switcher (2026-12-18)
- Added the owner-requested In-Group Quick Account Switcher to SPEC.md, APPROVED_FEATURES.md, and PLAN.md on the isolated documentation branch.
- Intended behavior: choose an already signed-in account from the user's own message identity/composer control, switch into the same group without returning to the global account menu, and send through that account's real Telegram session.
- Requires group membership/access for the selected account; no auto-join, impersonation, or server-rule bypass.
- This is a specification/plan update only. No Android implementation, build, or device test was performed. 

## Owner-approved onboarding, productivity and update-system expansion — 2026-12-18
- Added first-run welcome and mandatory membership verification for the official channel https://t.me/Dictator_channel2. This is a requirement, not implementation evidence. Secure enforcement requires a Telegram bot with channel-admin membership lookup and a backend; the bot token must never be shipped in the APK.
- Added Command Center, Workspaces, encrypted Clipboard Manager, Privacy Profiles, Message Studio, Smart Storage, wrong-account safeguards, draft recovery and safe pre-send review to approved scope.
- Added source retention, pinned upstream revisions, source/dependency caching, docs-only build suppression, signed update manifests, optional verified binary deltas, full-APK fallback, and in-app update handoff to the roadmap.
- Important Android limit: a regular app cannot guarantee silent self-installation. It can check, notify, download, verify, and invoke Android's installer; user confirmation may be required.
- A delta update cannot replace all full APK releases in every case. It must match the exact installed base artifact and pass hash/signature/package/version checks; otherwise download the full APK.
- Historical CI review: Build #40 failed in the Gradle APK build step after source checkout, overlay, SDK setup, API-secret injection and Firebase exclusion all succeeded. Build #41 then succeeded after the account-deletion string apostrophe was escaped. Do not infer further failure details without the full log.
- Current workflow pins Telegram source commit 4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7, but checks out the source again on each fresh GitHub-hosted runner. The workflow also currently includes documentation files in its push path filter, causing docs-only commits to trigger costly APK builds; fix this before further documentation commits are merged into the build branch.
- The build workflow currently exposes only a debug build variant and uploads temporary Actions artifacts (14-day retention). A production update channel, stable signing identity, signed manifest and installer flow are not yet proven.
- No native app code for the newly approved features or updater has been implemented by this documentation update. Keep main untouched and do not call any of these features complete.


## CI efficiency work started — 2026-12-18
- On docs/dictator-ai-agent-architecture, the APK workflow path filter now excludes documentation-only files and includes both branding and feature overlay scripts.
- The workflow now has a pinned Telegram source cache restore/fetch/verify/save path and a separate Gradle dependency cache. A cache miss uses a clean pinned checkout; a restored older cache fetches the exact pinned revision; the source revision is checked before build.
- These workflow changes are committed but not yet exercised by a GitHub Actions run. Do not call the cache validated until a cache-miss build and a cache-hit build both succeed.
- This cache is not a permanent source mirror: GitHub may evict caches. A separate owner-controlled source mirror/fork remains a follow-up if the full upstream tree must be durably retained under the owner's repositories.
- The docs branch remains isolated from feature/full-approved-scope and main. No Android application source code was changed in this step.


## Dictator Saved Vault scope approved — 2026-12-18
- Added user-created Saved Vault collections with emoji labels, pinning, assignment of saved messages/files/links, per-collection views, search and bulk actions.
- Added explicit app-owned local archive copies and encrypted backup/restore so previously backed-up Vault items can survive device changes, reinstalls, and loss of Telegram account access.
- Hard limit: a permanently deleted Telegram account and its server-side Saved Messages cannot be restored by the client. Only content previously copied into the app-owned Vault and included in a valid backup can be recovered. Account-ban recovery must not bypass Telegram restrictions.
- Status: approved specification and plan only; no runtime implementation or recovery test has been completed.


## Email backup decision — 2026-12-18
- Evaluated automatic email delivery for every message: rejected for this scope because it needs a provider integration/backend or user-mediated send action, creates privacy and reliability risks, and cannot be silently sent by a regular Android app through the user's mail account.
- Added only a lightweight optional serverless flow: manually create an encrypted export of the user's app-owned Saved Vault and open the installed mail app with the archive attached; the user reviews and sends it.
- A locally saved email address is only a convenience destination, not identity verification or account recovery. Never include the recovery secret in the same email as the archive.
- Status: specification/plan only; implementation not started. If the mail handoff or encrypted export proves too complex or unreliable, omit it without introducing a custom server.
