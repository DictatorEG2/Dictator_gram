# Dictator_gram — Phase 0 Source & Feasibility Audit

**Audit date:** 2026-12-19  
**Status:** Preliminary findings remain open. The current guarded overlays passed pinned-source integration validation in run #62; Java/Gradle compilation, APK build/install, runtime verification, untouched-upstream baseline and reproducibility review remain open.  
**Target:** Android client using Telegram's official network  
**Working branch:** feature/full-approved-scope  
**Source layout:** Telegram source is checked out by GitHub Actions at build time from a pinned upstream commit; the repository contains guarded overlay scripts and workflow configuration, not a vendored Telegram source tree.**

## 1. Upstream source

- The README identifies the repository as the official Android app source and gives the clone URL `https://github.com/DrKLO/Telegram.git`.
- Opening files under DrKLO/Telegram redirects to `TelegramMessenger/Telegram-Android`; treat TelegramMessenger/Telegram-Android as the canonical GitHub location for the inspected current tree, while retaining the DrKLO clone URL as the documented clone endpoint.
- Clone with recursive submodules: `git clone --recursive --shallow-submodules ...`.
- The README says Android Studio 2025.1.4, Android SDK 36 and NDK 27.2.12479018 are required. However, the inspected current root build.gradle declares Android Gradle Plugin 9.5.2 and Kotlin Gradle Plugin 2.2.10. The README's Studio version must therefore be cross-checked against the actual wrapper and current Android Studio compatibility before pinning CI.
- The app module also requires CMake 3.22.1 and builds native targets `tmessages.49` and `twidget`.

References:
- https://github.com/DrKLO/Telegram
- https://github.com/TelegramMessenger/Telegram-Android
- https://core.telegram.org/reproducible-builds

## 2. License and branding

- The repository metadata identifies GPL-2.0, and the checked-in LICENSE begins with GNU General Public License Version 2, June 1991.
- The README explicitly requires publishing the app's code to comply with the licenses. Preserve upstream copyright/license notices and include the full license when redistributing.
- Submodule and third-party dependency licenses/notices still require a separate inventory before distribution.
- Dictator_gram must keep distinct branding and must not use Telegram's official paper-plane logo or imply official endorsement.
- App store descriptions and the in-app introduction must clearly disclose that the app uses the Telegram API and belongs to the Telegram ecosystem.
- API Terms prohibit “Telegram” in the app title unless preceded by “Unofficial”; Dictator_gram does not need that word in its title.
- This is a technical audit, not a legal opinion.

References:
- https://github.com/TelegramMessenger/Telegram-Android/blob/master/LICENSE
- https://github.com/TelegramMessenger/Telegram-Android/blob/master/README.md
- https://core.telegram.org/api/terms

## 3. API identity, sessions, and accounts

- A third-party app must obtain its own `api_id` and `api_hash` through Telegram's API development tools. The sample API ID in upstream source is not suitable for end-user distribution.
- Telegram states that unofficial API clients are monitored for abuse; the app must follow API Terms and security guidelines.
- Each signed-in account must have isolated authorization/session data and secure local storage.
- Do not confuse multiple user accounts with parallel main sessions for one account. Telegram's `tmp_sessions` value controls parallel main sessions per account; when absent or <=1, only one main session may be used. Exceeding the advertised count can invalidate authorization.
- The reviewed public docs do not establish a simple universal “more than three accounts” cap for a third-party UI. Validate against the upstream account manager, server responses, device memory and rate limits; never promise unlimited accounts.

References:
- https://core.telegram.org/api/obtaining_api_id
- https://core.telegram.org/api/terms
- https://core.telegram.org/api/datacenter

## 4. Feature feasibility findings

| Feature | Preliminary feasibility | Constraints / implementation note |
|---|---|---|
| Independent UI, Arabic RTL, themes | Client-side | Substantial UI work and regression testing; preserve core client behavior. |
| Multiple accounts and quick switching | Client-side + API sessions | Keep session isolation; validate account count and resource impact. |
| Story composer | API-supported | Must call canSendStory and respect Premium, active-slot, weekly/monthly limits, media limits, privacy rules and permissions. |
| Story Vault | Local-only | Archive user-selected media locally; distinguish local copy from server-published story. |
| Story viewer list | API-supported with restrictions | Viewer list availability/retention varies; non-Premium viewer data can expire after story expiration. Channel story interaction list has admin restrictions and is not equivalent to a personal viewer list. |
| Multiple message reactions | API-supported within limits | API accepts a vector of reactions; user maximums, chat-specific limits, allowed reaction set and Premium rules apply. |
| Search, folders, saved items | Client-side + available API data | Cross-account search must remain within data accessible to each logged-in session. |
| Download manager | Client-side + transfer implementation | Pause/resume depends on transfer state and underlying implementation. |
| Notifications | Android + Telegram updates | Delivery is affected by Android background and vendor battery policies; cannot guarantee delivery. |
| Privacy locks and local encrypted library | Client-side | Must not alter Telegram read/typing/last-seen/self-destruct semantics in prohibited ways. |
| Dictator AI over Telegram message content | **Policy conflict — blocked pending clarification** | Telegram API Terms prohibit using/accessing/aggregating Telegram data to train, fine-tune, or otherwise develop, enhance, or deploy AI/ML models. Do not implement processing of Telegram chat content by an external or local AI model unless Telegram provides authoritative clarification that the intended use is allowed. |
| Encrypted backup | Client-side | Do not export or expose session credentials; define key recovery and integrity verification. |

References:
- https://core.telegram.org/api/stories
- https://core.telegram.org/api/reactions
- https://core.telegram.org/api/terms
- https://core.telegram.org/api/datacenter

## 5. Build and CI feasibility

