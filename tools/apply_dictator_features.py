#!/usr/bin/env python3
"""Apply tested Dictator_gram UI patches to the pinned Telegram Android source.

This overlay is intentionally small and guarded: it fails closed if upstream has
changed the expected insertion points, rather than silently skipping a feature.
"""
from pathlib import Path
import sys

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()


def patch_once(path: Path, old: str, new: str) -> None:
    if not path.is_file():
        raise SystemExit(f"Required upstream file missing: {path}")
    source = path.read_text(encoding="utf-8")
    count = source.count(old)
    if count != 1:
        raise SystemExit(
            f"Expected exactly one patch anchor in {path}; found {count}. "
            "Upstream changed: stop and review instead of applying an unsafe patch."
        )
    path.write_text(source.replace(old, new, 1), encoding="utf-8")


# Channel custom reactions already support Telegram custom-emoji documents in
# eligible channels. Add an explicit entry point to create/manage a user's pack.
reaction_editor = ROOT / (
    "TMessagesProj/src/main/java/org/telegram/ui/Components/Reactions/"
    "ChatCustomReactionsEditActivity.java"
)
patch_once(
    reaction_editor,
    "import org.telegram.ui.Cells.TextInfoPrivacyCell;\n",
    "import org.telegram.ui.Cells.TextInfoPrivacyCell;\n"
    "import org.telegram.ui.Cells.TextCell;\n",
)
patch_once(
    reaction_editor,
    """        addReactionSettingsView(editText, false);

        TextInfoPrivacyCell infoCell2 = new TextInfoPrivacyCell(context, 12, resourceProvider);
""",
    """        addReactionSettingsView(editText, false);

        TextCell addCustomReactionCell = new TextCell(context, resourceProvider);
        addCustomReactionCell.setTextAndIcon(
                getString(R.string.DictatorAddCustomReaction), R.drawable.msg_sticker, false
        );
        addCustomReactionCell.setOnClickListener(v ->
                Browser.openUrl(getContext(), "https://t.me/stickers")
        );
        addReactionSettingsView(addCustomReactionCell, false);

        TextInfoPrivacyCell infoCell2 = new TextInfoPrivacyCell(context, 12, resourceProvider);
""",
)

# Keep the label localized in both supported primary locales.
patch_once(
    ROOT / "TMessagesProj/src/main/res/values/strings.xml",
    "</resources>",
    '    <string name="DictatorAddCustomReaction">Add custom emoji / sticker pack</string>\n</resources>',
)
patch_once(
    ROOT / "TMessagesProj/src/main/res/values-ar/strings.xml",
    "</resources>",
    '    <string name="DictatorAddCustomReaction">إضافة إيموجي مخصص / حزمة ملصقات</string>\n</resources>',
)

print("Applied Dictator_gram channel custom-reaction pack action (English + Arabic).")
