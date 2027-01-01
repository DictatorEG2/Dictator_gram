# Dictator_gram — Project State

- **Owner:** DictatorEG2
- **Execution collaborator:** DictatorEG-coder (Write access)
- **Platform:** Android
- **Repository:** https://github.com/DictatorEG2/Dictator_gram
- **Working branch:** feature/full-approved-scope
- **Pinned Telegram source:** 4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7
- **Current phase:** Incremental feature implementation and validation
- **Release status:** Not released. main, signing keys, and publishing remain untouched.
- **Latest feature commit:** `9d655757acf8cd9f9f735b2213df1394b02b17da` (encrypted local Workspace links).
- **Latest overlay validation:** run #62 (ID `50540779461`), job `155947931212`, commit `9d655757acf8cd9f9f735b2213df1394b02b17da` — **success**.

## Current verified checkpoint — 2026-12-20
- Run #62 completed successfully. Python overlay syntax, pinned Telegram source restoration, pristine-source reset, exact upstream revision check, application of all current overlays, and post-overlay acceptance checks all passed.
- The run includes the encrypted local reaction-rule store, its legacy migration safeguards, and the encrypted Workspace links implementation.
- This validates overlay integration only. It does **not** establish Java/Gradle compilation, APK creation, installation, runtime stability, encryption behavior on-device, or feature acceptance.
- APK workflow remains manual-dispatch only. No APK build was started in run #62.
- Continue on `feature/full-approved-scope`; do not merge to `main`, change signing keys, or publish without explicit approval.

## Implemented incrementally (not yet device-accepted)
- Dictator Hub encrypted local notes with folder/tags, search, edit/delete, and Copy all notes. Notes are user-authored local data; no Telegram chat scraping.
- Dictator AI settings for a user-configured HTTPS-compatible endpoint, Android Keystore AES-GCM protected provider configuration, explicit user-entered prompt submission, endpoint disclosure, and copy response. It does not access Telegram messages, chats, media, contacts, or sessions; no mandatory paid provider. This is not an autonomous Telegram-chat assistant.
- Saved Messages actions operate only on currently loaded eligible messages: select loaded (max 100) and copy loaded text. Forward-protected messages are excluded. This is not full-history Select All/Copy All.
- Initial local private-chat standard-emoji reaction filter, with separate Blocked emoji and Always show (allowlist) editors. Allowlist entries take precedence. Rules are AES-GCM encrypted at rest with Android Keystore, cached in memory, and legacy plaintext preferences are removed only after successful migration; decryption failure fails open and blocks edits to avoid overwriting unreadable rules. Limited to standard emoji reactions in private chats; custom-emoji reactions, stickers, per-chat overrides, contextual controls, undo/restore, and picker integration remain open.
- Local sticker/reaction usage statistics: records successful outgoing sticker sends and accepted reaction additions only; bounded 5,000-event local log; Today/7/30/All time and All/Private/Groups scopes; top 10 pack/reaction summaries; confirmed reset. Pack-detail integration into block/allow controls remains open.
- Encrypted local Workspace link library: add title/URL/tags, browse and open saved HTTP(S) links; AES-GCM encryption with Android Keystore; rejects unsafe schemes, missing hosts and URL user-info. Does not scrape Telegram chats, sync in background, or create notifications. Folders, search, edit/delete, file references, reminders, export and full workspace integration remain open.
- Settings overlay IDs currently allocated: Hub 9001/9002, AI 9003, reaction filter 9004, usage statistics 9005, Workspace 9006.