Verified from the inspected current source files:
- Root build.gradle declares Android Gradle Plugin 9.5.2, Google Services 4.5.0, Huawei AGConnect 1.9.6.301, Firebase Crashlytics Gradle 3.0.8 and Kotlin Gradle Plugin 2.2.10.
- TMessagesProj/build.gradle declares compileSdk 36, buildTools 36.0.0, NDK 27.2.12479018, Java source/target 17, minSdk 23 and CMake 3.22.1.
- The app module builds native targets `tmessages.49` and `twidget`; this is not a lightweight pure-Java build.
- The app module includes Firebase Messaging and multiple Google Play Services dependencies. The README instructs developers to configure their own Firebase apps/configuration and BuildVars values.
- The inspected root gradle.properties sets `org.gradle.jvmargs=-Xmx8g -XX:MaxMetaspaceSize=1g`, daemon enabled and parallel execution enabled. This is a high memory budget and must be measured/tuned on CI rather than copied blindly.
- The README lists Android Studio 2025.1.4, but the current root plugin versions are newer than the README's versioned instruction implies. Exact Gradle wrapper version and compatible Studio release remain unverified.
- GitHub standard Linux runner for public repositories: 4 CPUs, 16 GB RAM, 14 GB SSD; free and unlimited for public repositories. Plausible build host, but disk space, recursive submodules and native NDK build are risks to measure.
- Android Gradle Plugin 8.x requires JDK 17 or newer; verify AGP 9.5.2's exact JDK/Gradle compatibility before pinning the workflow.
- GitHub Actions workflow `.github/workflows/android-apk.yml` exists and Build #34 completed successfully with the Dictator_gram overlay on pinned upstream commit `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7`.
- Build #34 proves the overlay compiled and an APK artifact was uploaded; it does not prove on-device behavior or feature acceptance.
- A separate untouched-upstream baseline build and reproducibility comparison remain open.

References:
- https://github.com/TelegramMessenger/Telegram-Android/blob/master/build.gradle
- https://github.com/TelegramMessenger/Telegram-Android/blob/master/TMessagesProj/build.gradle
- https://github.com/TelegramMessenger/Telegram-Android/blob/master/gradle.properties
- https://docs.github.com/en/actions/reference/runners/github-hosted-runners
- https://developer.android.com/build/jdks

## 6. Open verification items before Phase 0 exit

1. Inspect the exact Gradle wrapper (if present), plugin compatibility and current stable release tag/commit.
2. Inventory every submodule and third-party dependency license/notice.
3. Inspect full module configuration, package/application ID strategy, ABI filters, targetSdk, Firebase config and BuildVars.
4. Map account, story, reaction, notification, download, search, storage and UI source modules in the checked-out source tree.
5. Verify app-specific api_id/api_hash acquisition and secure configuration; keep credentials out of Git.
6. Obtain authoritative clarification for AI processing of Telegram-originated content; otherwise keep that capability blocked/out of scope.
7. Build a separate untouched upstream debug variant on GitHub Actions and compare its build time, disk/memory use, artifact and failures against the overlay build.
8. Define upstream update policy (pin release tags/commits, compare upstream changes, merge/rebase only on a dedicated branch).

## 7. Current decision

**Proceedable:** source-based Android client, distinct branding, API-compliant client features, local-only storage, CI prototype on a dedicated branch.

**Conditional:** license/dependency compliance, app-specific API credential handling, signing and reproducibility review. Notification/Firebase feature work is explicitly excluded by the owner.

**Blocked:** AI processing of Telegram-originated content until authoritative policy clarification.

**Not started:** vendoring the upstream source tree, creating production signing material, or publishing an APK. The CI workflow does fetch the pinned upstream source temporarily and applies the current guarded overlay.


## 8. Owner-approved additions — feasibility updates (2026-12-13)
| Addition | Boundary | Feasibility / hard limit |
|---|---|---|
| Bot accounts / fleet | Telegram Bot API + local | Multiple owned tokens can be stored locally encrypted. Bot API is not MTProto: bots cannot impersonate users or perform user-only operations; permissions, rate limits and chat membership apply. |
| Unified Inbox | Local + Bot API/MTProto | Feasible for chats accessible to each identity; must show the receiving identity and route replies through that same identity. |
| Smart Operations / Saved Commands | Local orchestration + official APIs | Feasible for permitted operations only; implement throttling, duplicate prevention, stop and per-target results. |
| Session Manager | Telegram API/server | List/revoke only where official account-session APIs expose the data and authorize the action. |
| Official custom emoji reactions | Telegram API/server | MTProto defines reactionCustomEmoji and setChatAvailableReactions. Telegram TDLib documentation says channel custom emoji reactions are limited by channel boost level; server validates document and returns errors such as DOCUMENT_INVALID / REACTION_INVALID. Test on actual channel and official client. |
| Arbitrary sticker as official reaction | Telegram API/server | Not guaranteed. Custom emoji reaction documents and ordinary sticker documents are distinct concepts; do not assume any sticker can be used as a reaction. |
| Contextual sticker action beside message | Client + Telegram API | Feasible as a UI affordance to send a sticker in message context (for example, as a reply) if the underlying send method supports it. It is not the same as a reaction counter. |
| Extended bio | Client + server validation | Local editor can accept longer drafts; cannot override Telegram's server-side bio length validation. Offer a local-only extended note when server rejects. |
| Smart Caption | Client + server validation | Preserve full user text locally and split overflow into an explicitly previewed follow-up message; cannot override server caption limits. |
| Privacy Shield / Anti-OSINT | Local | Protect local data and minimize app-side exposure. Cannot hide server-visible public-group membership from external Telegram bots or change Telegram's server visibility. |
| Encrypted backup | Local | Feasible for selected app data with integrity checks. Exclude session credentials, API hash and bot tokens by default; never claim recoverability without a defined key-recovery path. |
| Delete account shortcut | Android link | Opens Telegram's official deletion page; final authentication/deletion is external. |
| Notifications | Excluded by owner | No new notification work; retain upstream baseline only if necessary. |

