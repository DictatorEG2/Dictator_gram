# Dictator_gram — Project State

- **Owner:** DictatorEG2
- **Execution collaborator:** DictatorEG-coder (Write access)
- **Platform:** Android
- **Product:** Telegram-compatible Android client with an independent UI and added client-side capabilities
- **Repository:** https://github.com/DictatorEG2/Dictator_gram
- **Default branch:** main
- **Working branch:** phase-0/source-audit
- **Current phase:** Personal build bootstrap started on phase-0/source-audit
- **Development status:** Upstream source is fetched by CI at build time; first app-identity overlay and APK workflow are committed. No Telegram source snapshot is vendored into this repository.

## Workflow

SPEC → PLAN → BUILD → TEST → REVIEW → SHIP

## Approved scope

- Multi-account management and fast account switching
- Stories, local Story Vault/archive, and viewer information when Telegram makes it available
- More flexible reactions within Telegram API/server capabilities
- Chat, group, navigation, and theme customization
- Privacy and security controls, spam filtering, and suspicious-link warnings
- Download manager and storage controls
- Unified notification center and notification diagnostics
- Advanced and cross-account search where data access permits
- Smart message tools, translation, transcription, and scheduled messages where supported
- Dictator AI only for data sources/use cases permitted by Telegram API Terms; AI processing of Telegram-originated chat content is blocked pending authoritative clarification
- Encrypted local library and encrypted local backups
- Dictator Control Center and activity dashboard
- Low-resource/performance mode for budget Android devices

## Non-negotiable engineering rules

- Do not remove existing features without explicit approval.
- Do not introduce paid services or mandatory paid dependencies without approval.
- Do not claim a feature works until it has been tested.
- Protect account sessions, tokens, backups, and private local data.
- Avoid unnecessary background work, excessive memory use, and N+1 network/database patterns.
- Use pagination for large lists; prefer batches and bounded loading.
- Preserve signing keys and release credentials; never generate replacement app-signing keys without approval.
- Maintain this file as the project state changes.
- Keep all implementation work on reviewed branches and do not publish to main without approval.

## Platform and policy limitations

- The app is a client of Telegram's official network. A client modification cannot override server-enforced rules.
- Story posting, story viewer-history availability/retention, reaction permissions/limits, account sessions, and other server-controlled behavior must be verified against the current Telegram API and account permissions.
- Local story archiving is not the same as keeping a story published on Telegram.
- Telegram API Terms prohibit using/accessing/aggregating Telegram-originated data to train, fine-tune, develop, enhance, or deploy AI/ML models. Processing Telegram chat content with Dictator AI is blocked pending authoritative clarification.
- API clients must preserve core Telegram behavior and must not silently change read/typing/last-seen or self-destructing-content semantics.
- Android background execution and notification delivery are affected by OS and device-vendor battery policies.

## Current checkpoint

1. Repository ownership and collaborator Write permission verified.
2. SPEC.md and initial PLAN.md are present on main.
3. Phase 0 audit branch created: `phase-0/source-audit`.
4. Preliminary audit recorded in AUDIT.md; PLAN.md updated on the audit branch.
5. Added a GitHub Actions debug APK workflow at .github/workflows/android-apk.yml. It checks out TelegramMessenger/Telegram-Android with recursive submodules, sets up JDK 17 / Android SDK 36 / NDK 27.2.12479018 / CMake 3.22.1, and attempts the afatDebug variant.
6. Added tools/apply_branding.py to set the app label to Dictator_gram, add a custom dark/crimson/electric-blue vector launcher icon, and use the private package ID com.dictator.gram (debug suffix .beta).
7. The workflow commit exists, but no successful workflow run or APK artifact has yet been verified.
8. Source choice, full third-party license inventory, feature-to-module mapping, API credentials, stable signing and upstream pinning remain open.
9. Private/personal use does not waive Telegram API Terms. AI/ML processing of Telegram-originated platform data remains blocked by the current terms.
10. Do not merge to main or distribute a release APK. Keep work on the personal branch until tested and signed safely.
