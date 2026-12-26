#!/usr/bin/env python3
"""Local encrypted archive for viewer data Telegram returns for the user's own stories."""

from __future__ import annotations

import argparse
import asyncio
import base64
import getpass
import hashlib
import json
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from cryptography.fernet import Fernet, InvalidToken
from telethon import TelegramClient, errors, functions, types

HERE = Path(__file__).resolve().parent
SESSION = HERE / "story_vault.session"
VAULT = HERE / "story_viewers.vault"
SALT_FILE = HERE / "story_viewers.salt"
APP_NAME = "Dictator Gram Story Viewer Vault"


def derive_fernet(password: str, salt: bytes) -> Fernet:
    key = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 600_000, dklen=32)
    return Fernet(base64.urlsafe_b64encode(key))


def load_vault(password: str) -> tuple[dict[str, Any], Fernet]:
    if SALT_FILE.exists():
        salt = SALT_FILE.read_bytes()
    else:
        salt = os.urandom(16)
        SALT_FILE.write_bytes(salt)
        try:
            os.chmod(SALT_FILE, 0o600)
        except OSError:
            pass
    cipher = derive_fernet(password, salt)
    if not VAULT.exists():
        return {"version": 1, "stories": {}}, cipher
    try:
        raw = cipher.decrypt(VAULT.read_bytes())
        data = json.loads(raw.decode("utf-8"))
        if data.get("version") != 1 or not isinstance(data.get("stories"), dict):
            raise ValueError("Unsupported vault format")
        return data, cipher
    except (InvalidToken, json.JSONDecodeError, ValueError) as exc:
        raise SystemExit("تعذر فتح الخزنة: كلمة المرور خطأ أو الملف تالف.") from exc


def save_vault(data: dict[str, Any], cipher: Fernet) -> None:
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    temp = VAULT.with_suffix(".vault.tmp")
    temp.write_bytes(cipher.encrypt(payload))
    try:
        os.chmod(temp, 0o600)
    except OSError:
        pass
    temp.replace(VAULT)
    try:
        os.chmod(VAULT, 0o600)
    except OSError:
        pass


def user_details(user: Any) -> dict[str, Any]:
    return {
        "id": int(user.id),
        "name": " ".join(x for x in [getattr(user, "first_name", None), getattr(user, "last_name", None)] if x),
        "username": getattr(user, "username", None),
    }


def view_record(view: Any, users: dict[int, Any]) -> dict[str, Any] | None:
    # Only ordinary storyView entries represent a direct viewer.
    if not isinstance(view, types.StoryView):
        return None
    user_id = int(view.user_id)
    user = users.get(user_id)
    date = int(view.date)
    return {
        "user_id": user_id,
        "name": " ".join(x for x in [
            getattr(user, "first_name", None), getattr(user, "last_name", None)
        ] if x) if user else "",
        "username": getattr(user, "username", None) if user else None,
        "viewed_at": datetime.fromtimestamp(date, timezone.utc).isoformat(),
        "reaction": str(getattr(view, "reaction", "") or "") or None,
    }


async def get_active_story_ids(client: TelegramClient) -> list[int]:
    result = await client(functions.stories.GetPeerStoriesRequest(peer=types.InputPeerSelf()))
    stories = getattr(result, "stories", None)
    found: list[int] = []
    for story in stories or []:
        if isinstance(story, (types.StoryItem, types.StoryItemSkipped)):
            found.append(int(story.id))
    return found