## Still open / partial
- Full approved scope remains incomplete. In particular: safe multi-account enhancements and in-group account switcher; story composer/Vault and permitted analytics; complete Saved Vault (folders/tags/multi-select/import/media/backup/restore); full reaction and sticker filtering (custom emoji, packs, per-chat overrides, contextual actions, undo/restore and picker integration); advanced cross-account search; Workspace folders/search/edit/delete/files/reminders/export; Theme Studio; Control Center/dashboard; download/storage controls; privacy/security tools; encrypted backup and manual encrypted email export; first-launch channel membership verification gate; accessibility/RTL/performance profiling; and remaining Telegram pain-point fixes.
- Account-count audit found a concrete mismatch: Java account arrays and selectors are fixed at 4 slots, while getMaxAccountCount() advertises 5 when Premium is present; native JNI defines 5. Follow-up code search identified many account-indexed arrays/controllers across messaging, business, bot, wallet, UI and OS background services. The full line-by-line inventory remains open. Existing native account selection uses switchToAccount; the in-group UI should reuse that lifecycle. Do not raise fixed account limits until every account-indexed array, selector, login flow and session store is mapped against the pinned source and server constraints.
- Server-controlled Telegram behavior must use official APIs and respect account permissions. No privacy bypass, scraping, fake engagement, or impersonation.
- AI/ML processing of Telegram-originated content remains disabled while policy/API permission is unresolved.
- No notification feature work.
- No paid services or mandatory paid dependencies without approval.

## Engineering rules
- SPEC → PLAN → BUILD → TEST → REVIEW → SHIP.
- Preserve all approved features; do not silently remove scope.
- No untested claims. Label features Local, Telegram API/server, Android/device, or External/policy-gated.
- Protect sessions, tokens, backups, and private local data. Never put secrets in source or chat.
- Low-resource target includes Infinix Smart 8 / Android 13: bounded memory/cache, lazy loading, pagination (20 + Load More), data saver, no N+1/SELECT *.
- Keep GPL and third-party license notices.
- Do not alter release signing configuration or keys.


## Latest review checkpoint — in-chat account switching
- Reviewed the pinned `ChatActivity` and `LaunchActivity` lifecycle at upstream commit `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7`.
- Confirmed the official `switchToAccount(account, removeAll)` flow clears/rebuilds the navigation stack when `removeAll=true`; a direct call from an open chat would lose the chat context.
- Documented a safe two-phase approach in `AUDIT.md`: capture a minimal navigation snapshot, switch only through Telegram's official account lifecycle, resolve the peer under the destination account, then reopen only when access is valid. Do not carry drafts, secret-chat state, reply targets or account-specific access hashes across identities.
- No switcher code has been added yet because the UI insertion point and tested reopen callback are not established. No Java/Gradle compile or APK/device test was run.
- Latest documentation commit: `28008f03b11cfd6370baf36af14d021c34c358e8`.


## In-chat account switching — first overlay implementation
- Added an account-switch action to eligible ordinary group/channel chat menus, reusing Telegram's official account picker and `LaunchActivity.switchToAccount` lifecycle.
- Reopens the same chat ID under the selected account using a new `ChatActivity` whose account is set before fragment creation. Limited to non-topic, non-secret ordinary chats and already-activated accounts.
- No account-limit changes, parallel sessions, draft/reply/message-selection transfer, access-hash copying, or permission bypass. Destination account must have the peer available in its own Telegram data; otherwise an unavailable message is shown.
- Overlay generator and acceptance verifier include the feature and EN/AR strings. Patch anchors were checked against the exact pinned source and each occurred once.
- Status: overlay code added, but not Java/Gradle compiled, APK-built, emulator-tested or device-tested. No Actions run was returned for the latest commits, so automated overlay application is still pending.
- Latest implementation commit before this state update: `bdafc04bb688fa5a0dd66ed072b3d9739ed2bd42`.


## Latest account-switcher correction
- Corrected the in-chat switcher's fragment-navigation call after checking pinned upstream method signatures: use the boolean `presentFragment(destinationChat, false, false)` overload, not the void one-argument overload.
- Updated the overlay acceptance verifier to enforce this exact signature.
- Upstream source signatures checked for the account picker, active-account count, fragment account setter, lazy menu item, and account-switch lifecycle.
- Status remains: source-reviewed and overlay-generator code committed; no successful latest overlay workflow, Java/Gradle compile, APK build, emulator run, or physical-device test yet.


