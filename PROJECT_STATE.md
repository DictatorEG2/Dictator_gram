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

## Active implementation checkpoint — 2026-12-18
- Work remains on the existing feature/full-approved-scope branch and the existing Telegram Android source base; no replacement app or new Telegram client project is being created.
- Added tools/apply_dictator_ai.py and wired it into the existing Android overlay workflow. The overlay adds a Dictator AI Settings entry, HTTPS provider/model configuration, Android Keystore AES-GCM encrypted provider settings, explicit user-entered prompt submission, background HTTP request handling, and response display.
- AI privacy boundary: the assistant does not access Telegram chats/messages/media/contacts/sessions. Telegram-originated content remains blocked from AI processing under the current policy constraint. No provider key is embedded and no paid provider is mandatory.
- Added a pinned-source cache to the existing workflow and enabled Gradle dependency caching. The source cache key is tied to the exact pinned upstream commit; a restored checkout is rejected unless its HEAD exactly matches the expected SHA.
- Not yet verified: Android Java compilation, runtime behavior, encrypted config persistence, provider interoperability, and source/Gradle cache hit behavior. Python syntax validation passed in Overlay Validation run #1; full overlay application is still running.
- An APK run (#42) was unintentionally triggered by the old push-based build trigger when the AI overlay was added. It is an early integration build, not the final consolidated release build. The APK workflow is now manual-dispatch only so subsequent feature commits do not trigger repeated builds. A previously queued run (#48) may still execute under the old workflow snapshot.
- All previously approved features remain in scope and OPEN/PARTIAL until implemented and tested. main, release signing keys, and publishing remain untouched.

## Reconfirmed owner requirements — 2026-12-18
- The same existing Dictator_gram app must include the in-group personal-account quick switcher, Dictator Saved Vault, first-launch official-channel membership gate, and manual encrypted email export.
- These requirements are now explicit in SPEC.md and APPROVED_FEATURES.md; they remain OPEN until implemented and tested. The membership gate must use real server-side bot/admin verification and must never collect Telegram login codes/passwords.
- Email backup is manual and user-initiated through Android's mail app for selected local Vault/workspace data only. No automatic per-message email, SMTP credentials, or new backend.
- No feature may be marked complete based on a settings row or placeholder screen alone.


## Full historical scope reconciliation — 2026-12-13
- Rechecked prior approved v1.1 conversations. In addition to the expanded scope, the original approval explicitly includes Dictator AI (policy-gated), local library, Conversation Backup, Control Center, Activity Dashboard, and all common Telegram pain-point remedies. These are now enumerated in APPROVED_FEATURES.md and Phase 16/17 of PLAN.md.
- Earlier v1.1 notification requirements are superseded by the owner's later explicit instruction: no notification feature work, no push/Firebase. The Control Center excludes notifications. Baseline upstream notification compatibility may remain only where required by core app operation.
- The pain-point scope includes scam/spam filtering, inbox decluttering, advanced search, storage/downloads, account identity safeguards, safe send/edit/delete/forward flows, admin shortcuts, media usability, connectivity/retry, data/battery saving, contact-sync transparency, accessibility/RTL, draft/error reliability and privacy-conscious diagnostics.
- This reconciliation updates scope only. It does not imply these features have been implemented. The branding-only Build #14 remains rejected as product delivery; the feature overlay currently under test is only a narrow initial change, not the full product.

## Cache integrity correction — 2026-12-18
- The first AI-overlay validation run passed, but the next run failed before feature overlays: the shared Actions cache had captured the Telegram checkout after branding had already modified it. Reapplying branding then found the app-name anchor missing.
- Corrected both `.github/workflows/validate-overlays.yml` and `.github/workflows/android-apk.yml` to reset the cached checkout to the exact pinned upstream commit, remove untracked overlay outputs, refresh submodules, and verify a clean checkout before applying overlays.
- This correction does not change `main`, package identity, Telegram API credentials, or signing keys.
- Validation run #3 (ID `50354791947`) is checking the corrected workflow. Do not treat it as passed until the complete overlay-application step succeeds.
- APK build runs #42 and #48 were triggered by the earlier push-trigger configuration and are not final consolidated release builds. The APK workflow is now manual-only; no new full APK build is being intentionally started.
- Current branch head after workflow correction: `9bcf6ad3e70db5e770c43083645ba9e5df443de6`.

## Local Vault incremental implementation — 2026-12-18
- Added a **Copy all notes** action to Dictator Hub, copying explicitly user-authored local notes in their stored order to Android's clipboard. It does not read or copy Telegram chats or Saved Messages.
- Added Arabic and English labels/confirmation for this action.
- Encrypted vault writes now check the SharedPreferences commit result and report persistence failure rather than silently claiming a save.
- Added `tools/verify_dictator_overlays.py` to validate generated local vault/AI source markers, settings hooks, and both Android string-resource XML files. It also rejects Telegram message/session API references in the AI module.
- Wired the acceptance check into both the overlay validation workflow and the APK build workflow. Added the verifier to the validation workflow's path filters.
- The pristine-source/cache-reset validation run #3 succeeded before these latest Vault/verifier additions. New validation is queued/running; do not treat the latest additions as validated until that run completes successfully.
- The full feature register remains authoritative. Copy All is one incremental Vault capability, not completion of the Vault, backup/restore, multi-select, tags, or broader app scope.

## Vault organization and AI disclosure follow-up — 2026-12-18
- Added optional local folder and comma-separated tag fields to private notes. Folder and tag text are stored inside the AES-GCM encrypted notes payload and included in local search; the browse list labels notes by folder when set.
- Added Arabic and English labels for folder and tag entry.
- Dictator AI now displays the exact configured provider endpoint in the prompt confirmation before the user chooses Send.
- Expanded post-overlay acceptance checks to require Vault folder/tag search markers, folder/tag resource IDs, and provider-endpoint disclosure.
- Overlay validation is configured to keep the newest branch validation run rather than queueing multiple stale revisions.
- These are incremental local-first capabilities. Multi-select, Saved Messages import, media vaulting, backup/restore, and the remaining full feature scope are still open.

- Follow-up review caught escaped newline literals in the clipboard formatter and AI provider disclosure. Corrected them so copied notes are separated by actual line breaks and the endpoint is shown on separate lines in the confirmation dialog.

## Private-chat reaction and sticker filters — scope added 2026-12-18
- Owner approved local controls to hide a selected reaction such as 🔥, hide one sticker, or block a complete sticker pack in private chats.
- Scope now includes global private-chat rules, per-chat overrides, allowlist exceptions, contextual long-press actions, searchable blocked-item management, undo/restore, and persistent local settings.
- The feature must distinguish standard/custom-emoji reactions from stickers and identify packs through Telegram sticker-set metadata.
- This is a local display/picker filter only: it does not remove server-side content or prevent other participants/clients from seeing or sending it.
- **Status: APPROVED / NOT IMPLEMENTED.** Upstream render and picker hook points have not yet been audited; no build or device test is claimed. See Phase 18 in PLAN.md and Section 9.6 in APPROVED_FEATURES.md.

## Local sticker/reaction usage statistics — scope added 2026-12-18
- Owner approved local usage analytics for successful outgoing stickers and reactions, including top sticker packs, top 10 packs, top stickers per pack, and most-used reaction emoji.
- Required filters: Today / Last 7 days / Last 30 days / All time and Private chats / Groups.
- Counts must reflect only successful sends performed through this Dictator_gram installation; received content, failed/pending sends, and usage from other clients/devices are excluded.
- Pack identity must come from Telegram sticker-set metadata; unavailable metadata is labeled Unknown/Unattributed.
- Statistics remain on-device, store minimal event metadata only, include a confirmed reset, and connect pack details to local block/allow management without silently mutating rules.
- **Status: APPROVED / NOT IMPLEMENTED.** See Section 25 in SPEC.md and Phase 19 in PLAN.md. No implementation or test result is claimed yet.

## Dictator AI response-copy increment — 2026-12-18
- Added an explicit **Copy response / نسخ الرد** action to the Dictator AI response dialog. Copying is user-initiated and uses the Android clipboard; it does not introduce background export or Telegram-content access.
- Updated the post-overlay verifier to require the clipboard implementation and the Arabic/English resource.
- Python syntax validation passed in Overlay Validation run #20 (run ID 50362875237); the run is still applying the pinned Telegram source and overlays. Do not mark Java compilation or runtime behavior as verified until the run completes and device tests are performed.
- The APK workflow has been returned to manual dispatch only. Any older run triggered before that workflow revision is not the final consolidated APK.


## Incremental local reaction filter and Saved Messages actions — 2026-12-18
- Added a Settings entry for a local private-chat standard-emoji reaction filter. Users can enter emoji values one per line; matching standard emoji reactions are skipped in the local reaction layout for positive-ID private dialogs.
- The filter is local display behavior only. It does not change server state, remove reactions for other users, or affect other Telegram clients.
- This is an initial narrow implementation only. Sticker filtering, custom-emoji reaction handling, per-chat overrides, allowlist exceptions, contextual long-press controls, searchable management, undo/restore, and broader picker integration remain unimplemented.
- Added Saved Messages actions to select currently loaded eligible messages (maximum 100) and copy currently loaded eligible text to the Android clipboard. Forward-protected messages are excluded. This does not fetch or copy the complete Saved Messages history.
- Resolved a Settings overlay collision by assigning distinct item IDs: Dictator Hub 9001/9002, Dictator AI 9003, and reaction filter 9004. The reaction filter row/handler is inserted before the Hub anchors so the AI overlay can still patch its own expected anchor.
- Overlay Validation run #34 (ID 50368558479), commit `2c0ad90c38e56757930222710e7e6c50685a25fb`, completed successfully. Python syntax validation, pinned Telegram source restoration, exact source revision check, all overlay application, and the post-overlay acceptance verifier passed.
- This is source-overlay validation only. It does not prove Java/Gradle compilation, APK installation, runtime correctness, or device behavior. No final APK is produced or claimed by this run.
- Development remains on `feature/full-approved-scope`. Do not merge to `main`, alter signing keys, or publish a release without explicit approval.


## Sticker and reaction statistics implementation — validation pending
- Added a local statistics screen with Today / Last 7 days / Last 30 days / All time ranges and All chats / Private chats / Groups scopes.
- Successful outgoing sticker sends are recorded only after the message request succeeds; accepted reaction additions are recorded only when Telegram returns a successful response. Removals, received content, failed requests, pending sends, and scheduled sticker messages are not counted.
- Stored event metadata is limited to type, sticker/reaction ID, pack ID when available, timestamp, and private/group classification. No message text, message IDs, chat IDs, media payloads, or account credentials are stored.
- Sticker pack identity comes from Telegram sticker-set metadata; unresolved packs are labeled Unknown / Unattributed. The local event log is capped at 5,000 records and persisted on the background queue. Reset is confirmed and serialized with pending writes.
- The report displays the top 10 packs, up to 10 sticker IDs per pack, and the top 10 reactions. Pack-detail navigation into block/allow controls is still open.
- Current validation run #49 (ID 50370014509, commit `4a6b2df6654d21c9e253ec9fa1c720aae7e980d7`) has passed Python syntax validation and is still restoring the pinned Telegram source. Overlay application and acceptance checks are not yet confirmed.
- Java/Gradle compilation, APK creation, installation, and on-device behavior remain unverified. This is not a release.
