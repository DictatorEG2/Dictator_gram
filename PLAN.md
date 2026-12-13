# Dictator_gram — Implementation Plan (Draft)

**Status:** Draft; do not begin BUILD until the owner approves the final plan.  
**Workflow:** SPEC → PLAN → BUILD → TEST → REVIEW → SHIP

## Phase 0 — Source, license, API, and build audit

- Confirm the correct official Telegram Android source repository and current upstream branch/tag.
- Read and record the source license, notices, trademark/branding requirements, and redistribution obligations.
- Verify current Android build prerequisites, Gradle/JDK/SDK versions, signing model, and GitHub Actions feasibility.
- Map account/session, stories, reactions, notifications, downloads, search, storage, and UI modules.
- Check current Telegram API/TDLib capabilities and server-side restrictions for every requested feature.
- Identify upstream update strategy and define how changes will be rebased or merged safely.
- Produce a feasibility matrix: native client implementation, server/API dependency, local-only workaround, or not feasible.

**Exit gate:** written audit and build plan reviewed by the owner.

## Phase 1 — Project foundation and design system

- Establish source fork/import strategy after license review.
- Define application identity, package ID, icons, typography, colors, and Arabic RTL behavior.
- Build navigation and reusable UI foundations.
- Add CI checks without publishing a production APK.
- Record baseline app size, build time, memory, and battery behavior.

## Phase 2 — Core client and account experience

- Preserve reliable Telegram login, sessions, chats, groups, media, and notifications.
- Implement account switcher and active-account clarity.
- Add account-aware navigation and notification settings.
- Test session isolation and account switching.

## Phase 3 — Productivity, search, downloads, and notifications

- Advanced search and saved filters.
- Download manager and storage controls.
- Unified notification center and diagnostics.
- Smart message tools where API and platform support them.

## Phase 4 — Stories, reactions, and privacy

- Story composer improvements and local Story Vault.
- Viewer-history display only while data is available.
- Reaction customization within server rules.
- Privacy controls, local locks, spam filtering, and link warnings.

## Phase 5 — Local library and AI

- Encrypted local library and backup/restore.
- Dictator AI integration behind explicit consent and provider configuration.
- Verify no private content is transmitted without user action.
- Evaluate optional local inference only if device performance permits.

## Phase 6 — Control center, themes, and performance

- Dictator Control Center.
- Theme Studio and chat customization.
- Activity dashboard.
- Low-resource mode and performance profiling on budget Android hardware.

## Phase 7 — Verification and release readiness

- Unit, integration, UI, regression, security, and performance tests.
- Test on low-end Android hardware and current supported Android versions.
- Verify signing and artifact SHA-256; do not generate replacement signing keys.
- Prepare release notes, known limitations, and update mechanism.
- Review all upstream license notices and required attributions.

## Release gates

- No production release without owner review.
- No merge to main without approval.
- No feature marked complete without test evidence.
- No mandatory paid service without approval.
- No promise to bypass Telegram server-side restrictions.

## Current status

- Phase 0 has not started.
- Application code has not been added.
- This document is a planning draft only.
