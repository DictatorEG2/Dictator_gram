# Dictator_gram — Dictator Luxury Design System

**Status:** Implemented as a guarded first-run theme overlay; awaiting CI validation and Android runtime review.

## Design intent
A calmer, lighter-to-render interface that feels distinct without making familiar messaging tasks harder. The visual language is called **Dictator Luxury**.

## Visual tokens
- **Base:** near-black charcoal `#101014`.
- **Secondary surfaces:** graphite `#17161D` and raised panels `#24222A`.
- **Primary accent:** restrained crimson `#A51F45` for active state, selection, and primary actions.
- **Secondary accent:** electric blue `#4C9BEE` for links, progress, and informational emphasis.
- **Text:** soft white `#F5F1F4`, secondary gray `#AAA4AE`.
- **Chat surfaces:** graphite incoming bubbles and muted wine outgoing bubbles.
- **Dividers and touch feedback:** low-alpha overlays; no heavy blur, shader, or continuous animation added.

## Interaction principles
1. Preserve Telegram's familiar chat, search, back, and account workflows.
2. Use color semantically; crimson is not a generic decoration and blue remains informational.
3. Keep motion inherited from the upstream client; do not add always-running animation or extra background work.
4. Preserve user-selected themes. The new theme is installed only on a fresh profile with no previously selected theme.
5. Keep Arabic RTL and English LTR behavior inherited from Telegram's localization and layout system.
6. No font, image, icon-pack, or runtime dependency was added.

## Implementation
- `tools/apply_branding.py` derives `dictator_luxury.attheme` from the pinned upstream dark theme and replaces a verified set of semantic color tokens.
- `DictatorThemeInstaller` applies the theme once on first launch only when the global settings do not already contain a selected theme.
- `tools/verify_dictator_overlays.py` checks the generated palette, installer guard, and launch hook.

## Verification boundaries
CI overlay validation proves the generated theme and source patch integrate with the pinned checkout. It does not prove the APK compiles, that colors are visually balanced on-device, or that every dialog/media screen renders as intended. Those require a successful Android build and screenshot/device review.
