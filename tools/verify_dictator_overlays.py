#!/usr/bin/env python3
"""Post-application acceptance checks for the Dictator_gram source overlays."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()

def require(path: str, tokens: tuple[str, ...]) -> str:
    file = root / path
    if not file.is_file():
        raise SystemExit(f"Missing generated overlay file: {path}")
    value = file.read_text(encoding="utf-8")
    for token in tokens:
        if token not in value:
            raise SystemExit(f"Missing required token in {path}: {token}")
    return value

hub = require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorHub.java",
    ("AES/GCM/NoPadding", "AndroidKeyStore", "copyAllNotes", "ClipboardManager",
     "setPrimaryClip", "boolean saved", "if (!saved)", "DictatorHubFolder", "DictatorHubTags",
     "folder.toLowerCase()", "tags.toLowerCase()", "my.telegram.org/auth?to=delete"),
)
ai = require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorAI.java",
    ("AES/GCM/NoPadding", "AndroidKeyStore", "HttpURLConnection",
     "setInstanceFollowRedirects(false)", '"https".equalsIgnoreCase(url.getProtocol())',
     "getUserInfo()", "getQuery()", "getRef()", "Provider: ", "24000", "1000000",
     "ClipboardManager", "ClipData.newPlainText", "DictatorAICopy"),
)
saved_messages = require(
    "TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java",
    ("dictator_select_loaded_saved", "dictator_copy_loaded_saved",
     "selectLoadedSavedMessages()", "copyLoadedSavedMessages()",
     "isDictatorSavedMessagesChat()", "candidates.size() > 100",
     "getMessageContent(message, previousUid, false)", "message.messageOwner.noforwards",
     "dictator_switch_account", "DictatorSwitchAccountInChat",
     "AlertsCreator.createAccountSelectDialog", "switchToAccount(account, true)",
     "destinationChat.setCurrentAccount(account)", "launchActivity.presentFragment(destinationChat, false, false)"),
)
focus = require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorFocusMode.java",
    ("registerActivityLifecycleCallbacks", "SystemClock.elapsedRealtime()", "daily_limit_minutes",
     "DictatorFocusFiveMinuteWarning", "DictatorFocusLimitReached", "25 * MINUTE",
     "DictatorFocusTakeBreak", "DictatorFocusContinue", "putLong(USED", "usage_day",
     "startBreakCountdown(Activity activity)", "breakEndElapsed",
     "String.format(Locale.US, \"%02d:%02d\", seconds / 60, seconds % 60)",
     "HANDLER.postDelayed(this, 1000L)", "DictatorFocusEndBreak", "breakDialog.dismiss()"),
)
if "snoozeUntil = Long.MAX_VALUE" in focus:
    raise SystemExit("Focus Mode still suppresses the daily-limit reminder for the rest of the day")
app_loader = require(
    "TMessagesProj/src/main/java/org/telegram/messenger/ApplicationLoader.java",
    ("DictatorFocusMode.install(this);", "import org.telegram.ui.DictatorFocusMode;"),
)
settings = require(
    "TMessagesProj/src/main/java/org/telegram/ui/SettingsActivity.java",
    ("9001", "9002", "9003", "9004", "9005", "9006", "9008", "DictatorFocusMode.show", "DictatorHub.show", "DictatorAI.show",
     "DictatorReactionFilter.show", "DictatorUsageStats.show", "DictatorWorkspace.show"),
)

for rel in (
    "TMessagesProj/src/main/res/values/strings.xml",
    "TMessagesProj/src/main/res/values-ar/strings.xml",
):
    path = root / rel
    try:
        tree = ET.parse(path)
    except ET.ParseError as exc:
        raise SystemExit(f"Invalid Android string XML {rel}: {exc}")
    names = [node.attrib.get("name") for node in tree.getroot().findall("string")]
    for name in (
        "DictatorFocusTitle", "DictatorFocusSummary", "DictatorFocusFiveMinuteWarning", "DictatorFocusLimitReached", "DictatorFocusLimitMessage", "DictatorFocusTakeBreak", "DictatorFocusBreakReminder", "DictatorFocusContinue", "DictatorFocusSessionDone", "DictatorFocusBreakMessage", "DictatorFocusStartBreak", "DictatorFocusSkipBreak", "DictatorFocusFiveMinuteBreak", "DictatorFocusEndBreak", "DictatorFocusUsed", "DictatorFocusRemaining", "DictatorFocusUnlimited", "DictatorFocusSetLimit", "DictatorFocusStartSession", "DictatorFocusResetToday", "DictatorFocusClose", "DictatorFocusHours", "DictatorFocusMinutes", "DictatorFocusChooseLimit", "DictatorFocusSaved", "DictatorFocusSessionStarted", "DictatorFocusResetConfirm", "DictatorFocusReset", "DictatorFocusResetDone",
        "DictatorHubCopyAll", "DictatorHubCopied", "DictatorHubFolder", "DictatorHubTags",
        "DictatorAIConfigure", "DictatorAIAsk", "DictatorAICopy", "DictatorHubDeleteAccount",
        "DictatorSelectLoadedSavedMessages", "DictatorCopyLoadedSavedMessages",
        "DictatorNoLoadedSavedMessages", "DictatorSelectedLoadedSavedMessages",
        "DictatorReactionFilterTitle", "DictatorReactionFilterSummary",
        "DictatorReactionFilterInfo", "DictatorReactionFilterHint",
        "DictatorReactionFilterSave", "DictatorReactionFilterCancel",
        "DictatorReactionFilterSaved", "DictatorReactionFilterFailed",
        "DictatorReactionFilterBlocked", "DictatorReactionFilterAllowed",
        "DictatorStatsTitle", "DictatorStatsSummary", "DictatorStatsToday",
        "DictatorStats7Days", "DictatorStats30Days", "DictatorStatsAllTime",
        "DictatorStatsScope", "DictatorStatsAllChats", "DictatorStatsPrivate",
        "DictatorStatsGroups", "DictatorStatsStickerSends", "DictatorStatsReactionAdds",
        "DictatorStatsTopPacks", "DictatorStatsTopReactions", "DictatorStatsStickerId",
        "DictatorStatsNoData", "DictatorStatsReset", "DictatorStatsResetConfirm",
        "DictatorStatsResetDone", "DictatorStatsResetFailed", "DictatorStatsClose",
        "DictatorWorkspaceTitle", "DictatorWorkspaceSummary", "DictatorWorkspaceSearch", "DictatorWorkspaceAddLink", "DictatorWorkspaceFolder", "DictatorWorkspaceFolders", "DictatorWorkspaceUnfiled",
        "DictatorWorkspaceManageFolders", "DictatorWorkspaceRenameFolder", "DictatorWorkspaceRemoveFolder",
        "DictatorWorkspaceRemoveFolderConfirm", "DictatorWorkspaceNoNamedFolders", "DictatorWorkspaceFolderNameRequired",
        "DictatorWorkspaceFolderUpdated", "DictatorWorkspaceFolderRemoved", "DictatorWorkspaceDeleteConfirm", "DictatorWorkspaceDelete", "DictatorWorkspaceEdit", "DictatorWorkspaceOpen",
        "DictatorWorkspaceBrowse", "DictatorWorkspaceLinkTitle", "DictatorWorkspaceTags",
        "DictatorWorkspaceSave", "DictatorWorkspaceCancel", "DictatorWorkspaceSaved",
        "DictatorWorkspaceInvalidOrSaveFailed", "DictatorWorkspaceEmpty", "DictatorWorkspaceReadFailed",
        "DictatorSwitchAccountInChat", "DictatorSwitchAccountUnavailable",
    "DictatorSafeContentTitle", "DictatorSafeContentSummary", "DictatorSafeContentMark",
    "DictatorSafeContentConfirm", "DictatorSafeContentAdded", "DictatorSafeContentExists",
    "DictatorSafeContentEmpty", "DictatorSafeContentRemove", "DictatorSafeContentRemoveConfirm",
    "DictatorSafeContentRemoved", "DictatorSafeContentFailed", "DictatorSafeContentCancel",
    ):
        if name not in names:
            raise SystemExit(f"Missing localized string {name} in {rel}")
        if names.count(name) != 1:
            raise SystemExit(f"Duplicate localized string {name} in {rel}")

if "getMessagesController" in ai or "MessagesStorage" in ai or "MessagesController" in ai:
    raise SystemExit("Dictator AI overlay must not access Telegram message/session APIs")

require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorReactionFilter.java",
    ("KEY_BLOCKED_LEGACY", "KEY_ALLOWED_LEGACY", "KEY_ENCRYPTED", "KEY_ALIAS",
     "AES/GCM/NoPadding", "AndroidKeyStore", "GCMParameterSpec", "persistRules",
     "loadRules", "cachedBlocked", "cachedAllowed", "isBlocked", "TL_reactionEmoji",
     "allowed.contains(emoji)", "DictatorReactionFilterBlocked", "DictatorReactionFilterAllowed",
     "legacyBlocked", "legacyAllowed", "rulesUnavailable", "Fail open",
     "TYPE_TEXT_FLAG_MULTI_LINE", "putString(KEY_ENCRYPTED", "DictatorReactionFilterInfo",
     "DictatorReactionFilterSaved", "DictatorReactionFilterCancel",
     "if (persistRules(context, blocked, allowed))"),
)
require(
    "TMessagesProj/src/main/java/org/telegram/ui/Components/Reactions/ReactionsLayoutInBubble.java",
    ("DictatorReactionFilter.isBlocked", "reactionCount.reaction"),
)

require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorWorkspace.java",
    ("AES/GCM/NoPadding", "AndroidKeyStore", "encrypted_links_v1",
     "DictatorWorkspaceAddLink", "DictatorWorkspaceBrowse", "searchLinks(Context context",
     "toLowerCase(java.util.Locale.ROOT)", "item.put(\"folder\", folder.getText().toString().trim())", "DictatorWorkspaceFolder", "showLinkActions", "editLink(Context context", "deleteLink(Context context", "links.remove(index)",
     "DictatorWorkspaceDeleteConfirm", "DictatorWorkspaceFolders", "DictatorWorkspaceUnfiled",
     "browseFolders(Context context)", "folderFilter != null", "manageFolders(Context context)",
     "renameFolder(Context context, String oldName)", "removeFolder(Context context, String folderName)",
     'item.put("folder", nextName)', 'item.put("folder", "")', "DictatorWorkspaceRemoveFolderConfirm",
     "getUserInfo()",
     '"https".equalsIgnoreCase(scheme)', '"http".equalsIgnoreCase(scheme)',
     "parsed.getHost() == null", "links.put(item)", "Intent.ACTION_VIEW"),
)

require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorUsageStats.java",
    ("MAX_EVENTS = 5000", "recordSticker", "recordReaction", "MessageObject.isStickerMessage",
     "TL_inputStickerSetID", "Unknown / Unattributed", "Calendar.getInstance()",
     "DictatorStatsResetConfirm", 'putString(EVENTS, next.toString()).apply()',
     "isGroupDialog", "ChatObject.isMegagroup", "ChatObject.isChannel", "getChat(-dialogId)",
     "event.put(\"private\", message.dialog_id > 0)", "event.put(\"private\", dialogId > 0)",
     "globalQueue.postRunnable(() -> append(event))"),
)
require(
    "TMessagesProj/src/main/java/org/telegram/messenger/SendMessagesHelper.java",
    ("DictatorUsageStats.recordSticker(currentAccount, newMsgObj)",
     "DictatorUsageStats.recordReaction(currentAccount, messageObject.getDialogId(), addedReaction)"),
)

print("Overlay acceptance checks passed: encrypted local vault and Workspace links, isolated AI, Saved Messages loaded-page actions, private-chat reaction filter, local usage statistics, settings hooks, and EN/AR XML.")

require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorSafeContent.java",
    ("AES/GCM/NoPadding", "AndroidKeyStore", "encrypted_blocklist_v1", "System.lineSeparator()",
     "confirmBlockChat", "add(Context context", "chat_id", "added_at",
     "remove(Context context", "DictatorSafeContentRemoveConfirm"),
)
require(
    "TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java",
    ("dictator_mark_mature", "DictatorSafeContent.confirmBlockChat",
     "DictatorSafeContentMark", "currentChat.title"),
)
require(
    "TMessagesProj/src/main/java/org/telegram/ui/SettingsActivity.java",
    ("9010", "DictatorSafeContent.show"),
)

print("Safe Content Guard acceptance checks passed: encrypted account-scoped manual mature-content list and EN/AR strings; manual marking only; no automatic adult classification is claimed.")


require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorSafeContent.java",
    ("BLOCKED_CACHE", "blockedIds(Context context, int account)", "isBlocked(Context context",
     "filterDialogs(Context context", "user_id", "ownerId(account)", "MAX_ACCOUNT_COUNT",
     "AES/GCM/NoPadding", "AndroidKeyStore"),
)
require(
    "TMessagesProj/src/main/java/org/telegram/ui/Adapters/DialogsSearchAdapter.java",
    ("DictatorSafeContent.isBlocked", "mContext, currentAccount"),
)

print("Safe Content Guard filtering checks passed: explicitly marked peers are hidden from ordinary dialog lists/folders and peer search; unreadable encrypted state fails open.")


require(
    "TMessagesProj/src/main/java/org/telegram/ui/DialogsActivity.java",
    ("DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, messagesController.dialogsUnreadOnly)",
     "DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, messagesController.getDialogs(folderId))",
     "DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, dialogFilter.dialogsForward)",
     "DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, dialogFilter.dialogs)"),
)


require(
    "TMessagesProj/src/main/java/org/telegram/ui/DialogsActivity.java",
    ("import org.telegram.ui.DictatorSafeContent;",
     "DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, frozenDialogsList)",
     "DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, messagesController.dialogsUnreadOnly)",
     "DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, messagesController.getDialogs(folderId))",
     "DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, dialogFilter.dialogsForward)",
     "DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, dialogFilter.dialogs)"),
)
require(
    "TMessagesProj/src/main/java/org/telegram/ui/Adapters/DialogsSearchAdapter.java",
    ("DictatorSafeContent.isBlocked(mContext, currentAccount, did)",
     "DictatorSafeContent.isBlocked(mContext, currentAccount, MessageObject.getDialogId(msg))",
     "DictatorSafeContent.isBlocked(", "-((TLRPC.Chat) obj).id"),
)
require(
    "TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java",
    ("DictatorSafeContent.isBlocked(", "DictatorSafeContentBlockedOpen",
     "return false;", "finishFragment()"),
)
require(
    "TMessagesProj/src/main/res/values/strings.xml",
    ("DictatorSafeContentBlockedOpen",),
)
require(
    "TMessagesProj/src/main/res/values-ar/strings.xml",
    ("DictatorSafeContentBlockedOpen",),
)

print("Safe Content Guard checks passed: encrypted user-scoped manual list, dialogs/folders/frozen list filtering, peer/message/public-post search filtering, direct chat-open guard, and EN/AR block notice.")


require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorWelcome.java",
    ("showOnce(Activity activity)", "welcome_preview_seen", "https://t.me/Dictator_channel2",
     "Intent.ACTION_VIEW", "DictatorWelcomeJoin", "DictatorWelcomeContinue",
     "Preview mode is deliberately non-enforcing", "setCancelable(false)"),
)
require(
    "TMessagesProj/src/main/java/org/telegram/ui/LaunchActivity.java",
    ("DictatorWelcome.showOnce(this)", "AndroidUtilities.runOnUIThread"),
)
for rel in (
    "TMessagesProj/src/main/res/values/strings.xml",
    "TMessagesProj/src/main/res/values-ar/strings.xml",
):
    path = root / rel
    tree = ET.parse(path)
    names = [node.attrib.get("name") for node in tree.getroot().findall("string")]
    for name in ("DictatorWelcomeTitle", "DictatorWelcomeMessage", "DictatorWelcomeJoin",
                 "DictatorWelcomeContinue", "DictatorWelcomeOpenFailed"):
        if names.count(name) != 1:
            raise SystemExit(f"Expected exactly one localized string {name} in {rel}")

print("First-launch welcome checks passed: official channel link, honest non-enforcing preview disclosure, one-time continue state, and EN/AR strings.")

require(
    "TMessagesProj/src/main/res/values/strings.xml",
    ("Membership verification is not configured yet",),
)


# Native story-viewer cache acceptance: account/story-scoped encrypted local archive.
require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorStoryViewVault.java",
    ("AES/GCM/NoPadding", "AndroidKeyStore", "MAX_VIEWERS_PER_STORY",
     "getClientUserId()", "TL_stories.TL_storyView", "public static synchronized void save",
     "public static synchronized ArrayList<TL_stories.TL_storyView> restore",
     "putUsers(users, false)"),
)
require(
    "TMessagesProj/src/main/java/org/telegram/ui/Stories/SelfStoryViewsPage.java",
    ("DictatorStoryViewVault.save(currentAccount, dialogId, storyItem.id, res.views, res.users)",
     "DictatorStoryViewVault.restore(currentAccount, dialogId, storyItem.id)",
     "hasNext = false", "cachedViews"),
)
print("Story Viewer Vault checks passed: native MTProto response capture, encrypted local cache, account/story isolation, and cached expiry display path.")


# Seven-account capacity acceptance: Java and JNI must agree and UI must not
# retain Telegram's old three/five-account Premium gate.
account_config = require(
    "TMessagesProj/src/main/java/org/telegram/messenger/UserConfig.java",
    ("MAX_ACCOUNT_DEFAULT_COUNT = 7", "MAX_ACCOUNT_COUNT = 7",
     "public static int getMaxAccountCount()", "return MAX_ACCOUNT_COUNT;"),
)
native_defines = require(
    "TMessagesProj/jni/tgnet/Defines.h",
    ("#define MAX_ACCOUNT_COUNT 7",),
)
account_settings = require(
    "TMessagesProj/src/main/java/org/telegram/ui/UserInfoActivity.java",
    ("UserConfig.MAX_ACCOUNT_COUNT", "new LoginActivity(availableAccount)"),
)
if "MAX_ACCOUNT_COUNT = 4" in account_config or "hasPremiumOnAccounts() ? 5 : 3" in account_config:
    raise SystemExit("Old Telegram account limit remains in UserConfig.java")
if "#define MAX_ACCOUNT_COUNT 5" in native_defines:
    raise SystemExit("Native JNI account capacity does not match Java capacity")
if ("AddAccountInfo1" in account_settings or "AddAccountInfo2" in account_settings
        or 'PremiumPreviewFragment("add_account")' in account_settings):
    raise SystemExit("Old Premium account-limit upsell remains in UserInfoActivity.java")
for path in (
    "TMessagesProj/src/main/java/org/telegram/ui/UserInfoActivity.java",
    "TMessagesProj/src/main/java/org/telegram/ui/LogoutActivity.java",
    "TMessagesProj/src/main/java/org/telegram/ui/MainTabsActivity.java",
):
    source = require(path, ("UserConfig.MAX_ACCOUNT_COUNT", "new LoginActivity(availableAccount)"))
    if "hasPremiumOnAccounts()" in source or "freeAccounts -=" in source:
        raise SystemExit("Premium-only account reservation remains in " + path)
    if "new LimitReachedBottomSheet(" in source:
        raise SystemExit("Premium account-limit dialog remains in " + path)
require(
    "TMessagesProj/src/main/java/org/telegram/ui/Components/Premium/DoubledLimitsBottomSheet.java",
    ("UserConfig.MAX_ACCOUNT_DEFAULT_COUNT, UserConfig.MAX_ACCOUNT_COUNT",
     "ConnectedAccountsLimitSubtitle, UserConfig.MAX_ACCOUNT_COUNT"),
)
print("Seven-account capacity checks passed: Java/native slot parity, seven-slot account UI, and no old Premium account gate.")


# Local inbox category acceptance: only the ordinary main inbox is filtered.
require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorInboxCategories.java",
    ("public static final int PEOPLE", "public static final int GROUPS",
     "public static final int BOTS", "public static final int CHANNELS",
     "public static final int UNKNOWN", "R.string.DictatorInboxUnknown",
     "if (category == UNKNOWN) result.add(dialog)",
     "dialog instanceof TLRPC.TL_dialogFolder",
     "setSelectedCategory(Context context, int account, int category)",
     "createTabs(",
     "Context context, int account, Runnable changed)",
     "user.bot", "UserObject.isDeleted", "UserObject.isService",
     "ChatObject.isMegagroup", "ChatObject.isChannel",
     "SharedPreferences", "owner + \"_\" + account"),
)
require(
    "TMessagesProj/src/main/java/org/telegram/ui/DialogsActivity.java",
    ("import org.telegram.ui.DictatorInboxCategories;",
     "DictatorInboxCategories.filter(currentAccount, sourceDialogs)",
     "DictatorInboxCategories.filter(currentAccount, unreadDialogs)",
     "DictatorInboxCategories.createTabs(context, currentAccount",
     "android.widget.HorizontalScrollView dictatorInboxTabs",
     "dictatorPage.listView.setPadding"),
)
for rel in (
    "TMessagesProj/src/main/res/values/strings.xml",
    "TMessagesProj/src/main/res/values-ar/strings.xml",
):
    path = root / rel
    tree = ET.parse(path)
    names = [node.attrib.get("name") for node in tree.getroot().findall("string")]
    for name in ("DictatorInboxCategoriesTitle", "DictatorInboxAll",
                 "DictatorInboxPeople", "DictatorInboxGroups",
                 "DictatorInboxBots", "DictatorInboxChannels",
                 "DictatorInboxUnknown"):
        if names.count(name) != 1:
            raise SystemExit(f"Expected exactly one {name} in {rel}")
print("Inbox taxonomy checks passed: local account-scoped selection, Telegram peer flags, isolated main-inbox hook, and EN/AR strings.")


theme = require(
    "TMessagesProj/src/main/assets/dictator_luxury.attheme",
    ("actionBarDefault=", "windowBackgroundWhite=", "windowBackgroundGray=",
     "dialogBackground=", "actionBarTabLine=", "chat_inBubble=", "chat_outBubble=",
     "chat_messageTextIn=", "chat_messageTextOut=", "chats_unreadCounter=",
     "chat_messagePanelSend="),
)
installer = require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorThemeInstaller.java",
    ("installIfNeeded(Activity activity)", "global.contains(\"theme\")",
     "Theme.applyThemeFile(themeFile, \"dictator_luxury.attheme\", null, false)",
     "luxury_theme_installed_v1", "activity.getAssets().open(\"dictator_luxury.attheme\")"),
)
launch = require(
    "TMessagesProj/src/main/java/org/telegram/ui/LaunchActivity.java",
    ("DictatorThemeInstaller.installIfNeeded(this);",),
)
print("Dictator Luxury design checks passed: custom charcoal/crimson/electric-blue palette, first-run-only installation, and preservation of any user-selected theme.")


update_center = require(
    "TMessagesProj/src/main/java/org/telegram/ui/DictatorUpdateCenter.java",
    ("api.github.com/repos/DictatorEG2/Dictator_gram/releases/latest",
     "UPDATE_MANIFEST.json", "readVerifiedAsset", "MessageDigest.getInstance(\"SHA-256\")",
     "PackageManager.GET_SIGNING_CERTIFICATES", "getPackageArchiveInfo",
     "application/vnd.android.package-archive", "AndroidUtilities.openForView",
     "release-assets.githubusercontent.com", "DictatorUpdateInstall"),
)
update_settings = require(
    "TMessagesProj/src/main/java/org/telegram/ui/SettingsActivity.java",
    ("9012", "DictatorUpdateCenter.show(getParentActivity())"),
)
workflow = require(
    ".github/workflows/android-apk.yml",
    ("UPDATE_MANIFEST.json", "apksigner", "signerSha256", "apkSize", "sha256"),
)
for rel in (
    "TMessagesProj/src/main/res/values/strings.xml",
    "TMessagesProj/src/main/res/values-ar/strings.xml",
):
    tree = ET.parse(root / rel)
    names = [node.attrib.get("name") for node in tree.getroot().findall("string")]
    for name in (
        "DictatorUpdateTitle", "DictatorUpdateSummary", "DictatorUpdateCheck",
        "DictatorUpdateChecking", "DictatorUpdateCurrent", "DictatorUpdateNoRelease",
        "DictatorUpdateAvailable", "DictatorUpdateInstall", "DictatorUpdateCancel",
        "DictatorUpdateError", "DictatorUpdateSecurity",
    ):
        if names.count(name) != 1:
            raise SystemExit(f"Expected exactly one {name} in {rel}")
print("Update-center checks passed: fixed GitHub source, manifest/APK SHA-256, installed signer continuity, package/version validation, and user-confirmed Android installer.")