## Latest Workspace extension
- Added Open/Edit/Delete actions for encrypted local saved links. Edit validates and updates title, URL, and tags; Delete asks for confirmation.
- EN/AR resource keys and overlay acceptance checks updated.
- Awaiting latest overlay workflow result. No Java compile, APK, emulator, or device test has been completed.


## 2026-12-20 — Workspace search
- Implemented local search across saved link title, URL and tags; added Arabic/English labels and acceptance-verifier assertions.
- Branch: `feature/full-approved-scope`.
- Generator update commit: `0b45f871e20a509d73a3d70d9e5db965ede96d35`.
- Verifier update commit: `7ecd18f7bfbe57dfe0a858e7fbce3578e3363c65`.
- Previous Workspace edit/delete validation run #70 (ID `50568778118`) completed successfully, but it predates this search extension.
- Required next check: run overlay validation on the latest branch head. No Java/Gradle compile or APK is claimed.


## 2026-12-20 — Workspace folder labels
- Added optional folder labels when saving/editing a Workspace link; included folder in local search and result labels.
- Existing encrypted records remain compatible: absent folder values are treated as empty.
- Added EN/AR string resource and acceptance-verifier checks.
- Generator commit: `375d26b9a5c0028ad5f60b21264531c89bac4af5`.
- Verifier commit: `d3c2fffe4996a410d22ce8befa158a82928bd206`.
- Prior Workspace search overlay validation succeeded in run #72, but this folder extension needs its own run.
- Full folder manager, Java/Gradle compile, APK, emulator and device tests remain pending.


## Latest implementation update — Workspace folders
- Added a folder browser and per-folder filtering to encrypted Workspace links.
- Includes an Unfiled category for links with no folder, including older saved records.
- Folder list is derived from encrypted records; no migration or data rewrite is needed to browse.
- Existing search, open, edit, and delete link actions remain intact.
- Overlay acceptance workflow must pass before treating this generator change as validated.
- Java/Gradle compilation, APK build, and device testing remain outstanding; no release has been created.

- Latest folder-browser generator/verifier commits are pushed on this feature branch; the next overlay-validation run is required because the first run was cancelled by subsequent documentation commits.


## Workspace folder manager update
- Workspace now has folder browsing plus folder management.
- Named folders can be renamed across all matching links.
- Removing a folder preserves every saved link and clears only its folder label, moving links to Unfiled.
- Folder actions persist through the existing AES-GCM encrypted local store.
- Acceptance verifier now checks folder-management methods and EN/AR labels.
- Awaiting overlay-validation workflow; Java/Gradle compile, APK build, and device testing are still outstanding.


## Mature-content protection request — 2026-12-20
- Added the requested +18 channel/content filtering scope as Dictator Safe Content Guard.
- Planned: Off/Balanced/Strict modes; encrypted local channel/group blocklist; block/unblock from chat menu; hide blocked peers from ordinary chat lists and search after exact pinned-source integration review; optional local keyword rules with user override.
- No automatic leave/report/delete actions. No upload of private media to external classifiers. No promise of perfect +18 detection because Telegram has no universal reliable age-rating field for all channels and media.
- Implementation is not yet committed; exact pinned-source adapter insertion points must be inspected before adding code. Keep this feature on the same feature branch and preserve all existing work.


## Safe Content Guard — implementation status 2026-12-20
- First-stage encrypted manual blocklist implemented in overlay generator: `DictatorSafeContent.java` generated at build time.
- Chat menu can add current ordinary group/channel to +18 list after confirmation; Settings -> Safe Content Guard lists entries and allows removal.
- AES-GCM + Android Keystore, account-scoped peer identifiers; no private media upload.
- Not yet a complete filter: dialog-list/search hiding, open interception, and automatic content/media detection are not implemented. Next step is inspect pinned Telegram list/search adapters and add safe filtering there; do not claim comprehensive detection.
- Overlay verifier updated. Pending GitHub Actions run. No Java/Gradle compile or APK/device test.