The owner explicitly requested no notification work. This overrides older draft requirements for a notification center, notification diagnostics, notification history, and per-account notification enhancements. Keep this audit current as the upstream source is inspected and features are implemented.

## 9. Build status correction
- GitHub Actions run #14 succeeded on 2026-12-13, run ID `49060491234`, commit `3feb113dda6627805eb19f3b6e855e8f56fe1847`.
- That run built upstream Telegram Android with the Dictator_gram app identity/branding overlay. It did not implement the independent UI or the approved feature set and is not accepted as completed product delivery.
- The workflow still fetches upstream `master` dynamically; pinning a reviewed upstream SHA and auditing source integration remain open.


## 10. Upstream source inspection — custom channel reactions
- Inspected Telegram Android upstream `master` at commit `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7` (2026-12-08).
- The upstream tree already contains `Components/Reactions/ChatCustomReactionsEditActivity.java`. It provides a custom-emoji selector, allows selecting custom emoji from sticker/emoji packs, creates `TL_reactionCustomEmoji` values with the selected document IDs, and submits them through `MessagesController.setCustomChatReactions`.
- `ChatEditActivity` routes channel reaction settings to `ChatCustomReactionsEditActivity`; that screen checks channel boost level and refuses application when the required level is not met.
- This confirms that **custom emoji from eligible packs can be configured as real channel reactions**, not merely local decorations, when Telegram accepts them. The existing upstream UI already includes a link to create a pack at `https://t.me/stickers`.
- The older `ChatReactionsEditActivity` is a separate legacy editor for standard reactions; do not confuse it with the channel custom-reaction editor.
- Remaining Dictator_gram work: add a clearly visible, easy-to-find **Add custom emoji/sticker** affordance in the channel reaction flow; preserve Telegram's boost and entitlement checks; improve Arabic/English presentation; and verify the resulting reaction from an independent official Telegram client. Ordinary sticker documents that are not valid custom-emoji reaction documents must not be accepted as server reactions.
- Upstream pin candidate for reproducible integration: `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7`. Do not silently follow `master` for a release build; pin and audit the selected revision.


## 11. Historical scope reconciliation
- Earlier owner-approved v1.1 scope explicitly included Dictator AI, local library, Conversation Backup, Control Center, Activity Dashboard, and comprehensive common Telegram pain-point remedies. These requirements were previously not fully represented in the consolidated feature register; they are restored in APPROVED_FEATURES.md.
- Dictator AI is approved only for permitted non-Telegram/user-provided content while AI/ML processing of Telegram-originated content remains blocked pending authoritative policy clearance.
- Local library and Conversation Backup must be encrypted, user-selected, integrity-checked and clearly distinguished from live/cloud Telegram content; credentials and bot tokens are excluded by default.
- The later owner instruction to omit all notification work overrides older v1.1 requirements for notification center, quiet hours, history, diagnostics, per-account notification enhancements and Firebase/push. Only upstream baseline compatibility may remain if required.
- The full pain-point categories are recorded in APPROVED_FEATURES.md; every item requires its own implementation status and evidence. Do not mark the scope complete based on documentation or build success.


## 12. Latest overlay validation checkpoint — 2026-12-19
- Run #60 (ID `50539848822`), job `155944970964`, validated commit `93f6f16284314421e60f13c39ca6f2451576eb25` on `feature/full-approved-scope`.
- Python overlay syntax, pinned Telegram source restoration, pristine-source reset, exact upstream revision check, overlay application and the post-overlay acceptance verifier all succeeded.
- This specifically validates source-overlay integration for the encrypted local reaction-rule store, legacy plaintext migration safeguards, and existing overlay features. It does **not** prove Java/Gradle compilation, APK generation, installation, runtime behavior, or device acceptance.
- No APK workflow was triggered. `main`, release signing configuration and publishing remain untouched.
- Next implementation priority: complete the local Workspace/Saved Vault foundation, then audit account switching against the pinned upstream source before making any account-limit changes. Preserve the owner's no-notifications decision.


## 12. Workspace and latest overlay checkpoint — 2026-12-20
- Added `DictatorWorkspace.java` as an encrypted, local-first link/reference store.
- Storage uses Android Keystore-backed AES-GCM. The saved record currently contains title, HTTP(S) URL, tags and save timestamp.
- URL validation rejects unsupported schemes, missing hosts, embedded user-info and URLs longer than 2,048 characters. Opening uses Android's standard `ACTION_VIEW` intent.
- The Workspace does not read Telegram messages, perform background synchronization, or create notifications.
- Current implementation is deliberately a foundation, not the complete approved Workspace: folder management, search, editing/deletion, file references, reminders, export, and conversation associations remain unimplemented.
- GitHub Actions overlay validation run #62 (ID `50540779461`), job `155947931212`, commit `9d655757acf8cd9f9f735b2213df1394b02b17da`, completed with **success**. It verified Python overlay syntax, restored and checked the exact pinned Telegram source, applied all overlays, and passed the post-application verifier.
- Run #62 did not execute Java/Gradle compilation or create an APK. Device installation, runtime behavior, Keystore behavior across backup/restore/reinstall, and feature acceptance remain unverified.
- No release, merge to `main`, signing-key changes, notification work, or paid-service additions were performed.


