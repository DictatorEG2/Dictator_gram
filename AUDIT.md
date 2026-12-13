# Dictator_gram — Phase 0 Source & Feasibility Audit

**Audit date:** 2026-12-13  
**Status:** Preliminary findings recorded; source-tree and reproducible build verification remain open.  
**Target:** Android client using Telegram's official network  
**Working branch:** phase-0/source-audit  
**No application source code or build workflow has been added to this repository.**

## 1. Upstream source candidate

- Telegram's Android source README identifies the project as the official Android app source and gives the clone URL `https://github.com/DrKLO/Telegram.git`.
- The TelegramMessenger/Telegram-Android GitHub repository also identifies itself as the official Android source and currently exposes the same compilation guidance. The exact canonical upstream, branch relationship, and synchronization strategy must be confirmed before importing code.
- The documented clone must include submodules: `git clone --recursive --shallow-submodules ...`; omitted submodules must be initialized recursively.
- The upstream README currently specifies Android Studio 2025.1.4, Android NDK 27.2.12479018, and Android SDK 36.
- The README says to replace sample BuildVars values and dummy release/Firebase configuration before publishing. Never use the upstream dummy release keystore for a production build.

References:
- https://github.com/DrKLO/Telegram
- https://github.com/TelegramMessenger/Telegram-Android
- https://core.telegram.org/reproducible-builds

## 2. License and branding

- GitHub repository metadata identifies the Android source as GPL-2.0; the upstream README explicitly requires publishing the app's code to comply with the licenses.
- Before importing, inspect the exact LICENSE text, copyright notices, every submodule license, and bundled third-party notices. Prepare a complete source-publication and attribution checklist.
- Dictator_gram is a distinct name and should retain its own icon/branding. Do not use Telegram's official paper-plane logo or imply official endorsement.
- App store descriptions and the in-app introduction must clearly disclose that the app uses the Telegram API and belongs to the Telegram ecosystem.
- The API Terms say the title must not contain “Telegram” unless preceded by “Unofficial”; Dictator_gram does not need that word in its title.
- This document is not a legal opinion; license compatibility and redistribution obligations must be reviewed before distribution.

References:
- https://github.com/DrKLO/Telegram
- https://core.telegram.org/api/terms

## 3. API identity, sessions, and accounts

- A third-party app must obtain its own `api_id` and `api_hash` through Telegram's API development tools. The sample API ID in upstream source is not suitable for end-user distribution.
- Telegram states that unofficial API clients are monitored for abuse; the app must follow API Terms and security guidelines.
- Each signed-in account must have isolated authorization/session data and secure local storage.
- Do not confuse multiple user accounts with parallel main sessions for one account. Telegram's `tmp_sessions` value controls parallel main sessions per account; when absent or <=1, only one main session may be used. Exceeding the advertised count can invalidate authorization.
- The reviewed public docs do not establish a simple universal “more than three accounts” cap for a third-party UI. The implementation must be validated against the upstream account manager, server responses, device memory, and rate limits; never promise unlimited accounts.

References:
- https://core.telegram.org/api/obtaining_api_id
- https://core.telegram.org/api/terms
- https://core.telegram.org/api/datacenter

## 4. Feature feasibility findings