## 2026-12-20 — Safe Content Guard implementation checkpoint
- Current branch head before this documentation update: 13383048db1633f489e927187b5d0654cb523962.
- Added a first-stage encrypted, account-scoped manual list for groups/channels explicitly marked by the user as +18. It stores only account slot, peer ID, bounded display title and timestamp; AES-GCM key is held in Android Keystore.
- Added entry points in Settings and the ordinary chat overflow menu, plus remove/unmark flow. No leave, server block, report, or deletion action is performed.
- Not yet implemented: filtering/hiding marked peers in the dialogs list, global search or message/media views; automatic detection of adult channels or media; Off/Balanced/Strict modes; keyword scanning.
- Do not describe this as a complete +18 detector. Telegram does not expose a universal trustworthy +18 label for every channel or item. User-marked entries are the only current source of classification.
- Latest overlay validation run #81 (ID 50577238353, head df7ebd1731ca4e7d01bbbd7b3882d3b6ca0ac389) is still pending with zero jobs reported at the last check. It is not a passing result.
- The overlay workflow validates Python syntax, restores the pinned source, applies overlays and runs source-token/XML checks. It does not compile Java/Gradle or build an APK.
- Next safe step: inspect the exact pinned DialogsActivity/adapter/search data flow and integrate a filter only at verified insertion points. If exact source cannot be retrieved/reviewed, do not guess patch anchors or alter dialog behavior.
- No APK build, main-branch change, release, signing-key change, or notification work.

## 2026-12-20 — Safe Content Guard list/search integration
- Added filtering of explicitly marked +18 groups/channels from ordinary dialogs lists and folder tabs in DialogsAdapter.
- Added the same account-scoped check to DialogsSearchAdapter peer filtering, covering local peer results, recent peers and SearchAdapterHelper peer results that pass through its filter callback.
- The encrypted list remains the source of truth. A per-account in-memory cache avoids decrypting once per row; add/remove invalidates the relevant account cache.
- If encrypted state cannot be read, filtering fails open and does not overwrite the unreadable list.
- Direct links, already-open chat contents, global message-result filtering, public-post results and downloaded media are not yet blocked/classified. This is peer-list/search filtering, not media/content recognition.
- The source patches target the exact pinned Telegram source commit and are guarded by unique-anchor checks. Await the latest GitHub Actions overlay validation before calling this integration validated.

## 2026-12-20 — Safe Content Guard identity isolation
- Strengthened the encrypted blocklist identity from account-slot-only to (account slot + signed-in Telegram user ID). This prevents a reused slot after logout from applying one user's +18 marks to a different user.
- The in-memory cache key also includes the signed-in user ID. Stale entries from a prior identity are not displayed in the current user's management list.
- Current code/verification commits: dialog/search integration 41f75971b9be4c438fedaf440ccdf461d6678ebe; verifier 1005f2b0717c138380aa2f82bdf5fbb887cb08d4; identity scoping 9b12c3296a4e22d71315a127cf4bbf3653b63273; unique-anchor correction 4a8825ed0be6b8efc19c8986fca955d9975fe5dd; identity verifier 463fa7b3ee036f8af3ccdd32e5b5efd6f0ec02c0.
- Latest overlay validation run #85 (ID 50577486328, head 4a8825ed0be6b8efc19c8986fca955d9975fe5dd) is pending; earlier runs were cancelled by newer commits. Do not count cancelled or pending runs as successful.
- Remaining limitations are unchanged: direct-link opening, existing chat contents, message search, public posts, and media are not filtered or classified; no automatic +18 detection.

