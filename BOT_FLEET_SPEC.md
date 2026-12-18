# Dictator_gram — Bot Fleet Specification (Proposal)

Status: planning proposal only. No runtime implementation is authorized by this document.
Target branch: docs/dictator-ai-agent-architecture
Project: Dictator_gram (official Telegram Android client fork)

## Goal

Provide one in-app control center for an owner-configurable, practically unbounded number of owner-authorized Telegram bots. The app must not impose an arbitrary fixed cap; actual capacity is bounded by device storage/memory, API limits, and safe performance. The owner may optionally organize bots into groups and profiles. Bot tokens authenticate bot identities through Telegram Bot API; they are not user-account login sessions.

## 1. Bot Vault

- Add a bot by pasting its BotFather token.
- Validate with Telegram getMe and show bot name, username, and status.
- Store tokens encrypted at rest using Android Keystore-backed encryption; never print tokens in logs, analytics, crash reports, or UI after save.
- Provide reveal-on-demand, replace token, disconnect, and revoke/rotate guidance.
- Never send tokens to an untrusted third-party service. If a remote gateway is later required, require explicit approval and use authenticated TLS, strict access control, redaction, and no token logging.
- No fixed product cap for the number of locally registered bots. Use lazy loading, pagination/virtualized lists, bounded status polling, and per-bot controls so large fleets do not degrade weak devices. Do not add paid membership or billing in this phase.

## 2. Bot Fleet Dashboard

- List all connected bots with online/API status, last checked time, token validity, and assigned groups.
- Per-bot enable/disable switch and per-group permission matrix.
- Select a group and see which connected bots are already members, which are absent, and which permissions are missing.
- Provide an explicit add/invite flow for each bot. Bots do not automatically join a group merely because the human user joins it; Telegram requires each bot to be added or otherwise invoked through supported guest functionality.
- Show a clear preview of the bot identity before any action.

## 3. Group Action Profiles

Each group gets its own profile with independent toggles:
- Allow this bot to send a message when the owner explicitly selects it.
- Allow this bot to react to a message when the owner explicitly selects it.
- Manual reaction mode: choose the target message, reaction, and one or more bots; preview and confirm.
- Optional reaction-follow mode: selected bots may mirror the owner's own reaction only when Telegram delivers the relevant reaction update and the bot has the required admin permission/update configuration. Off by default; per-group and per-bot opt-in. Never mirror reactions set by bots or generate repetitive engagement.
- Allow replies/commands for the bot's own supported workflows.
- Pause all fleet actions in this group.
- No automatic posting on every group entry, no unsolicited message blasts, and no hidden activity.

## 4. Composer and Action Controls

- Add a Fleet button beside the message composer.
- Support both send workflows: (A) choose one or more bots manually for each message; (B) choose a per-group preset of eligible bots, while still showing a clear preview and requiring confirmation before each externally visible send.
- Compose once, then explicitly select one bot or a subset of bots to send the same approved message as their own bot identities.
- Preview each bot identity and destination before sending.
- Show per-bot send results and errors; allow retry only for failed sends.
- For reactions, choose the target message and reaction, then select the bot(s); verify the reaction is allowed in that chat before attempting it.
- Use per-bot and per-group cooldowns, deduplication, rate limits, and a global pause switch.
- Never bypass Telegram limits, restrictions, bans, admin permissions, or paid-reaction rules.

## 5. Telegram API Boundaries

- Bots are separate bot identities, not extra human accounts. They have the Telegram "bot" identity and Bot API limitations.
- A bot cannot be silently added to every group the owner enters. It must be added/invited or use a Telegram-supported guest interaction where available; guest access is limited and does not grant group history.
- Bot API reaction updates about users require the bot to be an administrator and to explicitly request message_reaction updates. Updates are not delivered for reactions set by bots.
- Bots can set ordinary supported reactions with setMessageReaction, subject to chat availability and Bot API limits; paid reactions are not supported.
- Bots generally do not see all group messages unless privacy settings/admin permissions allow it. Do not promise full visibility.
- Sending messages must be an explicit owner action or a clearly configured, disclosed workflow; respect group rules and Telegram rate limits.

## 6. Useful Additions

- Per-bot templates and signatures (e.g. support, moderation, announcements).
- Per-bot command shortcuts and quick actions.
- Health check and token-expiry/invalid-token warnings (without exposing the token).
- Group presets: Moderation, Support, Announcements, Quiet mode.
- Activity ledger: who/which bot did what, in which group, and when; local retention controls.
- Emergency Stop: disable all bots and queued actions immediately.
- Export/import encrypted bot configuration without exporting plaintext tokens.
- Accessibility: Arabic RTL and English, clear bot identity labels, weak-device-friendly list and polling.

## 7. Non-goals and safeguards

- No user-account session import or userbot automation under the guise of bot-token login.
- No automatic mass joining, mass reactions, repetitive engagement farming, unsolicited bulk messaging, or evasion of Telegram restrictions.
- No hidden actions. The owner must be able to inspect and stop each action.
- No mandatory paid provider, cloud service, database, or membership payment in this phase.
- Do not implement until the user approves the updated SPEC and PLAN. Existing approved Dictator_gram features remain in force; this proposal does not authorize notification work or changes to main.

## Acceptance Tests

1. Add a large test fleet of valid owner-controlled bots without an arbitrary app cap; reject invalid/revoked tokens without leaking token text.
2. Verify tokens remain encrypted at rest and absent from logs/crash output.
3. Assign bots to groups independently; absent bots are clearly marked and never assumed to be present.
4. Send a test message only after preview and explicit confirmation; verify the sender identity is the selected bot.
5. Verify both manual reactions and opt-in reaction-follow mode; handle unsupported/paid reactions gracefully.
6. Verify reaction-follow mode stays off by default and works only when Telegram supplies the required update and permissions; verify manual mode independently.
7. Verify both per-send bot selection and group presets, with preview/confirmation; test cooldowns, deduplication, emergency stop, error reporting, and no automatic join/send behavior.
8. Load-test a large bot list on the target low-resource device; verify pagination, bounded polling, and no unbounded background work.
9. Test on the target low-resource Android device before claiming release readiness.


## Owner-approved configuration (2026-12-18)
- Fleet capacity: unlimited in product terms; no arbitrary fixed bot count. Practical limits are device resources, Telegram API limits, and safe polling/operation controls.
- Reactions: both manual selection and optional reaction-follow mode. Reaction-follow is off by default and requires the documented Telegram update and permission conditions.
- Sending: both per-send bot selection and per-group bot presets. Every externally visible send remains previewed and explicitly confirmed.