| Feature | Preliminary feasibility | Constraints / implementation note |
|---|---|---|
| Independent UI, Arabic RTL, themes | Client-side | Requires substantial UI work and regression testing; preserve core client behavior. |
| Multiple accounts and quick switching | Client-side + API sessions | Keep session isolation; validate account count and resource impact. |
| Story composer | API-supported | Must call canSendStory and respect Premium, active-slot, weekly/monthly limits, media limits, privacy rules and permissions. |
| Story Vault | Local-only | Archive user-selected media locally; clearly distinguish local copy from server-published story. |
| Story viewer list | API-supported with restrictions | Viewer list availability/retention varies; non-Premium viewer data can expire after story expiration. Channel story interaction list has admin restrictions and is not equivalent to a personal viewer list. |
| Multiple message reactions | API-supported within limits | API accepts a vector of reactions; user maximums, chat-specific limits, allowed reaction set and Premium rules apply. |
| Search, folders, saved items | Client-side + available API data | Cross-account search must remain within data accessible to each logged-in session. |
| Download manager | Client-side + transfer implementation | Pause/resume depends on transfer state and underlying implementation. |
| Notifications | Android + Telegram updates | Delivery is affected by Android background and vendor battery policies; cannot guarantee delivery. |
| Privacy locks and local encrypted library | Client-side | Must not alter Telegram read/typing/last-seen/self-destruct semantics in prohibited ways. |
| Dictator AI over Telegram message content | **Policy conflict — blocked pending clarification** | Telegram API Terms prohibit using/accessing/aggregating Telegram data to train, fine-tune, or otherwise develop, enhance, or deploy AI/ML models. Do not implement transmission of Telegram chat content to an external or local AI model unless Telegram provides authoritative clarification that the intended use is allowed. |
| Encrypted backup | Client-side | Do not export or expose session credentials; define key recovery and integrity verification. |

References:
- https://core.telegram.org/api/stories
- https://core.telegram.org/api/reactions
- https://core.telegram.org/api/terms
- https://core.telegram.org/api/datacenter

## 5. Build and CI feasibility

- Upstream README requires Android Studio 2025.1.4, SDK 36 and NDK 27.2.12479018.
- The inspected upstream `gradle.properties` currently sets `org.gradle.jvmargs=-Xmx8g -XX:MaxMetaspaceSize=1g`, enables the Gradle daemon and parallel execution. This is a high memory budget and must be measured/tuned on CI rather than copied blindly.
- GitHub's standard Linux runner for public repositories is documented as 4 CPUs, 16 GB RAM and 14 GB SSD; standard runner usage is free and unlimited for public repositories. This is a plausible build host, but the 14 GB disk limit and recursive submodules/native NDK build are risks to measure.
- Android Gradle Plugin 8.x requires JDK 17 or newer. Confirm the exact upstream Gradle wrapper and plugin compatibility from the checked-out source before pinning the CI JDK.
- Proposed CI strategy: pinned Ubuntu runner; checkout with recursive submodules; install the exact SDK/NDK/JDK declared by source; cache Gradle dependencies safely; build debug first; then evaluate release signing only after the owner supplies/approves use of the existing app signing key. Do not generate a replacement key.
- No workflow has been created or run yet. CI feasibility is not considered proven until a real build completes.

References:
- https://github.com/DrKLO/Telegram
- https://docs.github.com/en/actions/reference/runners/github-hosted-runners
- https://developer.android.com/build/jdks

## 6. Open verification items before Phase 0 exit

1. Fetch and inspect the exact upstream LICENSE and all submodule/third-party license notices.
2. Confirm canonical upstream repository, current stable release tag/commit, and whether TelegramMessenger/Telegram-Android mirrors DrKLO/Telegram or is an independently synchronized copy.
3. Inspect root and module Gradle files, wrapper version, compileSdk/minSdk/targetSdk, ABI filters, NDK/CMake requirements, Firebase configuration and BuildVars.
4. Map account, story, reaction, notification, download, search, storage and UI source modules.
5. Verify package/application ID strategy and app-specific api_id/api_hash acquisition; keep credentials out of Git.
6. Obtain authoritative clarification for AI processing of Telegram-originated content; otherwise remove/block that capability from the implementation plan rather than violate API Terms.
7. Build an untouched upstream debug variant on GitHub Actions and record time, disk, memory, artifacts and failures before making custom changes.
8. Define upstream update policy (pin release tags/commits, compare upstream changes, merge/rebase only on a dedicated branch).

## 7. Current decision

**Proceedable:** source-based Android client, distinct branding, API-compliant client features, local-only storage, CI prototype on a dedicated branch.

**Conditional:** final upstream choice, license compliance, app-specific API credentials, signing, Firebase/push setup, and build reproducibility.

**Blocked:** AI processing of Telegram-originated content until authoritative policy clarification.

**Not started:** importing Telegram source, changing app code, creating production signing material, or publishing an APK.