## 2026-12-20 — Canonical Safe Content Guard integration
- Finalized the hide hook at DialogsActivity.getDialogsArray(), the UI's canonical visible-dialog array boundary. This keeps list rows, adapter positions, frozen snapshots and drag/swipe lookups aligned instead of filtering only inside the adapter.
- The rule applies to the default dialogs list (including unread-only list data) and custom folder tabs 7/8. DialogsSearchAdapter also filters explicitly marked chat peers in local, recent and remote peer search.
- Removed the redundant DialogsAdapter-level filter to avoid filtering/copying the same array twice.
- Latest validation run #90 (ID 50577569080, head 45a205349ff9bfd7c87244f7e7ad34f9576ca643) is pending. Runs #81–89 were cancelled by newer commits and are not passes.
- Remaining gaps: direct-link opening, already-open chat contents, global message search results, public posts and media are not yet filtered/classified. No automatic +18 detector exists.

## 2026-12-20 — Safe Content Guard search and direct-open coverage
- Extended filtering to frozen dialog snapshots so hidden peers do not reappear during list transitions.
- Search now excludes messages returned from marked chats, forum-search messages for marked chats, and public-post results whose source peer is marked.
- ChatActivity now rejects direct opening of a manually marked group/channel and displays a localized notice. Marking the currently open channel/group closes that view after the encrypted save succeeds.
- Added English and Arabic blocked-open strings. Added missing imports for Toast and TLRPC in the overlay generator.
- Workflow #96 (ID 50577924546) reached overlay application but failed in the verifier because it expected a one-line token while the actual Java call was line-wrapped. The verifier was corrected in commit 2059214d064951ec43af702ecd42decd8e2f8c00. The corrected validation run #97 (ID 50578012005) had entered progress but was still in the source-restore step when this checkpoint was recorded; no pass is claimed.
- Overlay workflow validates Python syntax, restores pinned source, applies overlays and token/XML checks. It does not compile Java/Gradle or build/test an APK.
- Still not included: automatic +18 classification, image/video/audio classification, filtering media already visible/downloaded, or filtering message contents inside other surfaces outside the covered search paths. Manual marking is the classification source.
- No APK build, main-branch change, release, signing-key change, or notifications.

## 2026-12-20 — Safe Content Guard validation result
- Corrected overlay validation run #97 (ID 50578012005) completed successfully on code head 2059214d064951ec43af702ecd42decd8e2f8c00.
- All workflow steps passed: Python overlay syntax, pinned-source restore/revision check, application of all current overlays, and overlay verifier including Safe Content Guard checks.
- This is overlay application/token/XML validation only. It is not Java/Gradle compilation, APK creation, emulator testing, or physical-device testing.
- Documentation-only follow-up commits: PROJECT_STATE 18738fb359c3637f20e635b17ba4338ac7afad18; AUDIT 9baac4e8236ed0a6cba28379475e556b5cb4434d.


## 2026-12-26 — First-launch welcome preview and validation
- Added a branded first-launch welcome dialog in `DictatorWelcome.java`, linked to the official channel `https://t.me/Dictator_channel2`, with English and Arabic strings.
- Choosing Continue in preview records a local one-time preference. The screen explicitly states that membership verification is not configured and preview mode is non-enforcing; tapping Join does not falsely mark membership as verified.
- Updated the overlay generator and acceptance verifier so the welcome class, LaunchActivity integration and localized resources are regenerated and checked from the pinned Telegram source.
- Overlay validation run #100 (ID `51963758779`) on commit `7cbaeff90b4b93ed0b6e13c918d7e46f55afd8a9` completed successfully. Python syntax, pinned source restore/revision check, overlay application and verifier all passed.
- This is overlay integration validation only. Java/Gradle compilation, APK creation, emulator testing and physical-device testing remain unverified. The mandatory server-side channel membership gate remains OPEN until a secure server-side bot/admin verification service is configured; do not represent the preview as enforcement.
- Continue preserving every item in `APPROVED_FEATURES.md`. No notification work, paid infrastructure, main-branch change, signing-key change or release was performed.