## 13. Account-capacity audit — pinned source, 2026-12-20
- `UserConfig.MAX_ACCOUNT_DEFAULT_COUNT` is 3 and `UserConfig.MAX_ACCOUNT_COUNT` is 4. `UserConfig.Instance` is allocated with exactly `MAX_ACCOUNT_COUNT`; `AccountInstance.Instance` and numerous account-scoped Java controllers use the same fixed capacity.
- `UserConfig.getMaxAccountCount()` returns 3 without Premium and 5 if any active account is Premium. This conflicts with the Java fixed capacity of 4 and the `isValidAccount()` upper bound of 4. It is unsafe to treat the Premium return value as proof that five Java account slots exist.
- The inspected native `TMessagesProj/jni/tgnet/Defines.h` independently defines native `MAX_ACCOUNT_COUNT 5`, while Java remains at 4. Native capacity does not remove Java array/index limits.
- `LogoutActivity` gates Add Account using the Java `MAX_ACCOUNT_COUNT` value. `UserInfoActivity` enumerates account slots using the same bound, while its Premium upsell text relies on `getMaxAccountCount()`. This is further evidence that simply changing one constant would leave inconsistent paths.
- `LaunchActivity`, `UserConfig`, `AccountInstance`, account-scoped controllers, JNI arrays and account selectors all participate in account lifecycle. Search results show many Java singleton arrays sized from `MAX_ACCOUNT_COUNT`, including Business controllers, BirthdayController, BotGuardHelper, MemberRequestsController, QR backdrops and SIM binding. The source-wide inventory is not yet exhaustive.
- Decision: **do not patch the account count yet**. First enumerate every Java/native fixed-size array, hard-coded account slot/index check, selector and login/session lifecycle assumption, then choose a single coherent capacity and test login, logout, switching, data isolation, push/background services and native calls. The desired in-group account switcher should be implemented as a UI/action layer over valid pre-existing accounts, not by bypassing server permissions or creating extra sessions.


## 14. Account-indexed storage and native-boundary inventory — follow-up
A repository-wide code search at the pinned revision found additional arrays and singleton/controller storage sized directly from `UserConfig.MAX_ACCOUNT_COUNT`. The inventory includes (non-exhaustive, grouped for review):
- Core identity/session and networking: `UserConfig`, `AccountInstance`, `ConnectionsManager`, `NotificationCenter`.
- Messaging/data services: `FileLoader`, `StatsController`, `ContactsController`, `DownloadController`, `LocationController`, `SecretChatHelper`, `HashtagSearchController`, `FileRefController`.
- UI/product controllers: `NewsSettings`, `NewsTranslator`, `QrBackdrops`, `QrShareServer`, `SelectAnimatedEmojiDialog`, `ChatThemeController`.
- Business/bot/wallet features: `BusinessChatbotController`, `BusinessLinksController`, `TimezonesController`, `QuickRepliesController`, `BotGuardHelper`, `BotForumHelper`, `BotStarsController`, `GramWallet`, `GramWalletStaking`.
- Background/OS integrations: `SMSJobsNotification`, `SMSJobController`, `ImportingService`, `StopLiveLocationReceiver`, `LocationSharingService`, `AutoDeleteMediaTask`, `MusicPlayerService`, `PushListenerController`, `VoIPPreNotificationService`.
- Additional controllers surfaced include `BirthdayController`, `MemberRequestsController`, `UserListPoller`, `FeedReports`, `FactCheckController`, `GiftAuctionController`, `SimBindController`, and `EphemeralMessagesHelper`.
- The JNI layer has its own account-count definition and account-indexed connection arrays. The Java/native boundary and all direct numeric bounds still require line-by-line review.
- Existing Telegram account-selection UI already enumerates active account slots and switches using the app's native `switchToAccount` flow (e.g. settings, main profile-tab long press, and account-selection dialogs). The in-group switcher should reuse this established lifecycle rather than construct sessions or mutate `UserConfig.selectedAccount` directly.
- A code search alone is not proof that every fixed-size structure has been found. No account capacity changes have been made.


## 15. In-chat account switching — navigation lifecycle review
- Inspected the exact pinned Telegram Android source at commit `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7`, specifically `ChatActivity` and `LaunchActivity`.
- `ChatActivity` stores the active account in its inherited fragment context and stores the open conversation as `dialog_id`; the conversation constructor is argument/bundle-driven. This is important because a raw dialog ID alone is not sufficient evidence that the same peer is addressable under another account.
- `LaunchActivity.switchToAccount(account, removeAll)` performs the official lifecycle: pauses the previous account's connections, changes `UserConfig.selectedAccount`, calls `checkCurrentAccount()`, posts `activeAccountChanged`, removes/rebuilds navigation fragments, creates `MainTabsActivity`, then resumes the new account. With `removeAll=true`, it clears the existing chat navigation stack.
- Therefore, invoking `switchToAccount(target, true)` directly from a chat would close the current chat and lose its navigation context. Reopening must be a deliberate second phase after the account lifecycle completes.
- Safe design direction: capture only a minimal, non-secret navigation snapshot (peer identity resolvable in target account, topic/thread ID where valid, optional message anchor, and source account ID); ask the user to confirm the destination account; switch through the existing `LaunchActivity` method; then resolve the peer against the target account's own cache/API and reopen only if the target account can access it. If resolution fails, remain on the target account's main screen with a clear explanation and no attempt to impersonate or bypass membership.
- Do not copy drafts, reply targets, selected messages, secret-chat state, payment state, or account-specific peer access hashes across accounts. Draft/context restoration needs separate review because it can leak data between identities.
- The current pinned source inspection did not yet identify a verified, stable insertion point for an in-chat account selector, nor a tested callback path to restore a chat after `switchToAccount`. **No in-chat switcher code has been added yet.** Do not mark this feature implemented until the insertion point, peer resolution, navigation restoration and failure handling are validated in source and build tests.
- This review is source inspection only; no Java compilation, APK, emulator or physical-device test was run.


