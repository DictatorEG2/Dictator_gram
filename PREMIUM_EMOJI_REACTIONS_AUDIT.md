# Dictator_gram — Premium Custom Emoji & Paid Reactions Feasibility Audit

**Date:** 2026-12-18  
**Branch:** `phase-0/source-audit`  
**Status:** Source/API feasibility review; no implementation changes made.

## Repository findings

- Repository: https://github.com/DictatorEG2/Dictator_gram
- The repository is a build/configuration wrapper, not a checked-in Telegram Android source tree.
- The Android workflow downloads `TelegramMessenger/Telegram-Android` at `master` during each build, then applies branding and builds `afatDebug`.
- The existing branding script changes app labels and launcher icon only.
- The working branch is `phase-0/source-audit`; do not merge to `main` without owner approval.
- Because the workflow tracks `master`, upstream source is not pinned to a reviewed immutable commit. Pinning should be handled as a separate reproducibility fix before feature patches are added.

## Custom Emoji findings

Telegram's official MTProto schema defines:

- `documentAttributeCustomEmoji.free`: whether a custom emoji can be sent by non-Premium users.
- `messageEntityCustomEmoji`: a message entity carrying the original custom emoji `document_id`.
- The entity must wrap exactly the regular Unicode emoji specified by the document's `alt` value.
- Telegram documents that sending a custom emoji uses this entity; the `free` property is a server-defined eligibility indicator, not a client-side override switch.

Changing the locally cached `free` flag, hiding a Premium prompt, or hosting the TGS/WEBP asset on Cloudflare cannot grant server-side send permission. A locally rendered span can display an asset only on this client; it cannot make Telegram's official clients receive the same inline custom emoji unless Telegram accepts the corresponding server-side message entity.

## Paid reaction findings

Telegram distinguishes ordinary/custom reactions from paid Star reactions:

- `messages.sendReaction` accepts ordinary `reactionEmoji` and `reactionCustomEmoji`, but not `reactionPaid`.
- The official API directs clients to `messages.sendPaidReaction` for paid Star reactions.
- The paid-reaction method transfers the requested count of Telegram Stars to the channel balance.
- Telegram's official Android client uses `TL_messages_sendPaidReaction` from `StarsController`.

Therefore, a client-side patch or Cloudflare-hosted animation cannot create an authentic paid Star reaction without the server-side Stars transaction. Faking the visual counter locally would not create a real reaction visible to other Telegram clients and is explicitly not treated as successful implementation.

## Feasibility decision

| Requested behavior | Feasibility |
|---|---|
| Send a Premium-only custom emoji as an authentic inline entity from an ineligible account | Not supported by the documented API; server eligibility applies |
| Display an asset locally inside Dictator_gram | Technically possible as a local-only rendering feature, but not visible as that inline emoji in official Telegram |
| Host user-owned/licensed emoji assets on Cloudflare | Technically possible; storage does not grant Telegram send permissions |
| Create an authentic paid Star reaction without Stars | Not supported; the API operation transfers Stars |
| Send a regular sticker using an allowed sticker document | Separate supported capability, but it is a sticker message, not an inline custom emoji or paid reaction |

## Safe implementation direction

Do not patch or spoof Telegram's entitlement fields, fabricate successful server responses, or alter paid-reaction accounting.

A compliant feature can still be built around:
1. A personal custom-emoji library for assets the owner has rights to use, clearly labeled local-only when they cannot be sent as Telegram custom emoji.
2. Native sending of custom emojis that Telegram marks as free or otherwise permits for the account/group.
3. Native sticker sending where Telegram permits the document to be sent as a sticker.
4. Native paid reactions only through Telegram's official Stars flow.

## Sources

- Telegram Custom Emoji API: https://core.telegram.org/api/custom-emoji
- `documentAttributeCustomEmoji`: https://core.telegram.org/constructor/documentAttributeCustomEmoji
- `messageEntityCustomEmoji`: https://core.telegram.org/constructor/messageEntityCustomEmoji
- Telegram Message Reactions API: https://core.telegram.org/api/reactions
- `messages.sendReaction`: https://core.telegram.org/method/messages.sendReaction
- Telegram FAQ — Stickers, Emoji and Reactions: https://telegram.org/faq

## Next step

If the owner approves the safe scope above, implement a separate local custom-emoji library and native-compatible free emoji/sticker sending. Keep the paid Stars flow unchanged.
