# Dictator_gram — Product Specification

**Version:** 1.1  
**Status:** Approved product direction; technical feasibility review pending  
**Platform:** Android  
**Network:** Official Telegram network

## Product vision

Create a polished Android Telegram client with an independent Dictator_gram identity, better control over multiple accounts, stories, reactions, privacy, downloads, search, local content, and AI-assisted productivity.

## 1. Visual identity and accessibility

- Distinct Dictator_gram interface rather than a recolored stock client.
- Dark Luxury direction: charcoal/black foundation with restrained crimson and electric-blue accents.
- Arabic RTL and English support.
- Customizable navigation, density, typography, themes, and chat appearance.
- Reduced-motion and low-resource presentation options.

## 2. Accounts

- Support more than three accounts, subject to Telegram API/session constraints.
- Fast switching without losing the current chat context.
- Open the same group or channel using a selected signed-in account.
- Clearly identify the active sending account before sending.
- Per-account notification and display settings.
- Never expose or export session credentials.

## 3. Stories

- Improved story composer and privacy controls.
- Local Story Vault for the user's own saved story media.
- Local archive, tags, folders, and search.
- Viewer and interaction history for as long as Telegram provides the relevant data.
- Clear distinction between a locally archived copy and a story still published on Telegram.
- No promise of unlimited server-side story lifetime or permanent viewer data unless Telegram supports it.

## 4. Reactions

- Customizable quick-reaction bar and favorites.
- Clear display of reactions and counts.
- Multiple reactions on one post only where Telegram's current API, chat settings, and server accept them.
- Do not simulate server-side reactions locally.

## 5. Chats, groups, and productivity

- Custom chat appearance, gestures, navigation, folders, and pinned-item organization where supported.
- Advanced search by sender, date, content type, and links.
- Cross-account search only over content accessible to the signed-in sessions.
- Scheduled messages where supported.
- Translation, voice transcription, reminders, saved-message tools, and link/file extraction.
- Personal filters for noisy chats and senders.

## 6. Privacy and security

- App lock and optional per-folder or per-chat local lock.
- Hide message previews and sensitive local content.
- Spam and unknown-sender filtering.
- Suspicious-link warnings using transparent, privacy-conscious checks.
- Encrypted local library and backups.
- Secure storage for credentials and session data.
- AI context sharing must be opt-in and clearly disclosed.

## 7. Downloads and storage

- Unified download queue with pause/resume when supported by the underlying transfer implementation.
- Concurrency and media auto-download controls.
- Cache and storage inspection by category/chat.
- Safe cleanup that never deletes user files without confirmation.
- Bounded resource use and clear download status.

## 8. Notifications

- Unified notification center with per-account controls.
- Quiet hours, priority exceptions, and notification history where Android permits.
- Diagnostics for missed or delayed notifications.
- Explain Android battery/background restrictions; do not promise guaranteed delivery.

## 9. Dictator AI

- Optional assistant for summaries, translation, reply drafting, explanation, and search over user-authorized content.
- Explicit consent before sending message content to an external AI provider.
- No mandatory paid provider.
- Local/offline options may be evaluated, but only if practical for supported devices.
- Never silently upload private chats.

## 10. Local library and backups

- Save selected messages and media locally.
- Folders, tags, search, and offline access.
- Encrypted backup and restore with integrity checks.
- Respect Telegram export and API access limits.
- Do not represent local copies as cloud-synced or server-published content.

## 11. Control center and performance

- Dictator Control Center for accounts, stories, privacy, notifications, themes, AI, downloads, and storage.
- Activity dashboard with privacy-conscious local metrics.
- Performance Mode for low-RAM devices: reduced animations, controlled media preloading, bounded caches, and minimized background work.

## Acceptance principles

- Every feature must have a feasibility note, implementation test, and known-limitations note.
- No unverified claims.
- No paid services or feature removals without explicit approval.
- Preserve existing Telegram behavior unless the user explicitly opts into a change.