## 16. First in-chat account-switcher implementation checkpoint
- Added a guarded menu action to ordinary group/channel chats when at least two Telegram accounts are already activated. It uses Telegram's existing `AlertsCreator.createAccountSelectDialog` account picker.
- On selection, the overlay captures only the numeric chat ID, invokes `LaunchActivity.switchToAccount(account, true)`, creates a fresh `ChatActivity` with the same `chat_id`, explicitly sets its account before fragment creation, and presents it through the normal `LaunchActivity.presentFragment` navigation API.
- Scope is deliberately limited to ordinary group/channel conversations (`chatMode == 0`, no active topic/thread, no encrypted chat). It does not alter account capacity or create sessions.
- It does not carry drafts, reply targets, message selections, access hashes, secret-chat state, or topic context across accounts. The destination account must already have the peer available in its own local Telegram data; if the fragment cannot open, the app shows an unavailable message. No membership/access bypass is attempted.
- The overlay generator and post-application verifier were updated, including English and Arabic strings. The pinned upstream source was rechecked: all three guarded patch anchors occur exactly once, and the chosen `msg_contacts` drawable is referenced by the pinned source.
- **Not yet build-verified:** no Java/Gradle compile, APK, emulator, or physical-device test has been run. GitHub Actions validation has not returned a run for the latest commit, so overlay application and verifier execution remain pending. Treat this as implemented in the overlay, not accepted or shipped.
- Follow-up review: test switch to a second account that is a member of the same group; test a target account with no local peer data; verify back navigation and tablet behavior; then consider topic restoration only as a separate, identity-safe feature.


## 17. In-chat account-switcher API signature correction
- Rechecked the exact pinned upstream source for `ChatActivity`, `BaseFragment`, `ActionBarMenuItem`, `AlertsCreator`, `LaunchActivity`, and `UserConfig` at `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7`.
- Confirmed `UserConfig.getActivatedAccountsCount()` is a public static method; `AlertsCreator.createAccountSelectDialog(Activity, AccountSelectDelegate)` accepts the account-selection lambda; `BaseFragment.setCurrentAccount(int)` is public and must be called before the fragment view is created; `ActionBarMenuItem.lazilyAddSubItem(int, int, CharSequence)` matches the menu insertion; and `LaunchActivity.switchToAccount(int, boolean)` is public.
- Found and corrected a compile-time Java error in the overlay: `LaunchActivity.presentFragment(BaseFragment)` returns `void`, so it cannot be negated in an `if`. The overlay now uses the verified boolean overload `presentFragment(destinationChat, false, false)`, and the acceptance verifier requires that exact overload.
- The source check also confirmed `ChatActivity` imports `org.telegram.ui.Components.*` and `org.telegram.ui.ActionBar.AlertDialog`, covering the added symbols.
- This is source-signature verification only. The generator has not yet been applied against a fresh checkout in a completed GitHub Actions run; no Java/Gradle compilation, APK, emulator, or device test has been performed. The account-switcher remains unaccepted/unshipped until those checks pass.


## 18. Workspace link management extension
- Extended the generated encrypted local Workspace so selecting a saved link opens a small action sheet with Open, Edit, and Delete.
- Edit revalidates the URL (HTTP/HTTPS only, host required, no embedded user-info, 2048-character cap), updates title/tags, and persists the complete list through the existing AES-GCM encrypted store.
- Delete requires a confirmation dialog before removing the selected record and persisting the encrypted list.
- Added English and Arabic strings and expanded the overlay verifier to require the new actions and methods.
- No Telegram chat access, background sync, external service, or notifications were added.
- This is committed generator code only; the latest overlay workflow is pending, and Java/Gradle compilation, APK, emulator, and device tests have not yet been run.


## 19. Workspace search extension — 2026-12-20
- Added a dedicated Search saved links action to the encrypted local Workspace.
- Search filters saved link titles, URLs and tags locally; matching is case-insensitive and uses `Locale.ROOT` for stable casing behavior.
- Search does not issue network requests or inspect Telegram chats/messages. Results reuse the existing Open/Edit/Delete action sheet and encrypted persistence.
- Added English and Arabic resource strings and expanded the post-overlay verifier to require the search method, matching logic and localized key.
- This is generator/verifier code only. Overlay workflow validation, Java/Gradle compilation, APK creation, emulator testing and physical-device testing are separate checks and remain pending for this extension.


## 20. Workspace folders — 2026-12-20
- Added an optional folder field to saved Workspace links; older records without a folder remain compatible through an empty default.
- Folder is persisted inside the existing AES-GCM encrypted JSON payload and can be changed when editing a link.
- Browse labels show folder and tags; local search now includes folder names.
- Added the folder label in English and Arabic and extended the acceptance verifier to require folder persistence and localization.
- Folders are currently user-entered labels, not yet a full folder manager (rename/move/delete folder views are still pending).
- Overlay validation is required on the latest commit. Java/Gradle compilation, APK creation and device testing remain separate and pending.


## Workspace folder browser (2026-12-20)
- Added a folder browser for encrypted Workspace links.
- Folder names are derived from the existing encrypted records; no schema migration is required.
- Includes an Unfiled view for legacy records and links without a folder.
- Selecting a folder filters the saved-link list; existing search and edit/delete actions remain available.
- Folder filtering does not delete or rewrite links.
- Acceptance checks require the folder browser, filter predicate, and both localized labels.
- Still pending: Java/Gradle compilation and Android runtime/device testing.


## Workspace folder manager (2026-12-20)
- Added a folder-management screen for named folders in the encrypted local Workspace.
- Renaming a folder updates the folder label on every matching saved link and persists the full encrypted dataset.
- Removing a folder clears only the matching folder labels; saved links and their URLs/titles/tags are preserved and become Unfiled.
- Both operations read-modify-write the existing encrypted JSON document; no schema migration or external service is used.
- Empty folder names are rejected during rename. Existing links without a folder remain compatible.
- Added EN/AR strings and acceptance checks for rename/remove behavior.
- Java/Gradle compilation and Android runtime/device testing remain pending.


