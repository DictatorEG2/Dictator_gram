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
