# Dictator_gram — Project State

- **Owner:** DictatorEG2
- **Execution collaborator:** DictatorEG-coder (Write access)
- **Platform:** Android
- **Product:** Telegram-compatible Android client with an independent UI and added client-side capabilities
- **Repository:** https://github.com/DictatorEG2/Dictator_gram
- **Default branch:** main
- **Current phase:** SPEC approved; implementation plan pending final review
- **Development status:** Not started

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
- Dictator AI with explicit privacy controls and user-approved context sharing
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

## Platform limitations

The app is a client of Telegram's official network. A client modification cannot override server-enforced rules. Story lifetime, viewer-history availability, reaction permissions, account/session limits, and other server-controlled behavior must be verified against the current Telegram API and account permissions. Local archiving is not the same as keeping a story published on Telegram.

Android background execution and notification delivery are also affected by OS and device-vendor battery policies.

## Current checkpoint

1. Repository ownership and collaborator Write permission verified.
2. Repository was empty before documentation initialization.
3. Project scope recorded in SPEC.md.
4. Implementation plan is a draft pending source, license, build, and API feasibility review.
5. No application source code or build workflow has been added.