## Mature-content protection / +18 channel filtering — scope added 2026-12-20
- User requested filtering +18 channels and similar content.
- Planned feature name: Dictator Safe Content Guard, with Off / Balanced / Strict modes and an optional PIN-protected settings lock as a later security enhancement.
- First implementation should be local-first and privacy-preserving: manually block a channel/group from its chat menu; maintain an encrypted local blocklist of peer IDs; allow explicit unblock/manage actions; hide blocked peers from normal chat lists and search where source integration is verified; preserve the ability to reach the block manager.
- Add local text/name keyword rules for obvious mature-content signals, with a review/override action to reduce false positives. Do not automatically classify all channels as +18 based only on their names or descriptions.
- Provide a report/review state for uncertain matches; do not silently delete, leave, report, or alter Telegram subscriptions.
- Important limitation: Telegram does not expose a universal trustworthy +18 label for every channel. No local keyword system can guarantee detection of every adult channel or image/video. Do not claim complete detection. Image/video classification must not upload private media to third-party AI services; any future on-device classifier requires separate feasibility/performance/privacy review.
- Respect Telegram server/API permissions. No scraping, external OSINT, or third-party channel database harvesting.
- This entry records approved scope only. No filtering code has been added yet. The pinned-source insertion points for the dialog list/search adapters must be inspected and verified before implementation; no unsafe guessed patch.


## Safe Content Guard implementation — first stage 2026-12-20
- Added `DictatorSafeContent.java`: explicit, account-scoped channel/group list encrypted at rest with Android Keystore AES-GCM.
- Added chat overflow-menu action to mark the current ordinary chat/channel as mature (+18), with confirmation; added Settings manager to inspect and remove entries.
- Stored fields are account slot, chat ID, bounded display title, and local timestamp only. No chat messages, media, usernames, credentials, or external classifier calls.
- EN/AR strings and overlay verifier checks added. Uses existing Telegram `msg_contacts` drawable to avoid introducing an unverified resource.
- Important scope boundary: this first stage is a manual encrypted list only. It does NOT yet hide entries from the dialogs list/search, block opening them, or automatically classify channels/media. Do not describe it as a complete +18 filter until those integrations are implemented and verified.
- Requires overlay workflow validation; no Java/Gradle compilation or device test has been performed.

## 9. Safe Content Guard — +18 filtering review (2026-12-20)
- Current implementation is a user-curated, account-scoped local blocklist encrypted with AES-GCM using Android Keystore.
- The Settings screen lists marked peers and supports removing an entry; ordinary chat overflow allows explicitly marking a group/channel.
- Stored fields are limited to account slot, peer ID, bounded display title and timestamp. No messages, media, contacts, credentials, usernames or external uploads are processed.
- This is not yet a feed/search/media filter. It does not hide marked peers from DialogsActivity, global search, chat contents, or downloaded media.
- Automatic +18 classification is not a reliable server-provided universal property. Any future heuristic must be clearly labeled, locally evaluated, reversible, and must avoid automatically leaving, blocking, reporting or deleting chats. False positives need an explicit review/unmark path.
- On-device media classification has not been approved or integrated; do not upload private media to external classifiers. Device performance on low-memory Android hardware must be assessed before considering an on-device model.
- Overlay workflow run #81 / ID 50577238353 was pending and had no jobs at the last check. No passing result is claimed for this revision.
- Next integration is blocked on retrieving and reviewing exact pinned-source DialogsActivity, dialog adapter and search result code. No speculative patching.

## 10. Safe Content Guard — dialog and peer-search integration
- The pinned DialogsAdapter builds its displayed rows from DialogsActivity.getDialogsArray(). The overlay filters a copy of that array only for the ordinary default list and filter tabs (dialog types 0, 7 and 8), leaving MessagesController's canonical arrays untouched.
- DialogsSearchAdapter's shared peer filter now rejects a TLRPC.Chat whose negative dialog ID is in the encrypted account-scoped list. This affects local peer search, recent peer entries, and remote peer results routed through SearchAdapterHelper's filter callback.
- A per-account in-memory cache limits decrypt overhead; successful add/remove operations invalidate it. On decryption/read failure the code fails open rather than hiding data or replacing the encrypted store.
- Not covered: public posts, message-search results from a marked peer, chat opening by direct link, already-open chat content, media thumbnails/downloads, or automatic classification. Do not claim those are filtered.
- Overlay validation must pass on the current branch before treating the integration as accepted. Java/Gradle compilation, APK build and physical-device testing remain separate requirements.

## 11. Safe Content Guard — identity isolation correction
- Blocklist entries now include the signed-in Telegram user ID in addition to the local account slot. This matters because Telegram account slots can be reused after logout; slot-only matching could otherwise carry an old user's manual marks into a new login.
- Cache keys include both slot and user ID; settings omit stale entries whose stored user ID no longer matches the identity currently occupying that slot.
- The implementation remains local-only and reversible. No Telegram server action is performed.
- Latest workflow run #85 / ID 50577486328 is pending at the time of this audit update. Earlier runs cancelled by newer commits are not validation passes.

## 12. Safe Content Guard — canonical visible-list boundary
- Filtering is applied in DialogsActivity.getDialogsArray(), not by mutating MessagesController's canonical dialog collections. The default list (including unread-only data) and custom folder tabs 7/8 receive a filtered copy.
- This boundary is shared by the adapter and UI operations that resolve row positions, reducing the risk of hiding one row while a swipe/drag action still targets another unfiltered index.
- DialogsSearchAdapter filters chat peers through its shared peer predicate; local search results, recent peers and SearchAdapterHelper peer results that use that predicate are excluded.
- Redundant filtering in DialogsAdapter was removed. The acceptance verifier now checks the canonical DialogsActivity hook and search adapter hook.
- Run #90 / ID 50577569080 is pending; prior runs cancelled by newer commits are not validation passes.