## 2026-12-26 — Remaining approved scope resumed
- User instructed to resume implementation of the remaining approved Dictator Gram features; no scope is dropped. Continue on feature/full-approved-scope only. Do not touch main, signing configuration, or paid infrastructure. Firebase and notification work remain excluded.
- User requested story viewers to remain visible after their normal Telegram viewer-list expiry without adding a private server.
- Pinned-source review of SelfStoryViewsPage.ViewsModel confirms that Telegram stops returning non-Premium viewer lists after the expiry window. A local encrypted snapshot can preserve only viewer rows actually fetched before expiry; it cannot recover viewers that were never loaded, discover new viewers after expiry, or sync to another installation.
- Proposed local Story Viewer Vault acceptance criteria: AES-GCM encrypted on-device cache; scope by signed-in Telegram user ID, account slot, story owner peer and story ID; bounded storage; restore cached rows only after Telegram expiry; never issue an expired-view request or fabricate viewers; restore locally stored user profiles; disclose that partially loaded lists remain partial. No separate server required.
- This is a source-reviewed implementation plan only. The Story Viewer Vault code has not yet been committed or tested. Continue with guarded overlay implementation, then validate overlay, Java/Gradle build, APK, emulator and physical device separately.


## 2026-12-26 — Telethon capabilities belong inside Dictator Gram
- Clarification: the user wants Telethon-style user-account capabilities integrated into the native Dictator Gram Android app, not a separate Termux companion script.
- Dictator Gram remains based on the pinned official Telegram Android/MTProto client. Do not embed a Python runtime or Telethon as a parallel login/session stack.
- Port only the needed, officially supported MTProto behavior into the existing Java client, reusing its authenticated account sessions, network layer, rate-limit handling, local user cache and lifecycle.
- Immediate target: native Story Viewer Vault. Hook the existing SelfStoryViewsPage paginated viewer responses, save only ordinary viewer rows returned by Telegram to an account/story-scoped AES-GCM Android Keystore cache, and render cached rows after Telegram's normal expiry gate. Do not make expired-view requests, fabricate entries, or promise recovery of viewers never fetched.
- The standalone tools/story-viewer-vault helper was a misunderstanding and is removed. No Termux/Python setup is part of the app feature.
- Next work: implement the native Java overlay against exact pinned-source anchors, extend the overlay verifier, run overlay validation, then separately attempt Java/Gradle compilation and APK/device tests. Do not claim those tests passed until confirmed.


## Native Story Viewer Vault implementation — 2026-12-26
- Added `DictatorStoryViewVault.java` to the overlay generator. It captures only ordinary `TL_storyView` rows from the existing `SelfStoryViewsPage` MTProto response; it issues no extra Telegram requests and uses the already authenticated account.
- Records are encrypted with AES-GCM using an Android Keystore key and scoped by Telegram owner ID, local account slot, story peer ID and story ID. Each story is bounded to 5,000 viewer records. Names/usernames and returned view timestamps are cached for display.
- When Telegram's normal expiry gate is active for a non-channel story, the model attempts to restore cached rows, populates the local user cache, and displays the locally saved subset without querying Telegram after expiry.
- Limitations remain: only viewer pages already fetched are retained; partial pagination stays partial; cache is local to this installation and is lost if app data/Keystore key is lost. Channel reaction/repost lists are not included. No Telethon runtime or second login/session store is added.
- This is a source overlay implementation, not a verified build. Overlay application, Java/Gradle compilation, APK, emulator and physical-device tests are still required.


## 2026-12-26 — Native Story Viewer Vault overlay validation passed
- Corrected the guarded import anchor in `SelfStoryViewsPage.java` to match the exact pinned Telegram source text.
- Overlay validation run #104 (ID `52001566999`) on commit `75627527fc0673f13c1e37dae8eef1d1deb8ca5e` completed successfully. Python syntax, pristine pinned-source restore, revision verification, all overlay application and the full overlay verifier passed.
- This confirms the generated Java source and its hooks are inserted by the overlay pipeline; it does **not** prove Java compilation, Gradle APK build, emulator behavior, or physical-device behavior. Those remain outstanding.
- Story Viewer Vault limitations remain: only fetched rows, local installation only, no post-expiry network request, no recovery of never-loaded viewers, and no channel reaction/repost rows.


