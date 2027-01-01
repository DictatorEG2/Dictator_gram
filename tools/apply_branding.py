#!/usr/bin/env python3
"""Apply Dictator_gram's private identity to a clean Telegram Android checkout.

This intentionally changes branding/package identity only. Core Telegram behavior
and protocol handling remain upstream until dedicated tested patches are ready.
"""
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()

def replace_once(path: Path, old: str, new: str) -> None:
    if not path.is_file():
        raise SystemExit(f"Required upstream file missing: {path}")
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one match in {path}, found {count}: {old}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")

strings = root / "TMessagesProj/src/main/res/values/strings.xml"
replace_once(strings, '<string name="AppName">Telegram</string>',
             '<string name="AppName">Dictator_gram</string>')
replace_once(strings, '<string name="AppNameBeta">Telegram Beta</string>',
             '<string name="AppNameBeta">Dictator_gram</string>')

icon = root / "TMessagesProj/src/main/res/drawable/ic_dictator_launcher.xml"
icon.parent.mkdir(parents=True, exist_ok=True)
icon.write_text("""<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path android:fillColor="#101014" android:pathData="M0,0h108v108h-108z" />
    <path
        android:fillColor="#17151B"
        android:strokeColor="#8F1734"
        android:strokeWidth="3"
        android:pathData="M54,8 A46,46 0,1 1,53.9 8 Z" />
    <path
        android:fillColor="#F4F1F2"
        android:fillType="evenOdd"
        android:pathData="M31,27h23c19,0 31,11 31,27s-12,27 -31,27h-23z M45,40v28h8c11,0 18,-5 18,-14s-7,-14 -18,-14z" />
    <path
        android:strokeColor="#1677D2"
        android:strokeWidth="4"
        android:strokeLineCap="round"
        android:pathData="M27,77l12,-12" />
    <path android:fillColor="#8F1734" android:pathData="M76,24l5,5 -5,5 -5,-5z" />
</vector>
""", encoding="utf-8")

manifest_paths = [
    "TMessagesProj/config/debug/AndroidManifest.xml",
    "TMessagesProj/config/debug/AndroidManifest_SDK23.xml",
    "TMessagesProj/config/release/AndroidManifest.xml",
    "TMessagesProj/config/release/AndroidManifest_SDK23.xml",
    "TMessagesProj/config/release/AndroidManifest_standalone.xml",
]
for rel in manifest_paths:
    path = root / rel
    if not path.is_file():
        raise SystemExit(f"Required upstream manifest missing: {path}")
    text = path.read_text(encoding="utf-8")
    import re
    updated, count = re.subn(r'android:icon="@mipmap/[^"]+"',
                             'android:icon="@drawable/ic_dictator_launcher"', text, count=1)
    if count != 1:
        raise SystemExit(f"Expected one launcher icon in {path}, found {count}")
    path.write_text(updated, encoding="utf-8")

print("Dictator_gram identity applied: app label, package handled by CI, launcher icon.")


# Install a distinct, low-resource Dictator Luxury theme on first launch only.
# Existing user-selected themes are never overwritten.
theme_asset = root / "TMessagesProj/src/main/assets/darkblue.attheme"
if not theme_asset.is_file():
    raise SystemExit(f"Required upstream base theme missing: {theme_asset}")