## 13. Safe Content Guard — search and direct-open coverage
- Added filtering for frozen dialogs snapshots, preserving the same hidden-peer rule during UI transitions.
- Added filtering of message-search results, in-forum message-search results and public-post results based on the source dialog ID.
- Added a guard in ChatActivity.onFragmentCreate so direct links cannot open a peer that the current Telegram account has manually marked +18. A localized notice is shown instead.
- The mark action closes the current chat after the encrypted write succeeds, preventing continued viewing in the already-open screen.
- English/Arabic strings added for the blocked-open notice; the overlay generator imports Toast and TLRPC explicitly.
- Run #96 failed only at the verifier's overly strict one-line substring check; the actual search filter call was line-wrapped. The verifier was corrected in commit 2059214d064951ec43af702ecd42decd8e2f8c00. Run #97 was in progress at the source-restore stage; do not claim it passed until completion.
- No Java/Gradle compilation, APK build, or physical-device test has been run.
- Remaining scope boundary: no automatic detection of adult content; no media/image/video/audio classifier; no blanket moderation or server-side leave/block/report; direct opening and the listed search surfaces are the protected areas.

## 14. Safe Content Guard — overlay validation outcome
- GitHub Actions run #97 / ID 50578012005 passed on code head 2059214d064951ec43af702ecd42decd8e2f8c00. Python syntax, pinned source restoration and revision check, overlay application, and all overlay verifier checks succeeded.
- The prior run #96 failed on a verifier substring-format mismatch, not on patch application; the verifier was corrected and #97 passed.
- Passing this workflow does not imply Java compilation, Gradle build, APK generation, emulator/device tests, or release readiness.


## 2026-12-26 — Story viewer persistence without a private server
- Inspected the exact pinned Telegram Android source at 4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7, specifically Stories/SelfStoryViewsPage.java.
- ViewsModel uses StoriesUtilities.hasExpiredViews and blocks loadNext() when the viewer list expires for a non-Premium account. Before expiry, viewers arrive in paginated TL_stories_getStoryViewsList responses; the normal Telegram storage path persists returned user/chat records.
- Feasible local-only design: save fetched viewer IDs and view timestamps in an AES-GCM encrypted Android Keystore-backed local cache, keyed to the logged-in Telegram user, account slot, story peer and story ID. On expiry, show only the cached list and restore user profiles from the existing local MessagesStorage database. No custom server or expired-view API request is needed.
- Important limits: users not fetched before expiry cannot be recovered; partial pagination stays partial; local data is installation-specific and is lost if app data/Keystore is lost; no cross-device sync; do not bypass Telegram's Premium/server rules.
- Code implementation and tests are still pending; this entry is an evidence-based design decision, not a claim of completion.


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


## 2026-12-26 — Story Viewer Vault validation rerun
- First run #103 failed closed because the import anchor used a literal escaped newline instead of the actual newline in the pinned upstream source. No unsafe source edit was applied.
- Corrected the anchor in commit `75627527fc0673f13c1e37dae8eef1d1deb8ca5e`.
- Run #104 (`52001566999`) completed with success. All steps passed: Python syntax, pinned source restore and SHA verification, overlay application, and verifier checks for encrypted account/story-scoped viewer caching and expiry restore path.
- Remaining test gap: no Java/Gradle compilation, APK artifact, emulator, or physical-device validation has been completed.


## 2026-12-27 — Multi-account capacity source review
- Reviewed the exact pinned Telegram Android source at `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7`, specifically `UserConfig.java`.
- Upstream defines `MAX_ACCOUNT_DEFAULT_COUNT = 3` and `MAX_ACCOUNT_COUNT = 4`; account instance arrays and account-validity checks use the maximum. Therefore the pinned client has a fourth account slot beyond the default three, but it is **not unlimited**.
- Dictator Gram's in-chat switch action is guarded by Telegram's active-account selector and rejects unsupported contexts (secret chats, topics/thread mode, and non-group/user chat modes). It reopens the same ordinary group/channel under the selected account; it does not migrate drafts, reply targets, access hashes, or topic state.
- Source inspection is not end-to-end proof that a fourth account can be added and switched on a device. The fourth-slot login/add flow, isolation, and in-chat switching still require Java/Gradle compilation and runtime testing. No global account-limit change was made because increasing the upstream constant requires auditing every account-indexed array and lifecycle path.


## 2026-12-28 — Seven-account capacity change
- User requested six or seven account slots; implementation target is **seven**.
- Pinned Java source has MAX_ACCOUNT_COUNT = 4, MAX_ACCOUNT_DEFAULT_COUNT = 3, and getMaxAccountCount() returns 3 or 5 based on Premium. Pinned native TMessagesProj/jni/tgnet/Defines.h independently defines MAX_ACCOUNT_COUNT = 5. A Java-only increase would risk out-of-bounds JNI account access.
- The overlay aligns Java and JNI capacity at 7, sets the default/free count to 7, makes getMaxAccountCount() return 7, removes obsolete Premium-only account upsell/limit dialogs from account management, and makes the account-limit comparison use the shared constant.
- Java account arrays, native JNI arrays, connection startup, and account loops that reference the shared constants expand with the new capacity. The code search found 89 pinned-source references to MAX_ACCOUNT_COUNT; these are predominantly shared-constant-driven arrays/loops. No direct server-side limit is changed.
- Reintroduced Dictator_Tools- project workflow instructions and focused DUCS skills into Dictator Gram as documentation-only files; no app runtime dependency is added.
- **Not yet verified:** overlay CI, Java compilation, native C++ compilation, Gradle APK build, seven separate account logins, switching, session isolation, emulator/device runtime. Do not describe seven accounts as device-proven until these pass.