async def scan_story(client: TelegramClient, story_id: int, data: dict[str, Any]) -> int:
    key = str(story_id)
    record = data["stories"].setdefault(key, {
        "story_id": story_id,
        "first_seen": datetime.now(timezone.utc).isoformat(),
        "last_scan": None,
        "viewers": {},
        "complete_pages_seen": False,
    })
    offset = ""
    saved = 0
    page_guard: set[str] = set()
    users_by_id: dict[int, Any] = {}

    while True:
        result = await client(functions.stories.GetStoryViewsListRequest(
            peer=types.InputPeerSelf(),
            id=story_id,
            offset=offset,
            limit=100,
        ))
        for user in getattr(result, "users", []) or []:
            users_by_id[int(user.id)] = user

        views = getattr(result, "views", []) or []
        for view in views:
            item = view_record(view, users_by_id)
            if item is None:
                continue
            viewer_key = str(item["user_id"])
            previous = record["viewers"].get(viewer_key, {})
            # Keep the newest returned profile details and original timestamp.
            merged = {**previous, **item}
            if previous != merged:
                record["viewers"][viewer_key] = merged
                saved += 1

        next_offset = getattr(result, "next_offset", None)
        if not next_offset:
            record["complete_pages_seen"] = True
            break
        next_offset = str(next_offset)
        if next_offset in page_guard or next_offset == offset:
            break
        page_guard.add(next_offset)
        offset = next_offset

    record["last_scan"] = datetime.now(timezone.utc).isoformat()
    record["last_reported_count"] = len(record["viewers"])
    return saved


async def show_vault() -> None:
    password = getpass.getpass("كلمة مرور الخزنة: ")
    data, _ = load_vault(password)
    if not data["stories"]:
        print("لا توجد قصص محفوظة حتى الآن.")
        return
    for story_id, story in sorted(data["stories"].items(), key=lambda x: int(x[0])):
        print(f"\nالقصة #{story_id} — {len(story['viewers'])} مشاهد محفوظ")
        for viewer in sorted(story["viewers"].values(), key=lambda x: x.get("viewed_at", "")):
            name = viewer.get("name") or "بدون اسم"
            username = f" (@{viewer['username']})" if viewer.get("username") else ""
            print(f"- {name}{username} | ID: {viewer['user_id']} | {viewer['viewed_at']}")


async def run(args: argparse.Namespace) -> None:
    api_id_text = input("Telegram API ID: ").strip()
    api_hash = getpass.getpass("Telegram API Hash (hidden): ").strip()
    if not api_id_text.isdigit() or not api_hash:
        raise SystemExit("API ID/API Hash غير صالحين.")
    api_id = int(api_id_text)
    phone = input("رقم الهاتف بصيغة دولية: ").strip()
    password = getpass.getpass("أنشئ كلمة مرور للخزنة المحلية: ")
    if len(password) < 10:
        raise SystemExit("استخدم كلمة مرور للخزنة لا تقل عن 10 أحرف.")
    data, cipher = load_vault(password)

    client = TelegramClient(str(SESSION), api_id, api_hash)
    await client.start(phone=phone)
    me = await client.get_me()
    print(f"تم تسجيل الدخول محليًا: {getattr(me, 'first_name', '')} (ID: {me.id})")
    print("جارٍ فحص قصصك أنت فقط. اضغط Ctrl+C للإيقاف.")

    try:
        while True:
            try:
                story_ids = await get_active_story_ids(client)
                # Also retry previously discovered IDs while Telegram still exposes their lists.
                known_ids = [int(x) for x in data["stories"].keys()]
                all_ids = sorted(set(story_ids + known_ids))
                total_new = 0
                for story_id in all_ids:
                    try:
                        total_new += await scan_story(client, story_id, data)
                    except (errors.StoryIdInvalidError, errors.PeerIdInvalidError):
                        continue
                    except errors.RPCError as exc:
                        print(f"تعذر فحص القصة #{story_id}: {exc.__class__.__name__}")
                        continue
                save_vault(data, cipher)
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "
                      f"قصص مفحوصة: {len(all_ids)} | سجلات جديدة/محدثة: {total_new}")
            except errors.FloodWaitError as exc:
                print(f"تيليجرام طلب الانتظار {exc.seconds} ثانية؛ سيتم احترام المهلة.")
                await asyncio.sleep(exc.seconds + 2)
            if args.once:
                break
            await asyncio.sleep(max(2, args.interval) * 60)
    finally:
        await client.disconnect()


def main() -> None:
    parser = argparse.ArgumentParser(description=APP_NAME)
    parser.add_argument("--once", action="store_true", help="scan once and exit")
    parser.add_argument("--interval", type=int, default=10, help="poll interval in minutes")
    parser.add_argument("--show", action="store_true", help="show the encrypted local archive")
    args = parser.parse_args()
    if args.show:
        asyncio.run(show_vault())
    else:
        asyncio.run(run(args))


if __name__ == "__main__":
    main()
