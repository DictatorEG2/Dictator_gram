# Telethon Story Viewer Vault

A local Termux/Python companion utility for archiving the viewers Telegram makes available for **your own stories**.

## What it does
- Logs in as your own Telegram user account using Telethon (not a Bot API token).
- Finds your currently active stories and fetches their viewer pages using Telegram's official MTProto method.
- Saves returned viewer IDs, names/usernames when supplied, and view timestamps into a password-encrypted local vault.
- Re-checks known story IDs while the program is running, so newly available viewers can be added.
- Never uploads the vault or Telegram session to a server.

## Important limits
- Start it while your story is still active. It discovers stories from your active story list; it cannot magically discover an old story after Telegram removes it from that list.
- It can only save viewers Telegram returns at the time of each scan. Keep the script running and connected for best coverage; Termux/Android may stop background processes.
- Telegram controls when viewer lists expire. This tool cannot bypass Premium rules, privacy settings, server-side expiry, or recover viewers that were never returned.
- Public forwards/reposts are not counted as ordinary viewers in this vault.
- The Telethon session file and encrypted vault are sensitive. Keep them private and never send them to anyone.

## Setup on Termux
1. Install Python: `pkg update && pkg install python`
2. Enter this folder and install dependencies: `pip install -r requirements.txt`
3. Create your own Telegram API app at https://my.telegram.org and keep its API ID/hash private.
4. Run: `python story_vault.py`
5. Enter API ID, API hash, phone number, Telegram login code, and your 2-step password (if enabled) when prompted.
6. Set a strong vault password. The vault is encrypted locally.

The login code and 2-step password are entered only into the local Termux prompt. Never paste them into ChatGPT or commit them to GitHub.

## Commands
- `python story_vault.py` — start polling. Default interval is 10 minutes.
- `python story_vault.py --once` — scan once and exit.
- `python story_vault.py --interval 10` — poll every 10 minutes.
- `python story_vault.py --show` — decrypt and display saved records.

Press Ctrl+C to stop polling.