## 2026-12-28 — Account-limit gate review follow-up
- Review of the first seven-account patch found remaining Premium-only account gating in UserInfoActivity, LogoutActivity, and MainTabsActivity. Updated the overlay to remove the account-slot reservation subtraction and the remaining account-limit dialog branch from all three add-account entry points.
- Added verifier assertions for all three entry points. Other Premium feature checks remain intact; `hasPremiumOnAccounts()` was not changed globally.
- Validation run #110 (ID 52382639300; commit 897c9d7ef70db25bc19d8988868862e788ea8378) completed successfully. Python syntax, pristine pinned-source restore, source revision check, all overlay application, and acceptance checks passed.
- Build/runtime status remains unverified: no Java/Gradle or native compilation, no APK, and no seven-account device test.


## 2026-12-28 — Debug APK build automation
- Added push-triggered debug APK builds for `feature/full-approved-scope` when the workflow, overlay scripts, or project validation docs change; retained manual dispatch.
- Build pipeline pins Telegram Android to `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7`, applies all three project overlays, verifies the resulting source, disables Firebase Google Services, and runs `:TMessagesProj_App:assembleAfatDebug`. Telegram API credentials are consumed from Actions secrets only.
- Run #52 / ID 52384266953 is queued. Compilation and artifact creation remain pending; do not describe an APK as built until the workflow succeeds and an artifact is present.
- Development branch only; `main` and release signing configuration are untouched.


## 2026-12-28 — Inbox taxonomy source review
- Reviewed the exact pinned `DialogsActivity.java` at Telegram Android commit `4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7`.
- The native inbox currently obtains the default list from `MessagesController.getDialogs(folderId)` (or Telegram's unread-only list); Telegram's built-in `dialogsUsersOnly` includes bot users, so it cannot be reused unchanged for a People-only tab.
- The source exposes separate native collections for users, channels and groups. User-vs-bot separation must additionally inspect the resolved `TLRPC.User.bot` flag; People must exclude service/deleted/self identities. Group-vs-channel separation must use Telegram chat/channel flags and distinguish megagroups from broadcast channels.
- The built-in `FilterTabsView` is coupled to Telegram server-side dialog filters, premium reordering, archive/folder state, and multiple selection/forwarding contexts. Reusing it as if it were a local category strip would risk mutating or confusing native folders. The new local taxonomy must be isolated to the ordinary main inbox, preserve folderId/unread/pinned ordering, and leave selection/forward/share screens unchanged.
- The block list currently comes from Telegram's single `dialogsForBlock` collection. Splitting presentation into Blocked People and Blocked Bots must be a local view over resolved peer types; it must not call unblock or alter Telegram's blocked state. Unknown/unresolved peer records must remain visible in an explicit Unknown bucket rather than being discarded.
- No inbox-category or blocked-list UI code was added in this source-review step. Implementation remains open until a separate local tab controller and guarded adapter integration can be added and verified against this pinned revision.

## 2026-12-28 — Current debug build status
- The latest push-triggered debug build is run #55 (ID `52388711545`) for commit `7ced12b6131081a4ea542b2e4b63c8cf05f01b2a`; the run is pending and has not produced an APK artifact at the time of this audit.
- The previous run #54 (ID `52384338666`) was cancelled. This is not a Gradle build failure and is not evidence of a successful APK build.


## 2026-12-31 — Usage time and Focus mode design
- Proposed implementation counts foreground activity time via Application.ActivityLifecycleCallbacks and SystemClock.elapsedRealtime(), persists daily totals locally, and resets by local calendar date.
- No PACKAGE_USAGE_STATS permission, background service, network call, cloud sync, or hard app lock.
- Daily choices: disabled, 15, 30, 45, 60, 90, 120, 180, 240 minutes. Warn at five minutes remaining; at the limit offer a voluntary break or five-minute continuation.
- Focus timer: 25 minutes followed by an optional five-minute break prompt.
- Accuracy boundary: foreground lifecycle time in this process. A force-stop/crash or process death during an active session may lose the unpersisted tail; persisted totals remain local to this installation.


## 2027-01-01 — Dictator Luxury theme overlay review
- Added a first-run-only custom theme based on the pinned upstream `darkblue.attheme`; semantic colors are adjusted without introducing new rendering dependencies.
- The installer checks whether the global settings already contain a theme selection and will not overwrite it. A successful application is persisted locally to prevent repeated work.
- The overlay is guarded by exact source anchors and acceptance checks. Theme installation remains subject to CI validation, Gradle compilation, and on-device visual review.
- Visual QA is still required for Arabic RTL, English LTR, small-screen truncation, dialogs, chat media, contrast, and the reduced-motion/low-resource profile. No runtime or device claim is made.


## 2027-01-02 — Horizontal Inbox category strip implementation
- The previous local category selector was an action-bar popup. It has been replaced in the overlay with an actual horizontal scrollable row of category chips, displayed only in the ordinary main inbox (not selection, forwarding, community, or Telegram folder screens).
- Categories are All, People, Groups, Bots, Channels, and Unknown. Resolved Telegram user.bot and chat/channel/megagroup flags drive classification; unresolved peer records are routed to Unknown. Preferences remain scoped by Telegram account identity.
- The category-filtered result now explicitly retains TLRPC.TL_dialogFolder sentinels so the archive row is not lost when a category is selected. Telegram folder data and ordering are not rewritten.
- New code is guarded by an exact upstream insertion anchor and the overlay verifier now checks the horizontal component and archive preservation.
- The successful APK run #86 predates these changes. The new implementation and verifier commits (16017158b4f8a39c4268a278b0eed318d5268c6a and a04401c56ad5d9807282539ce6510421e53206a) require a fresh overlay run and Gradle build. No runtime, RTL screenshot, or device QA is claimed yet.
