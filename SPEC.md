# Dictator_gram — Product Specification

**Version:** 1.2  
**Status:** Owner-approved product direction; implementation and validation in progress  
**Platform:** Android  
**Network:** Official Telegram network

## Product vision
Build a full-featured personal Telegram client with an independent Dictator_gram identity. Learn from the interaction patterns and customization depth of Telegram X, Telegram Plus, Telegram Gold and similar clients, while retaining the approved Dictator_gram feature set. These are design references, not source-code or trademark reuse targets.

## 1. Visual identity and accessibility
- Distinct Dictator_gram interface, not merely a recolored stock client.
- Dark Luxury direction: charcoal/black foundation with restrained crimson and electric-blue accents.
- Arabic RTL and English support.
- Customizable navigation, density, typography, themes, and chat appearance.
- Reduced-motion and low-resource presentation options.

## 2. Accounts
- Support more than three accounts, subject to Telegram API/session constraints.
- Fast switching without losing current chat context.
- Open the same group or channel using a selected signed-in account.
- Clearly identify the active sending account before sending.
- Per-account notification and display settings.
- Never expose or export session credentials.

## 3. Stories
- Improved story composer and privacy controls.
- Local Story Vault for selected story media.
- Local archive, tags, folders, and search.
- Viewer and interaction history for as long as Telegram provides the relevant data.
- Distinguish a locally archived copy from a story still published on Telegram.
- No promise of unlimited server-side story lifetime or permanent viewer data unless Telegram supports it.

## 4. Reactions
- Customizable quick-reaction bar and favorites.
- Clear display of reactions and counts.
- Multiple reactions on one post only where Telegram's current API, chat settings, and server accept them.
- Do not simulate server-side reactions locally.

## 5. Chat category tabs and custom lists — required behavior
- Provide top-level conversation tabs for **People**, **Groups**, **Bots**, and **Channels**.
- Allow the owner to create custom tabs/lists with a user-defined name and chosen conversations, and to rename, reorder, edit, and delete those custom lists.
- Keep list membership and tab preferences persistent locally and synchronized only where the underlying Telegram folder/list API supports it.
- Do not duplicate or lose conversations when switching filters; filters must not change membership or server-side state.
- Define clear behavior for chats that could fit multiple categories and for channels/groups with bot admins.

## 6. Saved Messages and message organization — required behavior
- In Saved Messages, allow pinning/bookmarking individual saved messages for quick access.
- Support user-defined categories/folders or tags for saved messages, with search and filtering.
- Support multi-select, **Select All**, and **Copy All** for the currently selected messages.
- Copy All must copy readable message text in a predictable order; explain when media, formatting, or unsupported content cannot be copied to the clipboard.
- Selection actions must be scoped to the current visible/filter result unless the user explicitly chooses all saved messages.
- Keep these local organization features from changing or deleting the original Telegram messages.

## 7. Chats, groups, and productivity
- Custom chat appearance, gestures, navigation, folders, and pinned-item organization where supported.
- Advanced search by sender, date, content type, and links.
- Cross-account search only over content accessible to signed-in sessions.
- Scheduled messages where supported.
- Translation, voice transcription, reminders, saved-message tools, and link/file extraction.
- Personal filters for noisy chats and senders.

## 8. Blocked users list — required behavior
- The default **Blocked Users** screen must display blocked human user accounts only.
- Blocked bots must not appear in that default people list.
- Hiding bots from the people list must never unblock them or change their server-side block status.
- Bot blocks remain effective and are managed separately in a dedicated **Blocked Bots** view/settings entry if the API exposes enough information.
- If Telegram does not expose a reliable bot/human classification for an entry, do not guess: show it in an explicitly labeled **Unclassified** section or preserve the upstream safe behavior until classification can be verified.
- Add tests covering people, bots, unknown account types, and unchanged block state.

## 9. Privacy and security
- App lock and optional per-folder or per-chat local lock.
- Hide message previews and sensitive local content.
- Spam and unknown-sender filtering.
- Suspicious-link warnings using transparent, privacy-conscious checks.
- Encrypted local library and backups.
- Secure storage for credentials and session data.
- Do not silently upload private chats. AI processing of Telegram-originated content remains disabled unless the applicable Telegram terms are authoritatively clarified.

## 10. Downloads and storage
- Unified download queue with pause/resume when supported by the underlying transfer implementation.
- Concurrency and media auto-download controls.
- Cache and storage inspection by category/chat.
- Safe cleanup that never deletes user files without confirmation.
- Bounded resource use and clear download status.

## 11. Notifications
- Unified notification center with per-account controls.
- Quiet hours, priority exceptions, and notification history where Android permits.
- Diagnostics for missed or delayed notifications.
- Explain Android battery/background restrictions; do not promise guaranteed delivery.

## 12. Dictator AI
- AI features may operate only on data sources and use cases permitted by applicable platform terms.
- Do not process Telegram-originated chat content with AI/ML while the current Telegram API Terms restriction remains unresolved.
- No mandatory paid provider; never silently upload private content.
- Non-Telegram user-provided content may be evaluated separately with explicit consent.

## 13. Local library and backups
- Save selected messages and media locally.
- Folders, tags, search, and offline access.
- Encrypted backup and restore with integrity checks.
- Respect Telegram export and API access limits.
- Do not represent local copies as cloud-synced or server-published content.

## 14. Control center and performance
- Dictator Control Center for accounts, stories, privacy, notifications, themes, downloads, and storage.
- Activity dashboard with privacy-conscious local metrics.
- Performance Mode for low-RAM devices: reduced animations, controlled media preloading, bounded caches, and minimized background work.

## Acceptance principles
- Feature parity inspiration must not remove any approved Dictator_gram feature.
- Every feature needs feasibility notes, implementation tests, and known-limitations notes.
- No unverified claims.
- No paid services or feature removals without explicit approval.
- Preserve Telegram's server-side rules and security semantics.