## 2026-12-28 — Seven-account capacity implementation queued in overlay
- Approved capacity: **7 simultaneous Telegram account slots** for all users; this is a client-side capacity change, not a Telegram server-side account entitlement.
- The pinned upstream source uses Java UserConfig.MAX_ACCOUNT_COUNT = 4, a default count of 3, and a separate native JNI MAX_ACCOUNT_COUNT = 5. All three must be aligned; changing Java alone would leave native connection-manager arrays undersized.
- The overlay now targets Java account arrays/loops, native JNI arrays/loops, account-add screens, and stale Premium-only account-limit messaging. Existing account data remains stored in separate Telegram account slots; no migration or deletion is intended.
- Dictator_Tools- has been reintroduced into this repository as project instructions and focused skills (workflow, DUCS routing, architecture/performance, code review, and test engineering). The central toolkit remains separate; no runtime dependency or external package is added.
- Overlay application and verifier checks are required before treating this change as accepted. Java/Gradle compilation, APK, seven-account login/switch runtime, emulator, and physical-device tests remain outstanding until independently confirmed.


## 2026-12-28 — Seven-account gate review follow-up
- Static review found that the first seven-slot overlay still left Premium-only account reservation/limit branches in the three account-add entry points. The overlay now removes those branches and the free-slot subtraction from UserInfoActivity, LogoutActivity, and MainTabsActivity.
- Premium checks used by unrelated features (for example animated emoji and app icons) remain unchanged; the change is limited to account capacity.
- The acceptance verifier now checks all three entry points for residual Premium account gates and limit-sheet calls.
- Follow-up validation run #110 (ID 52382639300, head 897c9d7ef70db25bc19d8988868862e788ea8378) completed successfully. Python syntax, pristine pinned-source restoration, pinned revision verification, overlay application, and the full acceptance verifier all passed.
- No Java/Gradle compile, native build, APK, emulator, or device test has been performed for this follow-up.


## 2026-12-28 — Debug APK pipeline enabled on development branch
- Updated `.github/workflows/android-apk.yml` so pushes affecting the build workflow, overlay scripts, or project validation documents on `feature/full-approved-scope` queue a debug APK build; manual workflow_dispatch remains available.
- The build uses the pinned Telegram source SHA `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7`, applies branding, feature and AI overlays, runs `verify_dictator_overlays.py`, disables Firebase Google Services integration, then compiles `assembleAfatDebug`. API credentials are read only from GitHub Actions secrets and are never logged.
- Build run #52 (ID 52384266953; commit `fb4653efcec2f8986e38ecd8a14c8967e003bbf5`) has been queued. No APK exists until that run completes and uploads its artifact.
- `main` remains unchanged. No signing keys or release-signing settings were changed.


## 2026-12-31 — Usage time and Focus mode scope
- Approved implementation direction: local foreground-only usage tracking, configurable daily limit including one hour, remaining-time display, five-minute warning, voluntary break/extension prompt, 25-minute focus session, optional five-minute break, midnight reset, and manual reset.
- No Usage Access permission, Firebase, server, or background service. No forced lockout.
- Arabic and English UI, Settings entry and runtime tracking are still to be implemented and validated. No APK/device acceptance is claimed.
- Previous build #70 failed because ChatActivity passed an integer resource ID to a CharSequence overload. The overlay now converts the OK label using LocaleController.getString(...); a new build must verify this correction.