theme_lines = theme_asset.read_text(encoding="utf-8").splitlines()
palette = {
    "actionBarDefault": "#101014",
    "actionBarDefaultTitle": "#F5F1F4",
    "actionBarDefaultIcon": "#F5F1F4",
    "windowBackgroundWhite": "#101014",
    "windowBackgroundGray": "#17161D",
    "dialogBackground": "#1C1A22",
    "dialogBackgroundGray": "#24222A",
    "actionBarTabActiveText": "#F5F1F4",
    "actionBarTabLine": "#A51F45",
    "windowBackgroundWhiteBlueText": "#4C9BEE",
    "windowBackgroundWhiteBlueIcon": "#4C9BEE",
    "progressCircle": "#4C9BEE",
    "dialogButton": "#A51F45",
    "dialogSearchBackground": "#24222A",
    "dialogSearchText": "#F5F1F4",
    "dialogSearchHint": "#A7A1AA",
    "chat_inBubble": "#24222A",
    "chat_inBubbleSelected": "#35232D",
    "chat_outBubble": "#402332",
    "chat_outBubbleSelected": "#563044",
    "chat_messageTextIn": "#F2EEF2",
    "chat_messageTextOut": "#FFF7FA",
    "chat_inReplyLine": "#A51F45",
    "chat_outReplyLine": "#4C9BEE",
    "chats_name": "#F5F1F4",
    "chats_nameMessage": "#AAA4AE",
    "chats_unreadCounter": "#A51F45",
    "chat_messagePanelSend": "#A51F45",
    "divider": "#2BFFFFFF",
    "checkboxSquareBackground": "#A51F45",
    "switchTrackBlueChecked": "#A51F45",
    "dialogTextBlack": "#F5F1F4",
    "dialogTextGray": "#AAA4AE",
    "dialogTextLink": "#4C9BEE",
    "dialogInputField": "#AAA4AE",
    "windowBackgroundWhiteInputField": "#34313B",
    "windowBackgroundWhiteInputFieldActivated": "#A51F45",
    "actionBarDefaultSelector": "#24A51F45",
}
seen = set()
updated = []
for line in theme_lines:
    if "=" not in line:
        updated.append(line)
        continue
    key, value = line.split("=", 1)
    if key in palette:
        if key in seen:
            raise SystemExit(f"Duplicate theme color key in upstream asset: {key}")
        seen.add(key)
        hex_value = palette[key].lstrip("#")
        number = int(hex_value, 16)
        if len(hex_value) == 6:
            number |= 0xFF000000
        signed = number if number < 0x80000000 else number - 0x100000000
        updated.append(f"{key}={signed}")
    else:
        updated.append(line)
missing = sorted(set(palette) - seen)
if missing:
    raise SystemExit("Upstream dark theme is missing required palette keys: " + ", ".join(missing))
luxury_asset = root / "TMessagesProj/src/main/assets/dictator_luxury.attheme"
luxury_asset.write_text("\n".join(updated) + "\n", encoding="utf-8")

installer = root / "TMessagesProj/src/main/java/org/telegram/ui/DictatorThemeInstaller.java"
installer.write_text(r"""package org.telegram.ui;

import android.app.Activity;
import android.content.SharedPreferences;
import android.text.TextUtils;

import org.telegram.messenger.FileLog;
import org.telegram.messenger.MessagesController;
import org.telegram.ui.ActionBar.Theme;

import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;

/** First-run theme installer. It never replaces a theme selected by the user. */
public final class DictatorThemeInstaller {
    private static final String PREFS = "dictator_design_preferences";
    private static final String APPLIED = "luxury_theme_installed_v1";

    private DictatorThemeInstaller() {
    }

    public static void installIfNeeded(Activity activity) {
        if (activity == null) {
            return;
        }
        SharedPreferences preferences = activity.getSharedPreferences(PREFS, Activity.MODE_PRIVATE);
        if (preferences.getBoolean(APPLIED, false)) {
            return;
        }
        try {
            SharedPreferences global = MessagesController.getGlobalMainSettings();
            if (global.contains("theme")) {
                preferences.edit().putBoolean(APPLIED, true).apply();
                return;
            }
            File themeFile = new File(activity.getCacheDir(), "dictator_luxury.attheme");
            try (InputStream input = activity.getAssets().open("dictator_luxury.attheme");
                 FileOutputStream output = new FileOutputStream(themeFile, false)) {
                byte[] buffer = new byte[4096];
                int count;
                while ((count = input.read(buffer)) != -1) {
                    output.write(buffer, 0, count);
                }
                output.flush();
            }
            Theme.ThemeInfo applied = Theme.applyThemeFile(themeFile, "dictator_luxury.attheme", null, false);
            if (applied != null) {
                preferences.edit().putBoolean(APPLIED, true).apply();
            }
        } catch (Throwable error) {
            FileLog.e(error);
        }
    }
}
""", encoding="utf-8")

launch = root / "TMessagesProj/src/main/java/org/telegram/ui/LaunchActivity.java"
replace_once(launch, "        Theme.loadWallpaper(true);\n",
             "        Theme.loadWallpaper(true);\n        DictatorThemeInstaller.installIfNeeded(this);\n")

print("Dictator Luxury theme generated from the pinned upstream dark theme and installed only on first launch when no user theme has been selected.")
