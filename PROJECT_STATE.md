# Dictator_gram — Project State

- **Owner:** DictatorEG2
- **Execution collaborator:** DictatorEG-coder (Write access)
- **Platform:** Android
- **Repository:** https://github.com/DictatorEG2/Dictator_gram
- **Working branch:** feature/full-approved-scope
- **Pinned Telegram source:** 4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7
- **Current phase:** Incremental feature implementation and validation
- **Release status:** Not released. main, signing keys, and publishing remain untouched.
- **Latest implementation commit:** `93f6f16284314421e60f13c39ca6f2451576eb25` (encrypted local reaction rules, legacy migration safeguards, and verifier updates).
- **Validation:** latest overlay validation succeeded in run #60 (ID `50539848822`, job `155944970964`) for commit `93f6f16284314421e60f13c39ca6f2451576eb25`.

## Current verified checkpoint — 2026-12-19
- Latest Overlay Validation run #60: run ID `50539848822`, commit `93f6f16284314421e60f13c39ca6f2451576eb25`, job ID `155944970964`.
- **Conclusion: success.** Python overlay syntax, pinned Telegram source restoration, pristine-source reset, exact upstream revision check, application of all current overlays, and the post-overlay acceptance verifier all completed successfully. This includes the encrypted local reaction-rule store and legacy migration safeguards.
- Earlier checkpoint: run #49 (ID `50370014509`, commit `4a6b2df6654d21c9e253ec9fa1c720aae7e980d7`) also succeeded.
- This validates Python/source overlay integration only. It does **not** establish Java/Gradle compilation, APK creation, installation, runtime stability, encryption behavior on-device, or feature acceptance.
- APK workflow remains manual-dispatch only. No APK build was started as part of run #49.
- Next work remains on `feature/full-approved-scope`; do not merge to `main`, change signing keys, or publish without explicit approval.

## Implemented incrementally (not yet device-accepted)
- Dictator Hub encrypted local notes with folder/tags, search, and Copy all notes. Notes are user-authored local data; no Telegram chat scraping.
- Dictator AI settings for a user-configured HTTPS-compatible endpoint, Android Keystore AES-GCM protected provider configuration, explicit user-entered prompt submission, endpoint disclosure, and copy response. It does not access Telegram messages, chats, media, contacts, or sessions; no mandatory paid provider.
- Saved Messages actions operate only on currently loaded eligible messages: select loaded (max 100) and copy loaded text. Forward-protected messages are excluded. This is not full-history Select All/Copy All.
- Initial local private-chat standard-emoji reaction filter, now with separate Blocked emoji and Always show (allowlist) editors. Allowlist entries take precedence. Rules are AES-GCM encrypted at rest with Android Keystore, cached in memory, and legacy plaintext preferences are removed only after successful migration; decryption failure fails open and blocks edits to avoid overwriting unreadable rules. This remains limited to standard emoji reactions in private chats; custom-emoji reactions, stickers, per-chat overrides, contextual controls, undo/restore, and picker integration remain open. Latest overlay validation is pending.
- Local sticker/reaction usage statistics: records successful outgoing sticker sends and accepted reaction additions only; bounded 5,000-event local log; Today/7/30/All time and All/Private/Groups scopes; top 10 pack/reaction summaries; confirmed reset. Pack-detail integration into block/allow controls remains open.
- Settings overlay IDs currently allocated: Hub 9001/9002, AI 9003, reaction filter 9004, usage statistics 9005.

## Still open / partial
- Full approved scope remains incomplete. In particular: multi-account enhancements and in-group account switcher; story composer/Vault and analytics; complete Saved Vault (folders/tags/multi-select/import/media/backup/restore); full reaction and sticker filtering (custom emoji, packs, per-chat overrides, allowlists, contextual actions, undo/restore and picker integration); advanced search; Workspace; Theme Studio; Control Center/dashboard; download/storage controls; privacy/security tools; encrypted backup and manual encrypted email export; first-launch channel membership verification gate; accessibility/RTL/performance profiling; and remaining Telegram pain-point fixes.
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