## 2027-01-01 — Dictator Luxury visual refresh
- Added a custom first-run **Dictator Luxury** theme overlay: charcoal surfaces, restrained crimson active states, electric-blue informational accents, softer text contrast, graphite incoming bubbles, and muted-wine outgoing bubbles.
- The theme is derived from the pinned upstream dark theme, so it does not add fonts, image assets, UI libraries, blur effects, or animation loops.
- Added `DictatorThemeInstaller`: it applies only when the global settings do not already contain a selected theme and records successful installation. Existing user-selected themes are preserved.
- Updated the overlay verifier to check palette keys, theme asset, installer guard, and LaunchActivity hook.
- Added `DESIGN_SYSTEM.md` documenting tokens, interaction principles, and verification boundaries.
- Commits: `88e3b2b` (theme generation/installer), `a1f6f37` (acceptance checks), `f284d49` (design documentation).
- Upstream anchor review: `Theme.loadWallpaper(true);` occurs once in pinned LaunchActivity; Theme.applyThemeFile and Theme.ThemeInfo are public; MessagesController.getGlobalMainSettings is public; all 38 palette keys exist in pinned darkblue.attheme.
- Status: source changes committed on `feature/full-approved-scope`; CI overlay validation and APK build must complete before claiming integration/build success. No APK, emulator, screenshot, or physical-device visual test is claimed.


## 2027-01-02 — APK build #86 and horizontal Inbox tabs
- Android APK workflow run #86 (53205187687) completed successfully for pre-tab commit d2d7741199ab9c35530c1b925a5afee2944d1406. Gradle :TMessagesProj_App:assembleAfatDebug, APK collection, and artifact upload all succeeded.
- Artifact Dictator_gram-debug-86 exists (146,004,024 bytes; SHA-256 f5409166fad092bb2720b51cba635095df487fdbf512be46da1b243f6fdbf76b; expires 2027-01-15). This artifact does not contain the horizontal Inbox tab changes below.
- Replaced the prior action-bar category picker with a real horizontal, scrollable local tab strip: All, People, Groups, Bots, Channels, Unknown. The strip is limited to the ordinary main inbox and uses existing peer flags for classification; Telegram server-side folders are not changed.
- Kept the archive folder sentinel in category-filtered results and retained account-scoped category preferences. The existing unread-only category path remains filtered through the same local classifier.
- Updated overlay acceptance checks for the horizontal strip and archive sentinel.
- Changes are on feature/full-approved-scope; commits: 16017158b4f8a39c4268a278b0eed318d5268c6a (implementation), a04401c56ad5d9807282539ce6510421e53206a0 (verifier).
- Pending: fresh overlay CI, Gradle compilation for the new tabs, APK artifact, and RTL/English/device visual QA. No claim is made that these new changes have compiled or run on-device.

- Follow-up static-review correction: the acceptance verifier now checks the multiline Java createTabs signature as separate anchors; the next fresh CI run must validate the complete overlay after this correction.


## 2027-01-02 — CI queue recovery and Focus Mode countdown
- Latest verified overlay validation: run #142 (53217177999) on commit aee7578f74e663ad9ce7a1ab550e339647aa2f9e — success. This validates Python syntax, pinned source restoration, overlay application, and verifier checks only; it is not a Gradle/APK/device test.
- APK run #92 (53214728801) was cancelled after remaining stuck at the Gradle assemble step; APK collection and artifact upload never started. APK run #96 (53217177961) was also cancelled while queued. Neither run produced an artifact. The latest-wins concurrency policy is now enabled, but a fresh workflow_dispatch is still required because the available GitHub connection cannot dispatch a workflow.
- Updated APK workflow concurrency to `cancel-in-progress: true` so a newer branch build supersedes stale in-progress/queued builds rather than blocking the latest source indefinitely. This is a CI policy change only; it does not touch `main`, release signing, or publishing.
- Focus Mode's Take a break flow now uses a five-minute countdown dialog, a finite snooze deadline, an explicit end-break action, expiry reminder, and dialog/handler cleanup on backgrounding. Overlay verifier checks these paths. Still requires a successful fresh Gradle build and on-device behavior test.
- Do not distribute APK #86 as the current build: it predates Inbox tabs and Focus Mode fixes. No current APK artifact is verified yet.
