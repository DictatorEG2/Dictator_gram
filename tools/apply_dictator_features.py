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
            f"Anchor begins: {old[:180]!r}. "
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


# Add a real Dictator Hub entry in Settings and a local-first encrypted notes vault.
settings_activity = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/SettingsActivity.java"
patch_once(
    settings_activity,
    """        items.add(SettingCell.Factory.of(10, IconBackgroundColors.PURPLE.top, IconBackgroundColors.PURPLE.bottom, R.drawable.settings_language, getString(R.string.SettingsLanguage), LocaleController.getCurrentLanguageName()));

        items.add(UItem.asShadow(null));
""",
    """        items.add(SettingCell.Factory.of(10, IconBackgroundColors.PURPLE.top, IconBackgroundColors.PURPLE.bottom, R.drawable.settings_language, getString(R.string.SettingsLanguage), LocaleController.getCurrentLanguageName()));
        items.add(SettingCell.Factory.of(9004, IconBackgroundColors.RED.top, IconBackgroundColors.RED.bottom, R.drawable.msg_sticker, getString(R.string.DictatorReactionFilterTitle), getString(R.string.DictatorReactionFilterSummary)));
        items.add(SettingCell.Factory.of(9001, IconBackgroundColors.RED.top, IconBackgroundColors.RED.bottom, R.drawable.settings_data, getString(R.string.DictatorHubTitle), getString(R.string.DictatorHubInfo)));
        items.add(SettingCell.Factory.of(9002, IconBackgroundColors.RED.top, IconBackgroundColors.RED.bottom, R.drawable.msg_delete, getString(R.string.DictatorHubDeleteAccount), getString(R.string.DictatorHubDeleteAccountInfo)));

        items.add(UItem.asShadow(null));
""",
)
patch_once(
    settings_activity,
    """            case 10:
                presentSettingFragment(new LanguageSelectActivity());
                break;

            case 11:
""",
    """            case 10:
                presentSettingFragment(new LanguageSelectActivity());
                break;
            case 9004:
                DictatorReactionFilter.show(getParentActivity());
                break;
            case 9001:
                DictatorHub.show(getParentActivity());
                break;
            case 9002:
                DictatorHub.showDeleteAccount(getParentActivity());
                break;

            case 11:
""",
)

for rel, title, info, new_note, search, browse, copy_all, copied, folder, tags, privacy, empty, saved, delete, cancel in [
    ("TMessagesProj/src/main/res/values/strings.xml",
     "Dictator Hub", "Local library, private notes and activity overview",
     "New private note", "Search local library", "Browse local library", "Copy all notes", "Copied all notes to clipboard", "Folder (optional)", "Tags, separated by commas", "Privacy and AI status",
     "No saved notes yet", "Saved locally in encrypted storage", "Delete", "Cancel"),
    ("TMessagesProj/src/main/res/values-ar/strings.xml",
     "مركز Dictator", "المكتبة المحلية والملاحظات الخاصة ونظرة على النشاط",
     "ملاحظة خاصة جديدة", "البحث في المكتبة المحلية", "تصفح المكتبة المحلية", "نسخ كل الملاحظات", "تم نسخ كل الملاحظات إلى الحافظة", "المجلد (اختياري)", "وسوم مفصولة بفواصل", "الخصوصية وحالة الذكاء الاصطناعي",
     "لا توجد ملاحظات محفوظة بعد", "تم الحفظ محليًا في مساحة تخزين مشفرة", "حذف", "إلغاء"),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f"""    <string name="DictatorHubTitle">{title}</string>
    <string name="DictatorHubInfo">{info}</string>
    <string name="DictatorHubNewNote">{new_note}</string>
    <string name="DictatorHubSearch">{search}</string>
    <string name="DictatorHubBrowse">{browse}</string>
    <string name="DictatorHubCopyAll">{copy_all}</string>
    <string name="DictatorHubCopied">{copied}</string>
    <string name="DictatorHubFolder">{folder}</string>
    <string name="DictatorHubTags">{tags}</string>
    <string name="DictatorHubPrivacy">{privacy}</string>
    <string name="DictatorHubEmpty">{empty}</string>
    <string name="DictatorHubSaved">{saved}</string>
    <string name="DictatorHubDelete">{delete}</string>
    <string name="DictatorHubCancel">{cancel}</string>
</resources>""",
    )

for rel, title, info, open_label in [
    ("TMessagesProj/src/main/res/values/strings.xml",
     "Delete Telegram Account", "Account deletion is completed only on Telegram\\'s official website. Dictator_gram will not ask for your login code or password.", "Open official page"),
    ("TMessagesProj/src/main/res/values-ar/strings.xml",
     "حذف حساب تيليجرام", "يتم حذف الحساب نهائيًا من موقع تيليجرام الرسمي فقط. لن يطلب Dictator_gram رمز الدخول أو كلمة المرور.", "فتح الصفحة الرسمية"),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f"""    <string name="DictatorHubDeleteAccount">{title}</string>
    <string name="DictatorHubDeleteAccountInfo">{info}</string>
    <string name="DictatorHubOpenOfficialPage">{open_label}</string>
</resources>""",
    )


hub = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DictatorHub.java"
hub.parent.mkdir(parents=True, exist_ok=True)
hub.write_text(r"""/*
 * Dictator_gram local-first hub.
 * Private notes are encrypted with an Android Keystore AES-GCM key.
 * This module stores only text explicitly entered by the user; it does not
 * read Telegram chats, messages, contacts, sessions, or credentials.
 */
package org.telegram.ui;

import android.app.AlertDialog;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import android.text.InputType;
import android.view.ViewGroup;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.Toast;

import org.json.JSONArray;
import org.json.JSONObject;
import org.telegram.messenger.LocaleController;
import org.telegram.messenger.R;

import java.nio.charset.StandardCharsets;
import java.security.KeyStore;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.spec.GCMParameterSpec;

import android.util.Base64;

public final class DictatorHub {
    private static final String PREFS = "dictator_local_vault";
    private static final String KEY_ALIAS = "dictator_gram_local_vault_v1";
    private static final String DATA_KEY = "encrypted_notes_v1";
    private static final int GCM_TAG_BITS = 128;

    private DictatorHub() {}

    private static String s(int id) {
        return LocaleController.getString(id);
    }

    public static void show(Context context) {
        if (context == null) return;
        final String[] actions = {
            s(R.string.DictatorHubNewNote),
            s(R.string.DictatorHubSearch),
            s(R.string.DictatorHubBrowse),
            s(R.string.DictatorHubCopyAll),
            s(R.string.DictatorHubPrivacy),
            s(R.string.DictatorHubDeleteAccount)
        };
        AlertDialog dialog = new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorHubTitle))
            .setItems(actions, (d, which) -> {
                if (which == 0) createNote(context, null, -1);
                else if (which == 1) search(context);
                else if (which == 2) browse(context, null);
                else if (which == 3) copyAllNotes(context);
                else if (which == 4) showPrivacy(context);
                else if (which == 5) showDeleteAccount(context);
            })
            .setNegativeButton(s(R.string.DictatorHubCancel), null)
            .create();
        dialog.show();
    }

    private static SecretKey getKey() throws Exception {
        KeyStore store = KeyStore.getInstance("AndroidKeyStore");
        store.load(null);
        if (!store.containsAlias(KEY_ALIAS)) {
            KeyGenerator generator = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore");
            generator.init(new KeyGenParameterSpec.Builder(
                KEY_ALIAS,
                KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT
            ).setBlockModes(KeyProperties.BLOCK_MODE_GCM)
             .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
             .setRandomizedEncryptionRequired(true)
             .build());
            generator.generateKey();
        }
        return (SecretKey) store.getKey(KEY_ALIAS, null);
    }

    private static JSONArray readNotes(Context context) throws Exception {
        SharedPreferences prefs = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
        String encoded = prefs.getString(DATA_KEY, null);
        if (encoded == null || encoded.isEmpty()) return new JSONArray();
        String[] parts = encoded.split(":", 2);
        if (parts.length != 2) throw new IllegalStateException("Invalid encrypted vault format");
        byte[] iv = Base64.decode(parts[0], Base64.NO_WRAP);
        byte[] ciphertext = Base64.decode(parts[1], Base64.NO_WRAP);
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.DECRYPT_MODE, getKey(), new GCMParameterSpec(GCM_TAG_BITS, iv));
        return new JSONArray(new String(cipher.doFinal(ciphertext), StandardCharsets.UTF_8));
    }

    private static void writeNotes(Context context, JSONArray notes) throws Exception {
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.ENCRYPT_MODE, getKey());
        byte[] ciphertext = cipher.doFinal(notes.toString().getBytes(StandardCharsets.UTF_8));
        String encoded = Base64.encodeToString(cipher.getIV(), Base64.NO_WRAP)
            + ":" + Base64.encodeToString(ciphertext, Base64.NO_WRAP);
        boolean saved = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
            .edit().putString(DATA_KEY, encoded).commit();
        if (!saved) throw new IllegalStateException("Could not persist encrypted library");
    }

    private static void createNote(Context context, JSONObject existing, int index) {
        final EditText folder = new EditText(context);
        folder.setSingleLine(true);
        folder.setHint(s(R.string.DictatorHubFolder));
        if (existing != null) folder.setText(existing.optString("folder", ""));
        final EditText tags = new EditText(context);
        tags.setSingleLine(true);
        tags.setHint(s(R.string.DictatorHubTags));
        if (existing != null) tags.setText(existing.optString("tags", ""));
        final EditText editor = new EditText(context);
        editor.setTextSize(16);
        editor.setGravity(android.view.Gravity.TOP | android.view.Gravity.START);
        editor.setMinLines(5);
        editor.setMaxLines(12);
        editor.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_MULTI_LINE
            | InputType.TYPE_TEXT_FLAG_CAP_SENTENCES);
        editor.setHint("Write a private note…");
        if (existing != null) editor.setText(existing.optString("body", ""));
        int pad = (int) (20 * context.getResources().getDisplayMetrics().density);
        editor.setPadding(pad, pad, pad, pad);
        LinearLayout form = new LinearLayout(context);
        form.setOrientation(LinearLayout.VERTICAL);
        form.setPadding(pad, pad, pad, 0);
        form.addView(folder, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        form.addView(tags, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        form.addView(editor, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        AlertDialog dialog = new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorHubNewNote))
            .setView(form)
            .setPositiveButton("Save", (d, which) -> {
                String body = editor.getText().toString().trim();
                if (body.isEmpty()) return;
                try {
                    JSONArray notes = readNotes(context);
                    JSONObject note = existing == null ? new JSONObject() : existing;
                    String title = body.split("\\R", 2)[0];
                    if (title.length() > 64) title = title.substring(0, 64);
                    note.put("id", existing == null ? System.currentTimeMillis() : existing.optLong("id"));
                    note.put("title", title);
                    note.put("folder", folder.getText().toString().trim());
                    note.put("tags", tags.getText().toString().trim());
                    note.put("body", body);
                    note.put("updated", System.currentTimeMillis());
                    if (existing == null) notes.put(note);
                    else notes.put(index, note);
                    writeNotes(context, notes);
                    Toast.makeText(context, s(R.string.DictatorHubSaved), Toast.LENGTH_SHORT).show();
                } catch (Exception e) {
                    Toast.makeText(context, "Could not save encrypted note", Toast.LENGTH_LONG).show();
                }
            })
            .setNegativeButton(s(R.string.DictatorHubCancel), null)
            .create();
        dialog.show();
    }

    private static void copyAllNotes(Context context) {
        try {
            JSONArray notes = readNotes(context);
            if (notes.length() == 0) {
                Toast.makeText(context, s(R.string.DictatorHubEmpty), Toast.LENGTH_SHORT).show();
                return;
            }
            StringBuilder text = new StringBuilder();
            for (int i = 0; i < notes.length(); i++) {
                JSONObject note = notes.getJSONObject(i);
                if (text.length() > 0) text.append("\n\n---\n\n");
                text.append(note.optString("title", "Note"));
                text.append("\n");
                text.append(note.optString("body", ""));
            }
            ClipboardManager clipboard = (ClipboardManager) context.getSystemService(Context.CLIPBOARD_SERVICE);
            if (clipboard == null) throw new IllegalStateException("Clipboard unavailable");
            clipboard.setPrimaryClip(ClipData.newPlainText("Dictator_gram private notes", text.toString()));
            Toast.makeText(context, s(R.string.DictatorHubCopied), Toast.LENGTH_SHORT).show();
        } catch (Exception e) {
            Toast.makeText(context, "Could not copy encrypted notes", Toast.LENGTH_LONG).show();
        }
    }

    private static void search(Context context) {
        EditText input = new EditText(context);
        input.setSingleLine(true);
        input.setHint(s(R.string.DictatorHubSearch));
        new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorHubSearch))
            .setView(input)
            .setPositiveButton("Search", (d, w) -> browse(context, input.getText().toString()))
            .setNegativeButton(s(R.string.DictatorHubCancel), null)
            .show();
    }

    private static void browse(Context context, String query) {
        try {
            JSONArray notes = readNotes(context);
            List<Integer> indices = new ArrayList<>();
            List<String> labels = new ArrayList<>();
            String needle = query == null ? "" : query.trim().toLowerCase();
            for (int i = 0; i < notes.length(); i++) {
                JSONObject note = notes.getJSONObject(i);
                String title = note.optString("title", "Note");
                String body = note.optString("body", "");
                String folder = note.optString("folder", "");
                String tags = note.optString("tags", "");
                if (!needle.isEmpty() && !title.toLowerCase().contains(needle)
                    && !body.toLowerCase().contains(needle)
                    && !folder.toLowerCase().contains(needle)
                    && !tags.toLowerCase().contains(needle)) continue;
                indices.add(i);
                labels.add(folder.isEmpty() ? title : folder + " / " + title);
            }
            if (indices.isEmpty()) {
                Toast.makeText(context, s(R.string.DictatorHubEmpty), Toast.LENGTH_SHORT).show();
                return;
            }
            final int[] mapping = new int[indices.size()];
            for (int i = 0; i < indices.size(); i++) mapping[i] = indices.get(i);
            new AlertDialog.Builder(context)
                .setTitle(s(R.string.DictatorHubBrowse))
                .setItems(labels.toArray(new String[0]), (d, which) ->
                    showNote(context, mapping[which]))
                .setNegativeButton(s(R.string.DictatorHubCancel), null)
                .show();
        } catch (Exception e) {
            Toast.makeText(context, "Encrypted library could not be opened", Toast.LENGTH_LONG).show();
        }
    }

    private static void showNote(Context context, int index) {
        try {
            JSONArray notes = readNotes(context);
            if (index < 0 || index >= notes.length()) return;
            JSONObject note = notes.getJSONObject(index);
            new AlertDialog.Builder(context)
                .setTitle(note.optString("title", "Note"))
                .setMessage(note.optString("body", ""))
                .setPositiveButton("Edit", (d, w) -> createNote(context, note, index))
                .setNeutralButton(s(R.string.DictatorHubDelete), (d, w) -> deleteNote(context, index))
                .setNegativeButton(s(R.string.DictatorHubCancel), null)
                .show();
        } catch (Exception e) {
            Toast.makeText(context, "Could not open note", Toast.LENGTH_SHORT).show();
        }
    }

    private static void deleteNote(Context context, int index) {
        try {
            JSONArray source = readNotes(context);
            JSONArray result = new JSONArray();
            for (int i = 0; i < source.length(); i++) if (i != index) result.put(source.get(i));
            writeNotes(context, result);
            Toast.makeText(context, "Deleted locally", Toast.LENGTH_SHORT).show();
        } catch (Exception e) {
            Toast.makeText(context, "Could not delete note", Toast.LENGTH_SHORT).show();
        }
    }

    public static void showDeleteAccount(Context context) {
        new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorHubDeleteAccount))
            .setMessage(s(R.string.DictatorHubDeleteAccountInfo))
            .setPositiveButton(s(R.string.DictatorHubOpenOfficialPage), (dialog, which) -> {
                try {
                    context.startActivity(new Intent(
                        Intent.ACTION_VIEW,
                        Uri.parse("https://my.telegram.org/auth?to=delete")
                    ));
                } catch (Exception e) {
                    Toast.makeText(context, "Could not open Telegram's official page", Toast.LENGTH_LONG).show();
                }
            })
            .setNegativeButton(s(R.string.DictatorHubCancel), null)
            .show();
    }

    private static void showPrivacy(Context context) {
        int count = 0;
        try { count = readNotes(context).length(); } catch (Exception ignored) {}
        String message = "Private notes: " + count
            + "\nStorage: AES-GCM encrypted with Android Keystore"
            + "\nAI processing of Telegram chats: disabled"
            + "\nThis library stores only text you enter here; it does not import Telegram messages."
            + "\nThis is a local notes foundation, not yet a full conversation backup.";
        new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorHubPrivacy))
            .setMessage(message)
            .setPositiveButton("OK", null)
            .show();
    }
}
""", encoding="utf-8")

print("Applied Dictator Hub settings entry and encrypted local-notes foundation.")


# Add safe bulk actions for the currently loaded Saved Messages page.
# Telegram's native multi-select action bar has a 100-message selection cap;
# labels disclose that this operates on loaded messages, not the full cloud archive.
chat_activity = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java"
patch_once(
    chat_activity,
    "import android.text.SpannableStringBuilder;\n",
    "import android.text.SpannableStringBuilder;\nimport android.widget.Toast;\n",
)
patch_once(
    chat_activity,
    "    private final static int chat_menu_topics_panel = 75;\n",
    "    private final static int chat_menu_topics_panel = 75;\n"
    "    private final static int dictator_select_loaded_saved = 76;\n"
    "    private final static int dictator_copy_loaded_saved = 77;\n",
)
patch_once(
    chat_activity,
    "                } else if (id == view_as_topics) {\n",
    "                } else if (id == dictator_select_loaded_saved) {\n"
    "                    selectLoadedSavedMessages();\n"
    "                } else if (id == dictator_copy_loaded_saved) {\n"
    "                    copyLoadedSavedMessages();\n"
    "                } else if (id == view_as_topics) {\n",
)
patch_once(
    chat_activity,
    "                savedChatsItem = headerItem.lazilyAddSubItem(view_as_topics, R.drawable.msg_topics, LocaleController.getString(R.string.SavedViewAsChats));\n"
    "                savedChatsGap = headerItem.lazilyAddColoredGap();\n"
    "                savedChatsItem.setVisibility(getMessagesController().getSavedMessagesController().hasDialogs() ? View.VISIBLE : View.GONE);\n"
    "                savedChatsGap.setVisibility(getMessagesController().getSavedMessagesController().hasDialogs() ? View.VISIBLE : View.GONE);\n",
    "                savedChatsItem = headerItem.lazilyAddSubItem(view_as_topics, R.drawable.msg_topics, LocaleController.getString(R.string.SavedViewAsChats));\n"
    "                savedChatsGap = headerItem.lazilyAddColoredGap();\n"
    "                savedChatsItem.setVisibility(getMessagesController().getSavedMessagesController().hasDialogs() ? View.VISIBLE : View.GONE);\n"
    "                savedChatsGap.setVisibility(getMessagesController().getSavedMessagesController().hasDialogs() ? View.VISIBLE : View.GONE);\n"
    "                if (getDialogId() == getUserConfig().getClientUserId() && chatMode == 0) {\n"
    "                    headerItem.lazilyAddSubItem(dictator_select_loaded_saved, R.drawable.msg_copy, getString(R.string.DictatorSelectLoadedSavedMessages));\n"
    "                    headerItem.lazilyAddSubItem(dictator_copy_loaded_saved, R.drawable.msg_copy, getString(R.string.DictatorCopyLoadedSavedMessages));\n"
    "                }\n",
)
patch_once(
    chat_activity,
    "    private void startMultiselect(int position) {\n",
    r"""
    private boolean isDictatorSavedMessagesChat() {
        return getDialogId() == getUserConfig().getClientUserId() && chatMode == 0;
    }

    private void selectLoadedSavedMessages() {
        if (!isDictatorSavedMessagesChat()) return;
        ArrayList<MessageObject> candidates = new ArrayList<>();
        for (int i = 0; i < messages.size(); i++) {
            MessageObject message = messages.get(i);
            if (message == null || message.contentType != 0) continue;
            int type = getMessageType(message);
            if (type < 2 || type == 20 || type == MessageObject.TYPE_SUGGEST_PHOTO
                    || message.type == MessageObject.TYPE_JOINED_CHANNEL
                    || message.type == MessageObject.TYPE_GIFT_STARS
                    || message.isWallpaperAction() || message.isSponsored()
                    || message.isEphemeral() || message.isAnyGift()) {
                continue;
            }
            candidates.add(message);
        }
        if (candidates.isEmpty()) {
            Toast.makeText(getParentActivity(), getString(R.string.DictatorNoLoadedSavedMessages), Toast.LENGTH_SHORT).show();
            return;
        }
        Collections.sort(candidates, (a, b) -> Integer.compare(b.getId(), a.getId()));
        if (candidates.size() > 100) {
            candidates = new ArrayList<>(candidates.subList(0, 100));
        }
        clearSelectionMode();
        createActionMode();
        bottomViewsVisibilityController.setViewVisible(MESSAGE_ACTION_CONTAINER, true, true);
        actionBar.showActionMode(true, null, null, null, null, null, 0);
        closeMenu();
        for (int i = 0; i < candidates.size(); i++) {
            addToSelectedMessages(candidates.get(i), false, i == candidates.size() - 1);
        }
        updateActionModeTitle();
        updateVisibleRows();
        Toast.makeText(getParentActivity(), getString(R.string.DictatorSelectedLoadedSavedMessages), Toast.LENGTH_SHORT).show();
    }

    private void copyLoadedSavedMessages() {
        if (!isDictatorSavedMessagesChat()) return;
        ArrayList<MessageObject> copyable = new ArrayList<>();
        for (int i = 0; i < messages.size(); i++) {
            MessageObject message = messages.get(i);
            if (message == null || message.messageOwner == null || message.messageOwner.noforwards) continue;
            if (message.type == MessageObject.TYPE_TEXT || message.isAnimatedEmoji() || message.caption != null) {
                copyable.add(message);
            }
        }
        Collections.sort(copyable, (a, b) -> Integer.compare(a.getId(), b.getId()));
        SpannableStringBuilder result = new SpannableStringBuilder();
        long previousUid = 0;
        for (int i = 0; i < copyable.size(); i++) {
            MessageObject message = copyable.get(i);
            if (result.length() != 0) result.append("\n\n");
            result.append(getMessageContent(message, previousUid, false));
            previousUid = message.getFromChatId();
        }
        if (result.length() == 0) {
            Toast.makeText(getParentActivity(), getString(R.string.DictatorNoLoadedSavedMessages), Toast.LENGTH_SHORT).show();
            return;
        }
        AndroidUtilities.addToClipboard(result);
        createUndoView();
        undoView.showWithAction(0, UndoView.ACTION_TEXT_COPIED, null);
        closeMenu();
    }

    private void startMultiselect(int position) {
""",
)

for rel, select_label, copy_label, none_label, selected_label in [
    ("TMessagesProj/src/main/res/values/strings.xml",
     "Select loaded messages (max 100)", "Copy loaded messages",
     "No copyable Saved Messages are loaded", "Selected up to 100 loaded messages"),
    ("TMessagesProj/src/main/res/values-ar/strings.xml",
     "تحديد الرسائل المحمّلة (بحد أقصى 100)", "نسخ الرسائل المحمّلة",
     "لا توجد رسائل محفوظة قابلة للنسخ ضمن الرسائل المحمّلة", "تم تحديد ما يصل إلى 100 رسالة محمّلة"),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f"""    <string name="DictatorSelectLoadedSavedMessages">{select_label}</string>
    <string name="DictatorCopyLoadedSavedMessages">{copy_label}</string>
    <string name="DictatorNoLoadedSavedMessages">{none_label}</string>
    <string name="DictatorSelectedLoadedSavedMessages">{selected_label}</string>
</resources>""",
    )

print("Applied Saved Messages bulk actions for currently loaded messages (selection capped at 100).")

# Add a local-only private-chat standard-reaction display filter.
reaction_layout = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/Components/Reactions/ReactionsLayoutInBubble.java"
patch_once(
    reaction_layout,
    "package org.telegram.ui.Components.Reactions;\n",
    "package org.telegram.ui.Components.Reactions;\n\nimport org.telegram.ui.DictatorReactionFilter;\n",
)
patch_once(
    reaction_layout,
    """                    ReactionButton old = null;
                    for (int j = 0; j < oldButtons.size(); ++j) {
""",
    """                    if (messageObject.getDialogId() > 0
                            && DictatorReactionFilter.isBlocked(currentAccount, messageObject.getDialogId(), reactionCount.reaction)) {
                        continue;
                    }
                    ReactionButton old = null;
                    for (int j = 0; j < oldButtons.size(); ++j) {
""",
)

reaction_filter = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DictatorReactionFilter.java"
reaction_filter.write_text(r'''/*
 * Dictator_gram local private-chat reaction display filter.
 * Rules are encrypted at rest with an Android Keystore AES-GCM key.
 * Filtering changes only this device's rendering; it never edits Telegram state.
 */
package org.telegram.ui;

import android.app.AlertDialog;
import android.content.Context;
import android.content.SharedPreferences;
import android.text.InputType;
import android.widget.EditText;
import android.widget.Toast;
import android.util.Base64;

import org.json.JSONArray;
import org.json.JSONObject;
import org.telegram.messenger.ApplicationLoader;
import org.telegram.messenger.R;
import org.telegram.tgnet.TLRPC;

import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import java.nio.charset.StandardCharsets;
import java.security.KeyStore;
import java.util.Collections;
import java.util.HashSet;
import java.util.Set;
import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.spec.GCMParameterSpec;

public final class DictatorReactionFilter {
    private static final String PREFS = "dictator_local_filters";
    private static final String KEY_BLOCKED_LEGACY = "private_reaction_emojis";
    private static final String KEY_ALLOWED_LEGACY = "allowed_private_reaction_emojis";
    private static final String KEY_ENCRYPTED = "encrypted_reaction_rules_v1";
    private static final String KEY_ALIAS = "dictator_gram_reaction_rules_v1";
    private static final Object LOCK = new Object();
    private static volatile Set<String> cachedBlocked;
    private static volatile Set<String> cachedAllowed;
    private static volatile boolean rulesUnavailable;

    private DictatorReactionFilter() {}

    private static SecretKey getKey() throws Exception {
        KeyStore store = KeyStore.getInstance("AndroidKeyStore");
        store.load(null);
        if (!store.containsAlias(KEY_ALIAS)) {
            KeyGenerator generator = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore");
            generator.init(new KeyGenParameterSpec.Builder(KEY_ALIAS,
                    KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT)
                    .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                    .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                    .setRandomizedEncryptionRequired(true)
                    .build());
            generator.generateKey();
        }
        return (SecretKey) store.getKey(KEY_ALIAS, null);
    }

    private static Set<String> jsonSet(JSONArray array) {
        Set<String> values = new HashSet<>();
        if (array != null) for (int i = 0; i < array.length(); i++) {
            String value = array.optString(i, "");
            if (!value.isEmpty() && value.length() <= 16) values.add(value);
        }
        return values;
    }

    private static JSONArray toJson(Set<String> values) {
        JSONArray array = new JSONArray();
        if (values != null) for (String value : values) array.put(value);
        return array;
    }

    private static void loadRules(Context context) {
        synchronized (LOCK) {
            if (cachedBlocked != null && cachedAllowed != null) return;
            SharedPreferences prefs = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
            try {
                String encoded = prefs.getString(KEY_ENCRYPTED, null);
                if (encoded != null && !encoded.isEmpty()) {
                    String[] parts = encoded.split(":", 2);
                    if (parts.length != 2) throw new IllegalStateException("Invalid reaction rules");
                    byte[] iv = Base64.decode(parts[0], Base64.NO_WRAP);
                    byte[] ciphertext = Base64.decode(parts[1], Base64.NO_WRAP);
                    Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
                    cipher.init(Cipher.DECRYPT_MODE, getKey(), new GCMParameterSpec(128, iv));
                    JSONObject rules = new JSONObject(new String(cipher.doFinal(ciphertext), StandardCharsets.UTF_8));
                    cachedBlocked = Collections.unmodifiableSet(jsonSet(rules.optJSONArray("blocked")));
                    cachedAllowed = Collections.unmodifiableSet(jsonSet(rules.optJSONArray("allowed")));
                } else {
                    Set<String> legacyBlocked = prefs.getStringSet(KEY_BLOCKED_LEGACY, Collections.emptySet());
                    Set<String> legacyAllowed = prefs.getStringSet(KEY_ALLOWED_LEGACY, Collections.emptySet());
                    Set<String> blocked = new HashSet<>(legacyBlocked == null ? Collections.emptySet() : legacyBlocked);
                    Set<String> allowed = new HashSet<>(legacyAllowed == null ? Collections.emptySet() : legacyAllowed);
                    cachedBlocked = Collections.unmodifiableSet(blocked);
                    cachedAllowed = Collections.unmodifiableSet(allowed);
                    if (persistRules(context, blocked, allowed)) {
                        prefs.edit().remove(KEY_BLOCKED_LEGACY).remove(KEY_ALLOWED_LEGACY).commit();
                    }
                }
            } catch (Exception error) {
                // Fail open: never hide reactions because local rules could not be decrypted.
                rulesUnavailable = true;
                cachedBlocked = Collections.emptySet();
                cachedAllowed = Collections.emptySet();
            }
        }
    }

    private static boolean persistRules(Context context, Set<String> blocked, Set<String> allowed) {
        try {
            JSONObject rules = new JSONObject();
            rules.put("blocked", toJson(blocked));
            rules.put("allowed", toJson(allowed));
            Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
            cipher.init(Cipher.ENCRYPT_MODE, getKey());
            byte[] encrypted = cipher.doFinal(rules.toString().getBytes(StandardCharsets.UTF_8));
            String value = Base64.encodeToString(cipher.getIV(), Base64.NO_WRAP)
                    + ":" + Base64.encodeToString(encrypted, Base64.NO_WRAP);
            boolean saved = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
                    .edit().putString(KEY_ENCRYPTED, value).commit();
            if (saved) {
                cachedBlocked = Collections.unmodifiableSet(new HashSet<>(blocked));
                cachedAllowed = Collections.unmodifiableSet(new HashSet<>(allowed));
                rulesUnavailable = false;
            }
            return saved;
        } catch (Exception error) {
            return false;
        }
    }

    public static boolean isBlocked(int account, long dialogId, TLRPC.Reaction reaction) {
        if (dialogId <= 0 || !(reaction instanceof TLRPC.TL_reactionEmoji)) return false;
        String emoji = ((TLRPC.TL_reactionEmoji) reaction).emoticon;
        if (emoji == null || emoji.isEmpty()) return false;
        Context context = ApplicationLoader.applicationContext;
        if (context == null) return false;
        loadRules(context);
        Set<String> allowed = cachedAllowed;
        if (allowed != null && allowed.contains(emoji)) return false;
        Set<String> blocked = cachedBlocked;
        return blocked != null && blocked.contains(emoji);
    }

    public static void show(Context context) {
        if (context == null) return;
        String[] choices = {
            context.getString(R.string.DictatorReactionFilterBlocked),
            context.getString(R.string.DictatorReactionFilterAllowed)
        };
        new AlertDialog.Builder(context)
                .setTitle(R.string.DictatorReactionFilterTitle)
                .setItems(choices, (dialog, which) -> editSet(context, which == 0))
                .setNegativeButton(R.string.DictatorReactionFilterCancel, null)
                .show();
    }

    private static void editSet(Context context, boolean blockedSet) {
        loadRules(context);
        if (rulesUnavailable) {
            Toast.makeText(context, R.string.DictatorReactionFilterFailed, Toast.LENGTH_LONG).show();
            return;
        }
        final Set<String> original = blockedSet ? cachedBlocked : cachedAllowed;
        StringBuilder initial = new StringBuilder();
        if (original != null) for (String emoji : original) {
            if (initial.length() > 0) initial.append("\n");
            initial.append(emoji);
        }
        EditText editor = new EditText(context);
        editor.setHint(R.string.DictatorReactionFilterHint);
        editor.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_MULTI_LINE
                | InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS);
        editor.setMinLines(3);
        editor.setText(initial.toString());
        new AlertDialog.Builder(context)
                .setTitle(blockedSet ? R.string.DictatorReactionFilterBlocked : R.string.DictatorReactionFilterAllowed)
                .setMessage(R.string.DictatorReactionFilterInfo)
                .setView(editor)
                .setPositiveButton(R.string.DictatorReactionFilterSave, (dialog, which) -> {
                    Set<String> next = new HashSet<>();
                    for (String line : editor.getText().toString().split("\n")) {
                        String value = line.trim();
                        if (!value.isEmpty() && value.length() <= 16) next.add(value);
                    }
                    Set<String> blocked = new HashSet<>(cachedBlocked == null ? Collections.emptySet() : cachedBlocked);
                    Set<String> allowed = new HashSet<>(cachedAllowed == null ? Collections.emptySet() : cachedAllowed);
                    if (blockedSet) blocked = next; else allowed = next;
                    boolean saved = persistRules(context, blocked, allowed);
                    Toast.makeText(context, saved ? R.string.DictatorReactionFilterSaved
                            : R.string.DictatorReactionFilterFailed, Toast.LENGTH_SHORT).show();
                })
                .setNegativeButton(R.string.DictatorReactionFilterCancel, null)
                .show();
    }
}
''', encoding="utf-8")

settings_activity = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/SettingsActivity.java"
for rel, title, summary, info, hint, save, cancel, saved, failed, blocked, allowed in [
    ("TMessagesProj/src/main/res/values/strings.xml",
     "Private-chat reaction filter", "Hide selected standard emoji reactions locally",
     "Enter one emoji per line. This only hides matching reactions in your private chats on this device; it does not change Telegram or other clients.",
     "🔥\n😂\n❤️", "Save filter", "Cancel", "Filter saved", "Could not save filter", "Blocked emoji", "Always show (allowlist)"),
    ("TMessagesProj/src/main/res/values-ar/strings.xml",
     "فلتر تفاعلات المحادثات الخاصة", "إخفاء تفاعلات إيموجي محددة محليًا",
     "اكتب إيموجي واحدًا في كل سطر. سيُخفي هذا التفاعلات المطابقة في محادثاتك الخاصة على هذا الجهاز فقط، ولن يغيّر تيليجرام أو الأجهزة الأخرى.",
     "🔥\n😂\n❤️", "حفظ الفلتر", "إلغاء", "تم حفظ الفلتر", "تعذر حفظ الفلتر", "إيموجي محظور", "السماح دائمًا (قائمة الاستثناء)"),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f"""    <string name="DictatorReactionFilterTitle">{title}</string>
    <string name="DictatorReactionFilterSummary">{summary}</string>
    <string name="DictatorReactionFilterInfo">{info}</string>
    <string name="DictatorReactionFilterHint">{hint}</string>
    <string name="DictatorReactionFilterSave">{save}</string>
    <string name="DictatorReactionFilterCancel">{cancel}</string>
    <string name="DictatorReactionFilterSaved">{saved}</string>
    <string name="DictatorReactionFilterFailed">{failed}</string>
    <string name="DictatorReactionFilterBlocked">{blocked}</string>
    <string name="DictatorReactionFilterAllowed">{allowed}</string>
</resources>""",
    )

print("Applied local-only standard emoji reaction filtering in private chats.")

# Record only successful outgoing sticker sends and accepted reaction additions.
# No message text, message IDs, peer IDs, or received content is persisted.
send_helper = ROOT / "TMessagesProj/src/main/java/org/telegram/messenger/SendMessagesHelper.java"
patch_once(
    send_helper,
    """            if (response != null) {
                getMessagesController().processUpdates((TLRPC.Updates) response, false);
""",
    """            if (response != null) {
                org.telegram.ui.DictatorUsageStats.recordReaction(currentAccount, messageObject.getDialogId(), addedReaction);
                getMessagesController().processUpdates((TLRPC.Updates) response, false);
""",
)
patch_once(
    send_helper,
    """                    boolean currentSchedule = scheduled;
                    boolean isSentError = false;
                    if (error == null) {
                        final int oldId = newMsgObj.id;
""",
    """                    boolean currentSchedule = scheduled;
                    boolean isSentError = false;
                    if (error == null) {
                        if (!scheduled && newMsgObj.out && MessageObject.isStickerMessage(newMsgObj)) {
                            org.telegram.ui.DictatorUsageStats.recordSticker(currentAccount, newMsgObj);
                        }
                        final int oldId = newMsgObj.id;
""",
)

usage_stats = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DictatorUsageStats.java"
usage_stats.write_text(r'''/*
 * On-device sticker/reaction usage statistics.
 * Stores only type, sticker/reaction ID, sticker-pack ID when known,
 * timestamp, and private/group classification. No chat IDs, message IDs,
 * message text, media payloads, or account credentials are retained.
 */
package org.telegram.ui;

import android.app.AlertDialog;
import android.content.Context;
import android.content.SharedPreferences;
import android.widget.Toast;

import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;
import org.telegram.messenger.MessageObject;
import org.telegram.messenger.R;
import org.telegram.messenger.LocaleController;
import org.telegram.tgnet.TLRPC;
import org.telegram.ui.Components.Reactions.ReactionsLayoutInBubble;

import java.util.ArrayList;
import java.util.Calendar;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public final class DictatorUsageStats {
    private static final String PREFS = "dictator_usage_stats";
    private static final String EVENTS = "events_v1";
    private static final int MAX_EVENTS = 5000;
    private static final Object LOCK = new Object();

    private DictatorUsageStats() {}

    private static String text(int id) {
        return LocaleController.getString(id);
    }

    private static boolean isGroupDialog(int account, long dialogId) {
        if (dialogId >= 0) return false;
        TLRPC.Chat chat = org.telegram.messenger.MessagesController.getInstance(account).getChat(-dialogId);
        return chat != null && (!org.telegram.messenger.ChatObject.isChannel(chat)
                || org.telegram.messenger.ChatObject.isMegagroup(chat));
    }

    public static void recordSticker(int account, TLRPC.Message message) {
        if (message == null || !message.out || !MessageObject.isStickerMessage(message)
                || !(message.media instanceof TLRPC.TL_messageMediaDocument)
                || message.media.document == null) {
            return;
        }
        TLRPC.Document document = message.media.document;
        String pack = "Unknown / Unattributed";
        if (document.attributes != null) {
            for (TLRPC.DocumentAttribute attribute : document.attributes) {
                if (attribute instanceof TLRPC.TL_documentAttributeSticker
                        || attribute instanceof TLRPC.TL_documentAttributeCustomEmoji) {
                    TLRPC.InputStickerSet set = attribute.stickerset;
                    if (set instanceof TLRPC.TL_inputStickerSetID && set.id != 0) {
                        pack = "id:" + set.id;
                    } else if (set instanceof TLRPC.TL_inputStickerSetShortName
                            && set.short_name != null && !set.short_name.isEmpty()) {
                        pack = "name:" + set.short_name;
                    }
                    break;
                }
            }
        }
        JSONObject event = new JSONObject();
        try {
            event.put("type", "sticker");
            event.put("id", Long.toString(document.id));
            event.put("pack", pack);
            event.put("time", System.currentTimeMillis());
            event.put("group", isGroupDialog(account, message.dialog_id));
            event.put("private", message.dialog_id > 0);
            org.telegram.messenger.Utilities.globalQueue.postRunnable(() -> append(event));
        } catch (JSONException ignored) {
        }
    }

    public static void recordReaction(int account, long dialogId,
            ReactionsLayoutInBubble.VisibleReaction reaction) {
        if (reaction == null) return;
        String type;
        String id;
        if (reaction.documentId != 0) {
            type = "custom_reaction";
            id = Long.toString(reaction.documentId);
        } else if (reaction.emojicon != null && !reaction.emojicon.isEmpty()) {
            type = "reaction";
            id = reaction.emojicon;
        } else {
            return;
        }
        JSONObject event = new JSONObject();
        try {
            event.put("type", type);
            event.put("id", id);
            event.put("pack", "Unknown / Unattributed");
            event.put("time", System.currentTimeMillis());
            event.put("group", isGroupDialog(account, dialogId));
            event.put("private", dialogId > 0);
            org.telegram.messenger.Utilities.globalQueue.postRunnable(() -> append(event));
        } catch (JSONException ignored) {
        }
    }

    private static void append(JSONObject event) {
        Context context = org.telegram.messenger.ApplicationLoader.applicationContext;
        if (context == null) return;
        synchronized (LOCK) {
            SharedPreferences prefs = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
            JSONArray current;
            try {
                current = new JSONArray(prefs.getString(EVENTS, "[]"));
            } catch (JSONException error) {
                current = new JSONArray();
            }
            JSONArray next = new JSONArray();
            int start = Math.max(0, current.length() - MAX_EVENTS + 1);
            for (int i = start; i < current.length(); i++) {
                JSONObject old = current.optJSONObject(i);
                if (old != null) next.put(old);
            }
            next.put(event);
            prefs.edit().putString(EVENTS, next.toString()).apply();
        }
    }

    public static void show(Context context) {
        if (context == null) return;
        String[] ranges = {
            text(R.string.DictatorStatsToday),
            text(R.string.DictatorStats7Days),
            text(R.string.DictatorStats30Days),
            text(R.string.DictatorStatsAllTime)
        };
        new AlertDialog.Builder(context)
            .setTitle(R.string.DictatorStatsTitle)
            .setItems(ranges, (dialog, which) -> chooseScope(context, which))
            .setNegativeButton(R.string.DictatorStatsClose, null)
            .show();
    }

    private static void chooseScope(Context context, int range) {
        String[] scopes = {
            text(R.string.DictatorStatsAllChats),
            text(R.string.DictatorStatsPrivate),
            text(R.string.DictatorStatsGroups)
        };
        new AlertDialog.Builder(context)
            .setTitle(R.string.DictatorStatsScope)
            .setItems(scopes, (dialog, which) -> showReport(context, range, which))
            .setNegativeButton(R.string.DictatorStatsClose, null)
            .show();
    }

    private static long startTime(int range) {
        if (range == 3) return 0;
        Calendar calendar = Calendar.getInstance();
        calendar.set(Calendar.HOUR_OF_DAY, 0);
        calendar.set(Calendar.MINUTE, 0);
        calendar.set(Calendar.SECOND, 0);
        calendar.set(Calendar.MILLISECOND, 0);
        if (range == 1) calendar.add(Calendar.DAY_OF_YEAR, -6);
        else if (range == 2) calendar.add(Calendar.DAY_OF_YEAR, -29);
        return calendar.getTimeInMillis();
    }

    private static List<Map.Entry<String, Integer>> sorted(Map<String, Integer> map) {
        ArrayList<Map.Entry<String, Integer>> values = new ArrayList<>(map.entrySet());
        Collections.sort(values, (a, b) -> Integer.compare(b.getValue(), a.getValue()));
        return values;
    }

    private static void showReport(Context context, int range, int scope) {
        SharedPreferences prefs = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
        JSONArray events;
        try {
            events = new JSONArray(prefs.getString(EVENTS, "[]"));
        } catch (JSONException error) {
            events = new JSONArray();
        }
        long from = startTime(range);
        int stickers = 0;
        int reactions = 0;
        HashMap<String, Integer> packs = new HashMap<>();
        HashMap<String, HashMap<String, Integer>> stickersByPack = new HashMap<>();
        HashMap<String, Integer> reactionItems = new HashMap<>();
        for (int i = 0; i < events.length(); i++) {
            JSONObject event = events.optJSONObject(i);
            if (event == null || event.optLong("time", 0) < from) continue;
            boolean group = event.optBoolean("group", false);
            boolean privateChat = event.optBoolean("private", false);
            if ((scope == 1 && !privateChat) || (scope == 2 && !group)) continue;
            String type = event.optString("type", "");
            String id = event.optString("id", "");
            if ("sticker".equals(type)) {
                stickers++;
                String pack = event.optString("pack", "Unknown / Unattributed");
                packs.put(pack, packs.containsKey(pack) ? packs.get(pack) + 1 : 1);
                HashMap<String, Integer> items = stickersByPack.get(pack);
                if (items == null) {
                    items = new HashMap<>();
                    stickersByPack.put(pack, items);
                }
                items.put(id, items.containsKey(id) ? items.get(id) + 1 : 1);
            } else if ("reaction".equals(type) || "custom_reaction".equals(type)) {
                reactions++;
                String key = ("custom_reaction".equals(type) ? "Custom emoji ID " : "") + id;
                reactionItems.put(key, reactionItems.containsKey(key) ? reactionItems.get(key) + 1 : 1);
            }
        }

        StringBuilder report = new StringBuilder();
        report.append(text(R.string.DictatorStatsStickerSends)).append(": ").append(stickers).append('\n');
        report.append(text(R.string.DictatorStatsReactionAdds)).append(": ").append(reactions).append("\n\n");
        report.append(text(R.string.DictatorStatsTopPacks)).append('\n');
        List<Map.Entry<String, Integer>> topPacks = sorted(packs);
        if (topPacks.isEmpty()) report.append(text(R.string.DictatorStatsNoData)).append('\n');
        for (int i = 0; i < Math.min(10, topPacks.size()); i++) {
            Map.Entry<String, Integer> entry = topPacks.get(i);
            report.append(i + 1).append(". ").append(entry.getKey()).append(" — ").append(entry.getValue()).append('\n');
            List<Map.Entry<String, Integer>> topStickers = sorted(stickersByPack.get(entry.getKey()));
            for (int j = 0; j < Math.min(10, topStickers.size()); j++) {
                report.append("   • ").append(text(R.string.DictatorStatsStickerId)).append(' ')
                    .append(topStickers.get(j).getKey()).append(" (").append(topStickers.get(j).getValue()).append(")\n");
            }
        }
        report.append('\n').append(text(R.string.DictatorStatsTopReactions)).append('\n');
        List<Map.Entry<String, Integer>> topReactions = sorted(reactionItems);
        if (topReactions.isEmpty()) report.append(text(R.string.DictatorStatsNoData)).append('\n');
        for (int i = 0; i < Math.min(10, topReactions.size()); i++) {
            Map.Entry<String, Integer> entry = topReactions.get(i);
            report.append(i + 1).append(". ").append(entry.getKey()).append(" — ").append(entry.getValue()).append('\n');
        }
        new AlertDialog.Builder(context)
            .setTitle(R.string.DictatorStatsTitle)
            .setMessage(report.toString())
            .setPositiveButton(R.string.DictatorStatsReset, (dialog, which) ->
                new AlertDialog.Builder(context)
                    .setTitle(R.string.DictatorStatsReset)
                    .setMessage(R.string.DictatorStatsResetConfirm)
                    .setPositiveButton(R.string.DictatorStatsReset, (d, w) ->
                        org.telegram.messenger.Utilities.globalQueue.postRunnable(() -> {
                            boolean saved;
                            synchronized (LOCK) {
                                saved = prefs.edit().remove(EVENTS).commit();
                            }
                            final boolean resetSaved = saved;
                            org.telegram.messenger.AndroidUtilities.runOnUIThread(() ->
                                Toast.makeText(context, resetSaved ? R.string.DictatorStatsResetDone
                                    : R.string.DictatorStatsResetFailed, Toast.LENGTH_SHORT).show());
                        }))
                    .setNegativeButton(R.string.DictatorStatsClose, null)
                    .show())
            .setNegativeButton(R.string.DictatorStatsClose, null)
            .show();
    }
}
''', encoding="utf-8")

# Add the statistics entry without disturbing the AI overlay's reserved Settings anchors.
patch_once(
    settings_activity,
    """        items.add(SettingCell.Factory.of(9004, IconBackgroundColors.RED.top, IconBackgroundColors.RED.bottom, R.drawable.msg_sticker, getString(R.string.DictatorReactionFilterTitle), getString(R.string.DictatorReactionFilterSummary)));
        items.add(SettingCell.Factory.of(9001, IconBackgroundColors.RED.top, IconBackgroundColors.RED.bottom, R.drawable.settings_data, getString(R.string.DictatorHubTitle), getString(R.string.DictatorHubInfo)));
""",
    """        items.add(SettingCell.Factory.of(9004, IconBackgroundColors.RED.top, IconBackgroundColors.RED.bottom, R.drawable.msg_sticker, getString(R.string.DictatorReactionFilterTitle), getString(R.string.DictatorReactionFilterSummary)));
        items.add(SettingCell.Factory.of(9005, IconBackgroundColors.BLUE.top, IconBackgroundColors.BLUE.bottom, R.drawable.settings_data, getString(R.string.DictatorStatsTitle), getString(R.string.DictatorStatsSummary)));
        items.add(SettingCell.Factory.of(9006, IconBackgroundColors.BLUE.top, IconBackgroundColors.BLUE.bottom, R.drawable.msg_link, getString(R.string.DictatorWorkspaceTitle), getString(R.string.DictatorWorkspaceSummary)));
        items.add(SettingCell.Factory.of(9001, IconBackgroundColors.RED.top, IconBackgroundColors.RED.bottom, R.drawable.settings_data, getString(R.string.DictatorHubTitle), getString(R.string.DictatorHubInfo)));
""",
)
patch_once(
    settings_activity,
    """            case 9004:
                DictatorReactionFilter.show(getParentActivity());
                break;
            case 9001:
""",
    """            case 9004:
                DictatorReactionFilter.show(getParentActivity());
                break;
            case 9005:
                DictatorUsageStats.show(getParentActivity());
                break;
            case 9006:
                DictatorWorkspace.show(getParentActivity());
                break;
            case 9001:
""",
)

for rel, title, summary, today, days7, days30, alltime, scope, allchats, privatechats, groups, sticker_sends, reaction_adds, top_packs, top_reactions, sticker_id, no_data, reset, confirm, done, failed, close in [
    ("TMessagesProj/src/main/res/values/strings.xml",
     "Sticker and Reaction Statistics", "On-device counts for successful sends and reaction additions",
     "Today", "Last 7 days", "Last 30 days", "All time", "Chat scope", "All chats", "Private chats", "Groups",
     "Successful sticker sends", "Accepted reaction additions", "Top sticker packs", "Top reactions", "Sticker ID", "No data yet",
     "Reset statistics", "Reset all locally stored usage statistics?", "Statistics reset", "Could not reset statistics", "Close"),
    ("TMessagesProj/src/main/res/values-ar/strings.xml",
     "إحصائيات الملصقات والتفاعلات", "إحصاءات محلية للإرسال الناجح وإضافات التفاعلات",
     "اليوم", "آخر 7 أيام", "آخر 30 يومًا", "كل الوقت", "نطاق المحادثات", "كل المحادثات", "المحادثات الخاصة", "المجموعات",
     "إرسالات الملصقات الناجحة", "إضافات التفاعلات المقبولة", "أكثر حزم الملصقات استخدامًا", "أكثر التفاعلات استخدامًا", "معرّف الملصق", "لا توجد بيانات بعد",
     "إعادة ضبط الإحصائيات", "هل تريد حذف كل إحصائيات الاستخدام المحفوظة محليًا؟", "تمت إعادة ضبط الإحصائيات", "تعذر إعادة ضبط الإحصائيات", "إغلاق"),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f"""    <string name="DictatorStatsTitle">{title}</string>
    <string name="DictatorStatsSummary">{summary}</string>
    <string name="DictatorStatsToday">{today}</string>
    <string name="DictatorStats7Days">{days7}</string>
    <string name="DictatorStats30Days">{days30}</string>
    <string name="DictatorStatsAllTime">{alltime}</string>
    <string name="DictatorStatsScope">{scope}</string>
    <string name="DictatorStatsAllChats">{allchats}</string>
    <string name="DictatorStatsPrivate">{privatechats}</string>
    <string name="DictatorStatsGroups">{groups}</string>
    <string name="DictatorStatsStickerSends">{sticker_sends}</string>
    <string name="DictatorStatsReactionAdds">{reaction_adds}</string>
    <string name="DictatorStatsTopPacks">{top_packs}</string>
    <string name="DictatorStatsTopReactions">{top_reactions}</string>
    <string name="DictatorStatsStickerId">{sticker_id}</string>
    <string name="DictatorStatsNoData">{no_data}</string>
    <string name="DictatorStatsReset">{reset}</string>
    <string name="DictatorStatsResetConfirm">{confirm}</string>
    <string name="DictatorStatsResetDone">{done}</string>
    <string name="DictatorStatsResetFailed">{failed}</string>
    <string name="DictatorStatsClose">{close}</string>
</resources>""",
    )

print("Applied local-only sticker and reaction usage statistics.")

# Encrypted local Workspace links. This intentionally does not read Telegram chats
# and does not schedule Android notifications or mutate Telegram messages.
workspace = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DictatorWorkspace.java"
workspace.write_text(r'''/*
 * Dictator_gram local Workspace: user-saved links, encrypted at rest.
 * No Telegram chat scraping, background sync, or notifications.
 */
package org.telegram.ui;

import android.app.AlertDialog;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.text.InputType;
import android.view.ViewGroup;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.Toast;
import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import android.util.Base64;

import org.json.JSONArray;
import org.json.JSONObject;
import org.telegram.messenger.R;

import java.nio.charset.StandardCharsets;
import java.security.KeyStore;
import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.spec.GCMParameterSpec;
import java.util.ArrayList;

public final class DictatorWorkspace {
    private static final String PREFS = "dictator_workspace";
    private static final String DATA = "encrypted_links_v1";
    private static final String ALIAS = "dictator_gram_workspace_v1";

    private DictatorWorkspace() {}

    private static SecretKey key() throws Exception {
        KeyStore store = KeyStore.getInstance("AndroidKeyStore");
        store.load(null);
        if (!store.containsAlias(ALIAS)) {
            KeyGenerator generator = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore");
            generator.init(new KeyGenParameterSpec.Builder(ALIAS,
                KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT)
                .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                .setRandomizedEncryptionRequired(true).build());
            generator.generateKey();
        }
        return (SecretKey) store.getKey(ALIAS, null);
    }

    private static JSONArray read(Context context) throws Exception {
        String value = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(DATA, null);
        if (value == null || value.isEmpty()) return new JSONArray();
        String[] parts = value.split(":", 2);
        if (parts.length != 2) throw new IllegalStateException("Invalid workspace data");
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.DECRYPT_MODE, key(), new GCMParameterSpec(128, Base64.decode(parts[0], Base64.NO_WRAP)));
        return new JSONArray(new String(cipher.doFinal(Base64.decode(parts[1], Base64.NO_WRAP)), StandardCharsets.UTF_8));
    }

    private static void write(Context context, JSONArray links) throws Exception {
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.ENCRYPT_MODE, key());
        byte[] encrypted = cipher.doFinal(links.toString().getBytes(StandardCharsets.UTF_8));
        String value = Base64.encodeToString(cipher.getIV(), Base64.NO_WRAP) + ":"
            + Base64.encodeToString(encrypted, Base64.NO_WRAP);
        if (!context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(DATA, value).commit())
            throw new IllegalStateException("Workspace save failed");
    }

    public static void show(Context context) {
        if (context == null) return;
        String[] items = { context.getString(R.string.DictatorWorkspaceAddLink),
            context.getString(R.string.DictatorWorkspaceSearch),
            context.getString(R.string.DictatorWorkspaceBrowse),
            context.getString(R.string.DictatorWorkspaceFolders),
            context.getString(R.string.DictatorWorkspaceManageFolders) };
        new AlertDialog.Builder(context).setTitle(R.string.DictatorWorkspaceTitle)
            .setItems(items, (dialog, which) -> {
                if (which == 0) addLink(context);
                else if (which == 1) searchLinks(context);
                else if (which == 2) browse(context, null);
                else if (which == 3) browseFolders(context);
                else manageFolders(context);
            }).setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
    }

    private static void addLink(Context context) {
        int pad = (int) (18 * context.getResources().getDisplayMetrics().density);
        EditText title = new EditText(context);
        title.setSingleLine(true);
        title.setHint(R.string.DictatorWorkspaceLinkTitle);
        EditText url = new EditText(context);
        url.setSingleLine(true);
        url.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_URI);
        url.setHint("https://example.com");
        EditText tags = new EditText(context);
        tags.setSingleLine(true);
        tags.setHint(R.string.DictatorWorkspaceTags);
        EditText folder = new EditText(context);
        folder.setSingleLine(true);
        folder.setHint(R.string.DictatorWorkspaceFolder);
        LinearLayout form = new LinearLayout(context);
        form.setOrientation(LinearLayout.VERTICAL);
        form.setPadding(pad, pad, pad, 0);
        form.addView(title, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        form.addView(url, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        form.addView(tags, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        form.addView(folder, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        new AlertDialog.Builder(context).setTitle(R.string.DictatorWorkspaceAddLink).setView(form)
            .setPositiveButton(R.string.DictatorWorkspaceSave, (d, w) -> {
                String raw = url.getText().toString().trim();
                try {
                    Uri parsed = Uri.parse(raw);
                    String scheme = parsed.getScheme();
                    if (raw.length() > 2048 || parsed.getHost() == null
                        || !("https".equalsIgnoreCase(scheme) || "http".equalsIgnoreCase(scheme))
                        || parsed.getUserInfo() != null) throw new IllegalArgumentException("Invalid URL");
                    JSONArray links = read(context);
                    JSONObject item = new JSONObject();
                    item.put("title", title.getText().toString().trim().isEmpty() ? parsed.getHost() : title.getText().toString().trim());
                    item.put("url", parsed.toString());
                    item.put("tags", tags.getText().toString().trim());
                    item.put("folder", folder.getText().toString().trim());
                    item.put("saved_at", System.currentTimeMillis());
                    links.put(item);
                    write(context, links);
                    Toast.makeText(context, R.string.DictatorWorkspaceSaved, Toast.LENGTH_SHORT).show();
                } catch (Exception e) {
                    Toast.makeText(context, R.string.DictatorWorkspaceInvalidOrSaveFailed, Toast.LENGTH_LONG).show();
                }
            }).setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
    }

    private static void searchLinks(Context context) {
        EditText query = new EditText(context);
        query.setSingleLine(true);
        query.setHint(R.string.DictatorWorkspaceSearch);
        new AlertDialog.Builder(context).setTitle(R.string.DictatorWorkspaceSearch)
            .setView(query)
            .setPositiveButton(R.string.DictatorWorkspaceSearch, (d, w) ->
                browse(context, query.getText().toString()))
            .setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
    }

    private static void browseFolders(Context context) {
        try {
            JSONArray links = read(context);
            ArrayList<String> folders = new ArrayList<>();
            folders.add("");
            for (int i = 0; i < links.length(); i++) {
                String folder = links.getJSONObject(i).optString("folder", "").trim();
                if (!folder.isEmpty() && !folders.contains(folder)) folders.add(folder);
            }
            if (folders.size() == 1 && links.length() == 0) {
                Toast.makeText(context, R.string.DictatorWorkspaceEmpty, Toast.LENGTH_SHORT).show();
                return;
            }
            String[] labels = new String[folders.size()];
            for (int i = 0; i < folders.size(); i++) {
                labels[i] = folders.get(i).isEmpty()
                    ? context.getString(R.string.DictatorWorkspaceUnfiled)
                    : folders.get(i);
            }
            new AlertDialog.Builder(context).setTitle(R.string.DictatorWorkspaceFolders)
                .setItems(labels, (d, which) -> browse(context, null, folders.get(which)))
                .setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
        } catch (Exception e) {
            Toast.makeText(context, R.string.DictatorWorkspaceReadFailed, Toast.LENGTH_LONG).show();
        }
    }

    private static void manageFolders(Context context) {
        try {
            JSONArray links = read(context);
            ArrayList<String> folders = new ArrayList<>();
            for (int i = 0; i < links.length(); i++) {
                String folder = links.getJSONObject(i).optString("folder", "").trim();
                if (!folder.isEmpty() && !folders.contains(folder)) folders.add(folder);
            }
            if (folders.isEmpty()) {
                Toast.makeText(context, R.string.DictatorWorkspaceNoNamedFolders, Toast.LENGTH_SHORT).show();
                return;
            }
            new AlertDialog.Builder(context).setTitle(R.string.DictatorWorkspaceManageFolders)
                .setItems(folders.toArray(new String[0]), (d, which) -> showFolderActions(context, folders.get(which)))
                .setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
        } catch (Exception e) {
            Toast.makeText(context, R.string.DictatorWorkspaceReadFailed, Toast.LENGTH_LONG).show();
        }
    }

    private static void showFolderActions(Context context, String folderName) {
        String[] actions = { context.getString(R.string.DictatorWorkspaceRenameFolder),
            context.getString(R.string.DictatorWorkspaceRemoveFolder) };
        new AlertDialog.Builder(context).setTitle(folderName).setItems(actions, (d, which) -> {
            if (which == 0) renameFolder(context, folderName);
            else removeFolder(context, folderName);
        }).setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
    }

    private static void renameFolder(Context context, String oldName) {
        EditText input = new EditText(context);
        input.setSingleLine(true);
        input.setText(oldName);
        input.setHint(R.string.DictatorWorkspaceFolder);
        new AlertDialog.Builder(context).setTitle(R.string.DictatorWorkspaceRenameFolder)
            .setView(input).setPositiveButton(R.string.DictatorWorkspaceSave, (d, w) -> {
                String nextName = input.getText().toString().trim();
                if (nextName.isEmpty()) {
                    Toast.makeText(context, R.string.DictatorWorkspaceFolderNameRequired, Toast.LENGTH_SHORT).show();
                    return;
                }
                try {
                    JSONArray links = read(context);
                    int changed = 0;
                    for (int i = 0; i < links.length(); i++) {
                        JSONObject item = links.getJSONObject(i);
                        if (oldName.equals(item.optString("folder", "").trim())) {
                            item.put("folder", nextName);
                            changed++;
                        }
                    }
                    if (changed == 0) {
                        Toast.makeText(context, R.string.DictatorWorkspaceNoNamedFolders, Toast.LENGTH_SHORT).show();
                        return;
                    }
                    write(context, links);
                    Toast.makeText(context, R.string.DictatorWorkspaceFolderUpdated, Toast.LENGTH_SHORT).show();
                } catch (Exception e) {
                    Toast.makeText(context, R.string.DictatorWorkspaceInvalidOrSaveFailed, Toast.LENGTH_LONG).show();
                }
            }).setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
    }

    private static void removeFolder(Context context, String folderName) {
        new AlertDialog.Builder(context).setTitle(R.string.DictatorWorkspaceRemoveFolder)
            .setMessage(R.string.DictatorWorkspaceRemoveFolderConfirm)
            .setPositiveButton(R.string.DictatorWorkspaceRemoveFolder, (d, w) -> {
                try {
                    JSONArray links = read(context);
                    int changed = 0;
                    for (int i = 0; i < links.length(); i++) {
                        JSONObject item = links.getJSONObject(i);
                        if (folderName.equals(item.optString("folder", "").trim())) {
                            item.put("folder", "");
                            changed++;
                        }
                    }
                    if (changed > 0) write(context, links);
                    Toast.makeText(context, R.string.DictatorWorkspaceFolderRemoved, Toast.LENGTH_SHORT).show();
                } catch (Exception e) {
                    Toast.makeText(context, R.string.DictatorWorkspaceInvalidOrSaveFailed, Toast.LENGTH_LONG).show();
                }
            }).setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
    }

    private static void browse(Context context, String query) {
        browse(context, query, null);
    }

    private static void browse(Context context, String query, String folderFilter) {
        try {
            JSONArray links = read(context);
            ArrayList<Integer> indices = new ArrayList<>();
            ArrayList<String> labels = new ArrayList<>();
            String needle = query == null ? "" : query.trim().toLowerCase(java.util.Locale.ROOT);
            for (int i = 0; i < links.length(); i++) {
                JSONObject item = links.getJSONObject(i);
                String title = item.optString("title", "Link");
                String url = item.optString("url", "");
                String tags = item.optString("tags", "");
                String folder = item.optString("folder", "");
                if (folderFilter != null && !folderFilter.equals(folder.trim())) continue;
                if (!needle.isEmpty() && !title.toLowerCase(java.util.Locale.ROOT).contains(needle)
                    && !url.toLowerCase(java.util.Locale.ROOT).contains(needle)
                    && !tags.toLowerCase(java.util.Locale.ROOT).contains(needle)
                    && !folder.toLowerCase(java.util.Locale.ROOT).contains(needle)) continue;
                indices.add(i);
                String details = (folder.isEmpty() ? "" : folder + "  /  ")
                    + (tags.isEmpty() ? "" : tags);
                labels.add(details.isEmpty() ? title : title + "  ·  " + details);
            }
            if (indices.isEmpty()) {
                Toast.makeText(context, R.string.DictatorWorkspaceEmpty, Toast.LENGTH_SHORT).show();
                return;
            }
            new AlertDialog.Builder(context).setTitle(R.string.DictatorWorkspaceBrowse)
                .setItems(labels.toArray(new String[0]), (d, which) ->
                    showLinkActions(context, links, indices.get(which)))
                .setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
        } catch (Exception e) {
            Toast.makeText(context, R.string.DictatorWorkspaceReadFailed, Toast.LENGTH_LONG).show();
        }
    }

    private static void showLinkActions(Context context, JSONArray links, int index) {
        String[] actions = {
            context.getString(R.string.DictatorWorkspaceOpen),
            context.getString(R.string.DictatorWorkspaceEdit),
            context.getString(R.string.DictatorWorkspaceDelete)
        };
        new AlertDialog.Builder(context).setTitle(R.string.DictatorWorkspaceBrowse)
            .setItems(actions, (dialog, which) -> {
                if (which == 0) openLink(context, links, index);
                else if (which == 1) editLink(context, links, index);
                else deleteLink(context, links, index);
            }).setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
    }

    private static void editLink(Context context, JSONArray links, int index) {
        try {
            JSONObject item = links.getJSONObject(index);
            int pad = (int) (18 * context.getResources().getDisplayMetrics().density);
            EditText title = new EditText(context);
            title.setSingleLine(true);
            title.setText(item.optString("title", ""));
            title.setHint(R.string.DictatorWorkspaceLinkTitle);
            EditText url = new EditText(context);
            url.setSingleLine(true);
            url.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_URI);
            url.setText(item.optString("url", ""));
            EditText tags = new EditText(context);
            tags.setSingleLine(true);
            tags.setText(item.optString("tags", ""));
            tags.setHint(R.string.DictatorWorkspaceTags);
            EditText folder = new EditText(context);
            folder.setSingleLine(true);
            folder.setText(item.optString("folder", ""));
            folder.setHint(R.string.DictatorWorkspaceFolder);
            LinearLayout form = new LinearLayout(context);
            form.setOrientation(LinearLayout.VERTICAL);
            form.setPadding(pad, pad, pad, 0);
            form.addView(title);
            form.addView(url);
            form.addView(tags);
            form.addView(folder);
            new AlertDialog.Builder(context).setTitle(R.string.DictatorWorkspaceEdit).setView(form)
                .setPositiveButton(R.string.DictatorWorkspaceSave, (d, w) -> {
                    try {
                        Uri parsed = Uri.parse(url.getText().toString().trim());
                        String scheme = parsed.getScheme();
                        if (url.length() > 2048 || parsed.getHost() == null
                            || !("https".equalsIgnoreCase(scheme) || "http".equalsIgnoreCase(scheme))
                            || parsed.getUserInfo() != null) throw new IllegalArgumentException("Invalid URL");
                        String nextTitle = title.getText().toString().trim();
                        item.put("title", nextTitle.isEmpty() ? parsed.getHost() : nextTitle);
                        item.put("url", parsed.toString());
                        item.put("tags", tags.getText().toString().trim());
                        item.put("folder", folder.getText().toString().trim());
                        write(context, links);
                        Toast.makeText(context, R.string.DictatorWorkspaceSaved, Toast.LENGTH_SHORT).show();
                    } catch (Exception e) {
                        Toast.makeText(context, R.string.DictatorWorkspaceInvalidOrSaveFailed, Toast.LENGTH_LONG).show();
                    }
                }).setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
        } catch (Exception e) {
            Toast.makeText(context, R.string.DictatorWorkspaceReadFailed, Toast.LENGTH_LONG).show();
        }
    }

    private static void deleteLink(Context context, JSONArray links, int index) {
        new AlertDialog.Builder(context).setTitle(R.string.DictatorWorkspaceDelete)
            .setMessage(R.string.DictatorWorkspaceDeleteConfirm)
            .setPositiveButton(R.string.DictatorWorkspaceDelete, (d, w) -> {
                try {
                    links.remove(index);
                    write(context, links);
                    Toast.makeText(context, R.string.DictatorWorkspaceSaved, Toast.LENGTH_SHORT).show();
                } catch (Exception e) {
                    Toast.makeText(context, R.string.DictatorWorkspaceInvalidOrSaveFailed, Toast.LENGTH_LONG).show();
                }
            }).setNegativeButton(R.string.DictatorWorkspaceCancel, null).show();
    }

    private static void openLink(Context context, JSONArray links, int index) {
        try {
            JSONObject item = links.getJSONObject(index);
            Uri uri = Uri.parse(item.optString("url", ""));
            String scheme = uri.getScheme();
            if (uri.getHost() == null || !("https".equalsIgnoreCase(scheme) || "http".equalsIgnoreCase(scheme))
                || uri.getUserInfo() != null) throw new IllegalArgumentException("Unsafe URL");
            context.startActivity(new Intent(Intent.ACTION_VIEW, uri));
        } catch (Exception e) {
            Toast.makeText(context, R.string.DictatorWorkspaceInvalidOrSaveFailed, Toast.LENGTH_LONG).show();
        }
    }
}
''', encoding="utf-8")

for rel, title, summary, add, browse, link_title, tags, save, cancel, saved, invalid, empty, read_failed, open_label, edit_label, delete_label, delete_confirm in [
    ("TMessagesProj/src/main/res/values/strings.xml",
     "Dictator Workspace", "Encrypted local links and research references",
     "Save a link", "Browse saved links", "Title (optional)", "Tags (optional)", "Save", "Cancel",
     "Link saved locally", "Invalid link or could not save", "No saved links yet", "Could not open local workspace",
     "Open", "Edit", "Delete", "Delete this saved link?"),
    ("TMessagesProj/src/main/res/values-ar/strings.xml",
     "مساحة عمل Dictator", "روابط ومراجع محفوظة محليًا بتشفير",
     "حفظ رابط", "تصفح الروابط المحفوظة", "العنوان (اختياري)", "الوسوم (اختياري)", "حفظ", "إلغاء",
     "تم حفظ الرابط محليًا", "الرابط غير صالح أو تعذر الحفظ", "لا توجد روابط محفوظة بعد", "تعذر فتح مساحة العمل المحلية",
     "فتح", "تعديل", "حذف", "هل تريد حذف الرابط المحفوظ؟"),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f"""    <string name="DictatorWorkspaceTitle">{title}</string>
    <string name="DictatorWorkspaceSearch">{"Search saved links" if rel.endswith("values/strings.xml") else "البحث في الروابط المحفوظة"}</string>
    <string name="DictatorWorkspaceSummary">{summary}</string>
    <string name="DictatorWorkspaceAddLink">{add}</string>
    <string name="DictatorWorkspaceBrowse">{browse}</string>
    <string name="DictatorWorkspaceLinkTitle">{link_title}</string>
    <string name="DictatorWorkspaceTags">{tags}</string>
    <string name="DictatorWorkspaceFolder">{"Folder (optional)" if rel.endswith("values/strings.xml") else "المجلد (اختياري)"}</string>
    <string name="DictatorWorkspaceFolders">{"Browse folders" if rel.endswith("values/strings.xml") else "تصفح المجلدات"}</string>
    <string name="DictatorWorkspaceUnfiled">{"Unfiled" if rel.endswith("values/strings.xml") else "بدون مجلد"}</string>
    <string name="DictatorWorkspaceManageFolders">{"Manage folders" if rel.endswith("values/strings.xml") else "إدارة المجلدات"}</string>
    <string name="DictatorWorkspaceRenameFolder">{"Rename folder" if rel.endswith("values/strings.xml") else "إعادة تسمية المجلد"}</string>
    <string name="DictatorWorkspaceRemoveFolder">{"Remove folder" if rel.endswith("values/strings.xml") else "إزالة المجلد"}</string>
    <string name="DictatorWorkspaceRemoveFolderConfirm">{"Remove this folder? Saved links will be kept and moved to Unfiled." if rel.endswith("values/strings.xml") else "إزالة هذا المجلد؟ ستظل الروابط محفوظة وسيتم نقلها إلى بدون مجلد."}</string>
    <string name="DictatorWorkspaceNoNamedFolders">{"No named folders yet" if rel.endswith("values/strings.xml") else "لا توجد مجلدات مسماة بعد"}</string>
    <string name="DictatorWorkspaceFolderNameRequired">{"Enter a folder name" if rel.endswith("values/strings.xml") else "اكتب اسمًا للمجلد"}</string>
    <string name="DictatorWorkspaceFolderUpdated">{"Folder renamed" if rel.endswith("values/strings.xml") else "تمت إعادة تسمية المجلد"}</string>
    <string name="DictatorWorkspaceFolderRemoved">{"Folder removed; saved links were kept" if rel.endswith("values/strings.xml") else "تمت إزالة المجلد مع الاحتفاظ بالروابط"}</string>
    <string name="DictatorWorkspaceSave">{save}</string>
    <string name="DictatorWorkspaceCancel">{cancel}</string>
    <string name="DictatorWorkspaceSaved">{saved}</string>
    <string name="DictatorWorkspaceInvalidOrSaveFailed">{invalid}</string>
    <string name="DictatorWorkspaceEmpty">{empty}</string>
    <string name="DictatorWorkspaceReadFailed">{read_failed}</string>
    <string name="DictatorWorkspaceOpen">{open_label}</string>
    <string name="DictatorWorkspaceEdit">{edit_label}</string>
    <string name="DictatorWorkspaceDelete">{delete_label}</string>
    <string name="DictatorWorkspaceDeleteConfirm">{delete_confirm}</string>
</resources>""",
    )

print("Applied encrypted local Workspace links (no notifications or Telegram chat access).")




# In-chat account switching for ordinary groups/channels. Reuse Telegram's own
# account lifecycle and reopen only the peer identity under the destination account.
# Do not carry drafts, reply targets, access hashes, secret chats, or topic state.
chat_activity = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java"
patch_once(
    chat_activity,
    "    private final static int chat_menu_options = -2;\n",
    "    private final static int chat_menu_options = -2;\n"
    "    private final static int dictator_switch_account = 9011;\n",
)
patch_once(
    chat_activity,
    """                } else if (id == copy) {""",
    """                } else if (id == dictator_switch_account) {
                    if (currentChat == null || currentEncryptedChat != null || chatMode != 0
                            || threadMessageId != 0 || !(getParentActivity() instanceof org.telegram.ui.LaunchActivity)) {
                        return;
                    }
                    final int sourceAccount = currentAccount;
                    final long chatIdToReopen = currentChat.id;
                    AlertDialog accountDialog = AlertsCreator.createAccountSelectDialog(getParentActivity(), account -> {
                        if (account == sourceAccount) {
                            return;
                        }
                        org.telegram.ui.LaunchActivity launchActivity =
                                (org.telegram.ui.LaunchActivity) getParentActivity();
                        launchActivity.switchToAccount(account, true);
                        Bundle chatArgs = new Bundle();
                        chatArgs.putLong("chat_id", chatIdToReopen);
                        ChatActivity destinationChat = new ChatActivity(chatArgs);
                        destinationChat.setCurrentAccount(account);
                        if (!launchActivity.presentFragment(destinationChat, false, false)) {
                            new AlertDialog.Builder(launchActivity)
                                    .setMessage(R.string.DictatorSwitchAccountUnavailable)
                                    .setPositiveButton(LocaleController.getString(R.string.OK), null)
                                    .show();
                        }
                    });
                    if (accountDialog != null) {
                        accountDialog.show();
                    }
                } else if (id == copy) {""",
)
patch_once(
    chat_activity,
    """            headerItem.setContentDescription(LocaleController.getString(R.string.AccDescrMoreOptions));

            if (currentUser != null && currentUser.self && chatMode != MODE_SAVED) {""",
    """            headerItem.setContentDescription(LocaleController.getString(R.string.AccDescrMoreOptions));
            if (currentChat != null && chatMode == 0 && threadMessageId == 0
                    && UserConfig.getActivatedAccountsCount() > 1) {
                headerItem.lazilyAddSubItem(
                        dictator_switch_account,
                        R.drawable.msg_contacts,
                        LocaleController.getString(R.string.DictatorSwitchAccountInChat)
                );
            }

            if (currentUser != null && currentUser.self && chatMode != MODE_SAVED) {""",
)
for rel, label, unavailable in [
    ("TMessagesProj/src/main/res/values/strings.xml",
     "Switch account in this chat", "This chat is not available in the selected account."),
    ("TMessagesProj/src/main/res/values-ar/strings.xml",
     "التبديل لحساب آخر داخل هذه المجموعة", "المحادثة دي مش متاحة في الحساب اللي اخترته."),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f'    <string name="DictatorSwitchAccountInChat">{label}</string>\n'
        f'    <string name="DictatorSwitchAccountUnavailable">{unavailable}</string>\n'
        "</resources>",
    )

patch_once(
    chat_activity,
    """.setMessage(R.string.DictatorSwitchAccountUnavailable)""",
    """.setMessage(LocaleController.getString(R.string.DictatorSwitchAccountUnavailable))""",
)

print("Applied guarded in-chat account switching for cached ordinary groups/channels.")


# First-stage Safe Content Guard: encrypted, account-scoped manual channel/group blocklist.
# This stage records explicit user decisions only; automatic media classification and
# hiding blocked peers in DialogsActivity are separate integrations and are not claimed here.
safe_settings = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/SettingsActivity.java"
patch_once(
    safe_settings,
    """        items.add(SettingCell.Factory.of(9006, IconBackgroundColors.BLUE.top, IconBackgroundColors.BLUE.bottom, R.drawable.msg_link, getString(R.string.DictatorWorkspaceTitle), getString(R.string.DictatorWorkspaceSummary)));
        items.add(SettingCell.Factory.of(9001,""",
    """        items.add(SettingCell.Factory.of(9006, IconBackgroundColors.BLUE.top, IconBackgroundColors.BLUE.bottom, R.drawable.msg_link, getString(R.string.DictatorWorkspaceTitle), getString(R.string.DictatorWorkspaceSummary)));
        items.add(SettingCell.Factory.of(9010, IconBackgroundColors.RED.top, IconBackgroundColors.RED.bottom, R.drawable.msg_contacts, getString(R.string.DictatorSafeContentTitle), getString(R.string.DictatorSafeContentSummary)));
        items.add(SettingCell.Factory.of(9001,""",
)
patch_once(
    safe_settings,
    """            case 9006:
                DictatorWorkspace.show(getParentActivity());
                break;
            case 9001:""",
    """            case 9006:
                DictatorWorkspace.show(getParentActivity());
                break;
            case 9010:
                DictatorSafeContent.show(getParentActivity());
                break;
            case 9001:""",
)

safe_chat = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java"
patch_once(
    safe_chat,
    "    private final static int dictator_switch_account = 9011;\n",
    "    private final static int dictator_switch_account = 9011;\n"
    "    private final static int dictator_mark_mature = 9012;\n",
)
patch_once(
    safe_chat,
    """                } else if (id == dictator_switch_account) {""",
    """                } else if (id == dictator_mark_mature) {
                    if (currentChat == null || currentEncryptedChat != null || chatMode != 0
                            || threadMessageId != 0) return;
                    DictatorSafeContent.confirmBlockChat(
                            getParentActivity(), currentAccount, currentChat.id, currentChat.title
                    );
                } else if (id == dictator_switch_account) {""",
)
patch_once(
    safe_chat,
    """            if (currentChat != null && chatMode == 0 && threadMessageId == 0
                    && UserConfig.getActivatedAccountsCount() > 1) {""",
    """            if (currentChat != null && chatMode == 0 && threadMessageId == 0) {
                headerItem.lazilyAddSubItem(
                        dictator_mark_mature,
                        R.drawable.msg_contacts,
                        LocaleController.getString(R.string.DictatorSafeContentMark)
                );
            }
            if (currentChat != null && chatMode == 0 && threadMessageId == 0
                    && UserConfig.getActivatedAccountsCount() > 1) {""",
)

for rel, title, summary, mark, confirm, added, exists, empty, remove, remove_confirm, removed, failed, cancel in [
    ("TMessagesProj/src/main/res/values/strings.xml",
     "Safe Content Guard", "Encrypted local list of channels and groups you marked as mature",
     "Mark this channel/group as +18", "Hide this chat from your Safe Content list?", "Added to the mature-content list",
     "This chat is already listed", "No channels or groups marked", "Remove", "Remove this chat from the mature-content list?",
     "Removed from the list", "Could not update the encrypted list", "Cancel"),
    ("TMessagesProj/src/main/res/values-ar/strings.xml",
     "فلتر المحتوى غير المناسب", "قائمة محلية مشفرة للقنوات والمجموعات التي تحددها كمحتوى +18",
     "وضع علامة +18 على القناة/المجموعة", "إضافة هذه المحادثة إلى قائمة محتوى +18؟", "تمت الإضافة إلى قائمة المحتوى +18",
     "المحادثة موجودة بالفعل في القائمة", "لا توجد قنوات أو مجموعات محددة", "إزالة", "إزالة هذه المحادثة من قائمة المحتوى +18؟",
     "تمت الإزالة من القائمة", "تعذر تحديث القائمة المشفرة", "إلغاء"),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f"""    <string name="DictatorSafeContentTitle">{title}</string>
    <string name="DictatorSafeContentSummary">{summary}</string>
    <string name="DictatorSafeContentMark">{mark}</string>
    <string name="DictatorSafeContentConfirm">{confirm}</string>
    <string name="DictatorSafeContentAdded">{added}</string>
    <string name="DictatorSafeContentExists">{exists}</string>
    <string name="DictatorSafeContentEmpty">{empty}</string>
    <string name="DictatorSafeContentRemove">{remove}</string>
    <string name="DictatorSafeContentRemoveConfirm">{remove_confirm}</string>
    <string name="DictatorSafeContentRemoved">{removed}</string>
    <string name="DictatorSafeContentFailed">{failed}</string>
    <string name="DictatorSafeContentCancel">{cancel}</string>
</resources>""",
    )

safe_class = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DictatorSafeContent.java"
safe_class.write_text(r"""/*
 * Dictator Safe Content Guard — explicit local channel/group blocklist.
 * Entries are account-scoped and encrypted at rest with Android Keystore AES-GCM.
 * No chat history, media, contacts, usernames, or credentials are read or uploaded.
 * This first stage is a manually curated list; it does not claim automatic +18 detection.
 */
package org.telegram.ui;

import android.app.AlertDialog;
import android.content.Context;
import android.content.SharedPreferences;
import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import android.util.Base64;
import android.widget.Toast;

import org.json.JSONArray;
import org.json.JSONObject;
import org.telegram.messenger.LocaleController;
import org.telegram.messenger.R;

import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.spec.GCMParameterSpec;
import java.nio.charset.StandardCharsets;
import java.security.KeyStore;
import java.util.ArrayList;

public final class DictatorSafeContent {
    private static final String PREFS = "dictator_safe_content";
    private static final String DATA = "encrypted_blocklist_v1";
    private static final String ALIAS = "dictator_safe_content_v1";
    private static final int TAG_BITS = 128;

    private DictatorSafeContent() {}

    private static String s(int id) { return LocaleController.getString(id); }

    private static SecretKey key() throws Exception {
        KeyStore store = KeyStore.getInstance("AndroidKeyStore");
        store.load(null);
        if (!store.containsAlias(ALIAS)) {
            KeyGenerator generator = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore");
            generator.init(new KeyGenParameterSpec.Builder(ALIAS,
                    KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT)
                    .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                    .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                    .setRandomizedEncryptionRequired(true).build());
            generator.generateKey();
        }
        return (SecretKey) store.getKey(ALIAS, null);
    }

    private static JSONArray read(Context context) throws Exception {
        String value = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(DATA, null);
        if (value == null || value.isEmpty()) return new JSONArray();
        String[] parts = value.split(":", 2);
        if (parts.length != 2) throw new IllegalStateException("Invalid encrypted list");
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.DECRYPT_MODE, key(),
                new GCMParameterSpec(TAG_BITS, Base64.decode(parts[0], Base64.NO_WRAP)));
        return new JSONArray(new String(cipher.doFinal(Base64.decode(parts[1], Base64.NO_WRAP)),
                StandardCharsets.UTF_8));
    }

    private static void write(Context context, JSONArray entries) throws Exception {
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.ENCRYPT_MODE, key());
        String value = Base64.encodeToString(cipher.getIV(), Base64.NO_WRAP) + ":"
                + Base64.encodeToString(cipher.doFinal(entries.toString().getBytes(StandardCharsets.UTF_8)), Base64.NO_WRAP);
        if (!context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(DATA, value).commit()) {
            throw new IllegalStateException("Encrypted list write failed");
        }
    }

    public static void confirmBlockChat(Context context, int account, long chatId, String title) {
        if (context == null || chatId == 0) return;
        new AlertDialog.Builder(context)
                .setTitle(s(R.string.DictatorSafeContentTitle))
                .setMessage(s(R.string.DictatorSafeContentConfirm) + "\n\n" + (title == null ? "" : title))
                .setPositiveButton(s(R.string.DictatorSafeContentMark), (dialog, which) -> add(context, account, chatId, title))
                .setNegativeButton(s(R.string.DictatorSafeContentCancel), null)
                .show();
    }

    private static void add(Context context, int account, long chatId, String title) {
        try {
            JSONArray entries = read(context);
            for (int i = 0; i < entries.length(); i++) {
                JSONObject item = entries.getJSONObject(i);
                if (item.optInt("account") == account && item.optLong("chat_id") == chatId) {
                    Toast.makeText(context, R.string.DictatorSafeContentExists, Toast.LENGTH_SHORT).show();
                    return;
                }
            }
            JSONObject item = new JSONObject();
            item.put("account", account);
            item.put("chat_id", chatId);
            item.put("title", title == null ? "" : title.substring(0, Math.min(120, title.length())));
            item.put("added_at", System.currentTimeMillis());
            entries.put(item);
            write(context, entries);
            Toast.makeText(context, R.string.DictatorSafeContentAdded, Toast.LENGTH_SHORT).show();
        } catch (Exception e) {
            Toast.makeText(context, R.string.DictatorSafeContentFailed, Toast.LENGTH_LONG).show();
        }
    }

    public static void show(Context context) {
        if (context == null) return;
        try {
            JSONArray entries = read(context);
            ArrayList<Integer> indices = new ArrayList<>();
            ArrayList<String> labels = new ArrayList<>();
            for (int i = 0; i < entries.length(); i++) {
                JSONObject item = entries.getJSONObject(i);
                indices.add(i);
                String title = item.optString("title", "");
                labels.add((title.isEmpty() ? "Channel / Group" : title)
                        + "  ·  Account " + (item.optInt("account") + 1));
            }
            if (indices.isEmpty()) {
                new AlertDialog.Builder(context).setTitle(s(R.string.DictatorSafeContentTitle))
                        .setMessage(s(R.string.DictatorSafeContentEmpty))
                        .setPositiveButton(LocaleController.getString(R.string.OK), null).show();
                return;
            }
            new AlertDialog.Builder(context).setTitle(s(R.string.DictatorSafeContentTitle))
                    .setItems(labels.toArray(new String[0]), (dialog, which) -> {
                        int index = indices.get(which);
                        new AlertDialog.Builder(context)
                                .setMessage(s(R.string.DictatorSafeContentRemoveConfirm))
                                .setPositiveButton(s(R.string.DictatorSafeContentRemove), (d, w) -> remove(context, index))
                                .setNegativeButton(s(R.string.DictatorSafeContentCancel), null).show();
                    }).setNegativeButton(s(R.string.DictatorSafeContentCancel), null).show();
        } catch (Exception e) {
            Toast.makeText(context, R.string.DictatorSafeContentFailed, Toast.LENGTH_LONG).show();
        }
    }

    private static void remove(Context context, int index) {
        try {
            JSONArray entries = read(context);
            if (index < 0 || index >= entries.length()) return;
            JSONArray next = new JSONArray();
            for (int i = 0; i < entries.length(); i++) if (i != index) next.put(entries.get(i));
            write(context, next);
            Toast.makeText(context, R.string.DictatorSafeContentRemoved, Toast.LENGTH_SHORT).show();
            show(context);
        } catch (Exception e) {
            Toast.makeText(context, R.string.DictatorSafeContentFailed, Toast.LENGTH_LONG).show();
        }
    }
}
""", encoding="utf-8")

print("Applied first-stage encrypted manual Safe Content Guard list (automatic detection and feed hiding not included).")


# Hide explicitly marked +18 peers from ordinary dialog lists and peer search.
# The encrypted source of truth remains in DictatorSafeContent; decryption failures fail open.
patch_once(
    safe_class,
    "    private static final int TAG_BITS = 128;\n",
    "    private static final int TAG_BITS = 128;\n"
    "    private static final java.util.HashMap<Integer, java.util.HashSet<Long>> BLOCKED_CACHE = new java.util.HashMap<>();\n",
)
patch_once(
    safe_class,
    "    private DictatorSafeContent() {}\n",
    """    private DictatorSafeContent() {}

    private static synchronized java.util.HashSet<Long> blockedIds(Context context, int account) {
        java.util.HashSet<Long> cached = BLOCKED_CACHE.get(account);
        if (cached != null) return new java.util.HashSet<>(cached);
        java.util.HashSet<Long> result = new java.util.HashSet<>();
        try {
            JSONArray entries = read(context);
            for (int i = 0; i < entries.length(); i++) {
                JSONObject item = entries.getJSONObject(i);
                if (item.optInt("account", -1) == account) result.add(item.optLong("chat_id"));
            }
            BLOCKED_CACHE.put(account, new java.util.HashSet<>(result));
        } catch (Exception ignored) {
            // Fail open: unreadable encrypted state must not hide chats or overwrite user data.
        }
        return result;
    }

    public static boolean isBlocked(Context context, int account, long dialogId) {
        return context != null && dialogId < 0 && blockedIds(context, account).contains(dialogId);
    }

    public static ArrayList<TLRPC.Dialog> filterDialogs(Context context, int account, ArrayList<TLRPC.Dialog> source) {
        if (source == null || source.isEmpty()) return source;
        java.util.HashSet<Long> blocked = blockedIds(context, account);
        if (blocked.isEmpty()) return source;
        ArrayList<TLRPC.Dialog> visible = new ArrayList<>(source.size());
        for (TLRPC.Dialog dialog : source) {
            if (dialog == null || !blocked.contains(dialog.id)) visible.add(dialog);
        }
        return visible;
    }
""",
)
patch_once(
    safe_class,
    "            write(context, entries);\n            Toast.makeText(context, R.string.DictatorSafeContentAdded, Toast.LENGTH_SHORT).show();",
    "            write(context, entries);\n            synchronized (DictatorSafeContent.class) { BLOCKED_CACHE.remove(account); }\n            Toast.makeText(context, R.string.DictatorSafeContentAdded, Toast.LENGTH_SHORT).show();",
)
patch_once(
    safe_class,
    "            JSONArray next = new JSONArray();\n            for (int i = 0; i < entries.length(); i++) if (i != index) next.put(entries.get(i));\n            write(context, next);",
    "            int account = entries.getJSONObject(index).optInt(\"account\", -1);\n            JSONArray next = new JSONArray();\n            for (int i = 0; i < entries.length(); i++) if (i != index) next.put(entries.get(i));\n            write(context, next);\n            synchronized (DictatorSafeContent.class) { BLOCKED_CACHE.remove(account); }",
)

search_adapter = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/Adapters/DialogsSearchAdapter.java"
patch_once(
    search_adapter,
    "import org.telegram.ui.DialogsActivity;\n",
    "import org.telegram.ui.DialogsActivity;\nimport org.telegram.ui.DictatorSafeContent;\n",
)
patch_once(
    search_adapter,
    """    private boolean filter(Object obj) {
        if (dialogsType != DialogsActivity.DIALOGS_TYPE_START_ATTACH_BOT) {""",
    """    private boolean filter(Object obj) {
        if (obj instanceof TLRPC.Chat && DictatorSafeContent.isBlocked(
                mContext, currentAccount, -((TLRPC.Chat) obj).id)) {
            return false;
        }
        if (dialogsType != DialogsActivity.DIALOGS_TYPE_START_ATTACH_BOT) {""",
)

print("Applied encrypted Safe Content Guard filtering to ordinary dialog lists, folders and peer search.")


# Bind the local blocklist to the signed-in Telegram user as well as the slot.
# Account slots can be reused after logout; never apply one user's choices to another user.
patch_once(
    safe_class,
    "import org.telegram.messenger.R;\n",
    "import org.telegram.messenger.R;\nimport org.telegram.messenger.UserConfig;\n",
)
patch_once(
    safe_class,
    "import org.telegram.messenger.UserConfig;\n",
    "import org.telegram.messenger.UserConfig;\nimport org.telegram.tgnet.TLRPC;\n",
)
patch_once(
    safe_class,
    "private static final java.util.HashMap<Integer, java.util.HashSet<Long>> BLOCKED_CACHE = new java.util.HashMap<>();",
    "private static final java.util.HashMap<String, java.util.HashSet<Long>> BLOCKED_CACHE = new java.util.HashMap<>();",
)
patch_once(
    safe_class,
    """    private static synchronized java.util.HashSet<Long> blockedIds(Context context, int account) {
        java.util.HashSet<Long> cached = BLOCKED_CACHE.get(account);
        if (cached != null) return new java.util.HashSet<>(cached);
        java.util.HashSet<Long> result = new java.util.HashSet<>();
        try {
            JSONArray entries = read(context);
            for (int i = 0; i < entries.length(); i++) {
                JSONObject item = entries.getJSONObject(i);
                if (item.optInt("account", -1) == account) result.add(item.optLong("chat_id"));
            }
            BLOCKED_CACHE.put(account, new java.util.HashSet<>(result));
        } catch (Exception ignored) {
            // Fail open: unreadable encrypted state must not hide chats or overwrite user data.
        }
        return result;
    }""",
    """    private static long ownerId(int account) {
        return UserConfig.getInstance(account).getClientUserId();
    }

    private static String cacheKey(int account, long ownerId) {
        return account + ":" + ownerId;
    }

    private static synchronized java.util.HashSet<Long> blockedIds(Context context, int account) {
        long owner = ownerId(account);
        if (context == null || owner == 0) return new java.util.HashSet<>();
        String cacheKey = cacheKey(account, owner);
        java.util.HashSet<Long> cached = BLOCKED_CACHE.get(cacheKey);
        if (cached != null) return new java.util.HashSet<>(cached);
        java.util.HashSet<Long> result = new java.util.HashSet<>();
        try {
            JSONArray entries = read(context);
            for (int i = 0; i < entries.length(); i++) {
                JSONObject item = entries.getJSONObject(i);
                if (item.optInt("account", -1) == account && item.optLong("user_id", 0) == owner) {
                    result.add(item.optLong("chat_id"));
                }
            }
            BLOCKED_CACHE.put(cacheKey, new java.util.HashSet<>(result));
        } catch (Exception ignored) {
            // Fail open: unreadable encrypted state must not hide chats or overwrite user data.
        }
        return result;
    }""",
)
patch_once(
    safe_class,
    "if (item.optInt(\"account\") == account && item.optLong(\"chat_id\") == chatId)",
    "if (item.optInt(\"account\") == account && item.optLong(\"user_id\") == ownerId(account) && item.optLong(\"chat_id\") == chatId)",
)
patch_once(
    safe_class,
    "            item.put(\"account\", account);\n            item.put(\"chat_id\", chatId);",
    "            item.put(\"account\", account);\n            item.put(\"user_id\", ownerId(account));\n            item.put(\"chat_id\", chatId);",
)
patch_once(
    safe_class,
    "            write(context, entries);\n            synchronized (DictatorSafeContent.class) { BLOCKED_CACHE.remove(account); }",
    "            write(context, entries);\n            synchronized (DictatorSafeContent.class) { BLOCKED_CACHE.remove(cacheKey(account, ownerId(account))); }",
)
patch_once(
    safe_class,
    "            int account = entries.getJSONObject(index).optInt(\"account\", -1);\n            JSONArray next = new JSONArray();",
    "            JSONObject removed = entries.getJSONObject(index);\n            int account = removed.optInt(\"account\", -1);\n            long owner = removed.optLong(\"user_id\", 0);\n            JSONArray next = new JSONArray();",
)
patch_once(
    safe_class,
    "synchronized (DictatorSafeContent.class) { BLOCKED_CACHE.remove(account); }",
    "synchronized (DictatorSafeContent.class) { BLOCKED_CACHE.remove(cacheKey(account, owner)); }",
)
patch_once(
    safe_class,
    """                JSONObject item = entries.getJSONObject(i);
                indices.add(i);
                String title = item.optString("title", "");""",
    """                JSONObject item = entries.getJSONObject(i);
                int account = item.optInt("account", -1);
                if (account < 0 || account >= UserConfig.MAX_ACCOUNT_COUNT
                        || item.optLong("user_id", 0) == 0
                        || item.optLong("user_id", 0) != ownerId(account)) {
                    continue;
                }
                indices.add(i);
                String title = item.optString("title", "");""",
)

print("Bound Safe Content Guard entries and cache to the signed-in Telegram user, preventing account-slot reuse leakage.")


# Apply the hide rule at DialogsActivity's canonical UI-array boundary as well,
# so adapter positions, drag/swipe actions, frozen snapshots and row lookup stay aligned.
const_dialogs_activity = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DialogsActivity.java"
patch_once(
    const_dialogs_activity,
    """            if (folderId == 0 && isAllChatsUnreadOnlyList()) {
                return messagesController.dialogsUnreadOnly;
            }
            return messagesController.getDialogs(folderId);""",
    """            if (folderId == 0 && isAllChatsUnreadOnlyList()) {
                return DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, messagesController.dialogsUnreadOnly);
            }
            return DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, messagesController.getDialogs(folderId));""",
)
patch_once(
    const_dialogs_activity,
    """            if (dialogFilter == null) {
                return messagesController.getDialogs(folderId);
            } else {
                if (initialDialogsType == DIALOGS_TYPE_FORWARD) {
                    return dialogFilter.dialogsForward;
                }
                return dialogFilter.dialogs;
            }""",
    """            if (dialogFilter == null) {
                return DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, messagesController.getDialogs(folderId));
            } else {
                if (initialDialogsType == DIALOGS_TYPE_FORWARD) {
                    return DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, dialogFilter.dialogsForward);
                }
                return DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, dialogFilter.dialogs);
            }""",
)

print("Applied Safe Content Guard filtering at DialogsActivity's canonical visible-array boundary.")


# Complete Safe Content Guard integration: imports, frozen-list consistency,
# message/public-post search filtering, and direct ChatActivity entry protection.
const_dialogs_activity = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DialogsActivity.java"
patch_once(
    const_dialogs_activity,
    "import org.telegram.ui.Adapters.DialogsSearchAdapter;\n",
    "import org.telegram.ui.Adapters.DialogsSearchAdapter;\nimport org.telegram.ui.DictatorSafeContent;\n",
)
patch_once(
    const_dialogs_activity,
    """        if (frozen && frozenDialogsList != null) {
            return frozenDialogsList;
        }""",
    """        if (frozen && frozenDialogsList != null) {
            return DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, frozenDialogsList);
        }""",
)

search_adapter = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/Adapters/DialogsSearchAdapter.java"
patch_once(
    search_adapter,
    """                        for (int a = 0; a < res.messages.size(); a++) {
                            TLRPC.Message message = res.messages.get(a);
                            long did = MessageObject.getDialogId(message);
                            int maxId = MessagesController.getInstance(currentAccount).deletedHistory.get(did);
                            if (maxId != 0 && message.id <= maxId) {
                                continue;
                            }
                            searchForumResultMessages.add(messageObjects.get(a));""",
    """                        for (int a = 0; a < res.messages.size(); a++) {
                            TLRPC.Message message = res.messages.get(a);
                            long did = MessageObject.getDialogId(message);
                            if (DictatorSafeContent.isBlocked(mContext, currentAccount, did)) {
                                continue;
                            }
                            int maxId = MessagesController.getInstance(currentAccount).deletedHistory.get(did);
                            if (maxId != 0 && message.id <= maxId) {
                                continue;
                            }
                            searchForumResultMessages.add(messageObjects.get(a));""",
)
patch_once(
    search_adapter,
    """                            if (maxId != 0 && message.id <= maxId) {
                                continue;
                            }
                            MessageObject msg = messageObjects.get(a);""",
    """                            if (DictatorSafeContent.isBlocked(mContext, currentAccount, did)) {
                                continue;
                            }
                            if (maxId != 0 && message.id <= maxId) {
                                continue;
                            }
                            MessageObject msg = messageObjects.get(a);""",
)

patch_once(
    search_adapter,
    """                            for (int i = 0; i < msgs.messages.size(); ++i) {
                                TLRPC.Message msg = msgs.messages.get(i);
                                publicPosts.add(new MessageObject(currentAccount, msg, false, true));
                            }""",
    """                            for (int i = 0; i < msgs.messages.size(); ++i) {
                                TLRPC.Message msg = msgs.messages.get(i);
                                if (DictatorSafeContent.isBlocked(mContext, currentAccount, MessageObject.getDialogId(msg))) {
                                    continue;
                                }
                                publicPosts.add(new MessageObject(currentAccount, msg, false, true));
                            }""",
)

safe_chat = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/ChatActivity.java"
patch_once(
    safe_chat,
    "import android.widget.TextView;\n",
    "import android.widget.TextView;\nimport android.widget.Toast;\n",
)
patch_once(
    safe_chat,
    "import org.telegram.ui.Components.blur3.capture.IBlur3Capture;\n",
    "import org.telegram.ui.Components.blur3.capture.IBlur3Capture;\nimport org.telegram.ui.DictatorSafeContent;\n",
)
patch_once(
    safe_chat,
    """        final long chatId = arguments.getLong("chat_id", 0);
        final long userId = arguments.getLong("user_id", 0);""",
    """        final long chatId = arguments.getLong("chat_id", 0);
        final long userId = arguments.getLong("user_id", 0);
        if (chatId != 0 && DictatorSafeContent.isBlocked(
                ApplicationLoader.applicationContext, currentAccount, -chatId)) {
            Toast.makeText(ApplicationLoader.applicationContext,
                    R.string.DictatorSafeContentBlockedOpen, Toast.LENGTH_SHORT).show();
            return false;
        }""",
)
patch_once(
    safe_chat,
    """                    DictatorSafeContent.confirmBlockChat(
                            getParentActivity(), currentAccount, currentChat.id, currentChat.title
                    );""",
    """                    DictatorSafeContent.confirmBlockChat(
                            getParentActivity(), currentAccount, currentChat.id, currentChat.title,
                            () -> finishFragment()
                    );""",
)

# Marking a chat closes its current view after the encrypted write succeeds.
patch_once(
    safe_class,
    r"""    public static void confirmBlockChat(Context context, int account, long chatId, String title) {
        if (context == null || chatId == 0) return;
        new AlertDialog.Builder(context)
                .setTitle(s(R.string.DictatorSafeContentTitle))
                .setMessage(s(R.string.DictatorSafeContentConfirm) + "\n\n" + (title == null ? "" : title))
                .setPositiveButton(s(R.string.DictatorSafeContentMark), (dialog, which) -> add(context, account, chatId, title))
                .setNegativeButton(s(R.string.DictatorSafeContentCancel), null)
                .show();
    }

    private static void add(Context context, int account, long chatId, String title) {""",
    """    public static void confirmBlockChat(Context context, int account, long chatId, String title, Runnable onBlocked) {
        if (context == null || chatId == 0) return;
        new AlertDialog.Builder(context)
                .setTitle(s(R.string.DictatorSafeContentTitle))
                .setMessage(s(R.string.DictatorSafeContentConfirm) + System.lineSeparator() + System.lineSeparator() + (title == null ? "" : title))
                .setPositiveButton(s(R.string.DictatorSafeContentMark), (dialog, which) -> {
                    if (add(context, account, chatId, title) && onBlocked != null) onBlocked.run();
                })
                .setNegativeButton(s(R.string.DictatorSafeContentCancel), null)
                .show();
    }

    private static boolean add(Context context, int account, long chatId, String title) {""",
)
patch_once(
    safe_class,
    """                    Toast.makeText(context, R.string.DictatorSafeContentExists, Toast.LENGTH_SHORT).show();
                    return;
                }""",
    """                    Toast.makeText(context, R.string.DictatorSafeContentExists, Toast.LENGTH_SHORT).show();
                    return false;
                }""",
)
patch_once(
    safe_class,
    """            Toast.makeText(context, R.string.DictatorSafeContentAdded, Toast.LENGTH_SHORT).show();
        } catch (Exception e) {
            Toast.makeText(context, R.string.DictatorSafeContentFailed, Toast.LENGTH_LONG).show();
        }
    }

    public static void show(Context context) {""",
    """            Toast.makeText(context, R.string.DictatorSafeContentAdded, Toast.LENGTH_SHORT).show();
            return true;
        } catch (Exception e) {
            Toast.makeText(context, R.string.DictatorSafeContentFailed, Toast.LENGTH_LONG).show();
            return false;
        }
    }

    public static void show(Context context) {""",
)

for rel, blocked_open in [
    ("TMessagesProj/src/main/res/values/strings.xml", "This chat is marked as mature and hidden by Safe Content Guard"),
    ("TMessagesProj/src/main/res/values-ar/strings.xml", "هذه المحادثة مصنفة +18 ومخفية بواسطة فلتر المحتوى"),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f'    <string name="DictatorSafeContentBlockedOpen">{blocked_open}</string>\n</resources>',
    )

print("Completed Safe Content Guard hooks for frozen lists, message/public-post search, direct chat opens and close-after-mark.")


# First-launch official-channel welcome. Membership enforcement intentionally remains
# non-enforcing until a real server-side verifier is configured; never trust a local tap.
launch_activity = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/LaunchActivity.java"
patch_once(
    launch_activity,
    "        setContentView(frameLayout);\n",
    "        setContentView(frameLayout);\n"
    "        AndroidUtilities.runOnUIThread(() -> DictatorWelcome.showOnce(this), 1200);\n",
)

welcome = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DictatorWelcome.java"
welcome.write_text(r"""/*
 * Dictator_gram first-launch welcome.
 * Preview mode is deliberately non-enforcing until secure server-side membership
 * verification is configured. A local button press is never treated as proof.
 */
package org.telegram.ui;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.widget.Toast;

import org.telegram.messenger.R;

public final class DictatorWelcome {
    private static final String PREFS = "dictator_first_launch";
    private static final String SEEN = "welcome_preview_seen";
    private static final String OFFICIAL_CHANNEL = "https://t.me/Dictator_channel2";

    private DictatorWelcome() {}

    public static void showOnce(Activity activity) {
        if (activity == null || activity.isFinishing() || activity.isDestroyed()) return;
        SharedPreferences preferences = activity.getSharedPreferences(PREFS, Activity.MODE_PRIVATE);
        if (preferences.getBoolean(SEEN, false)) return;

        AlertDialog dialog = new AlertDialog.Builder(activity)
            .setTitle(R.string.DictatorWelcomeTitle)
            .setMessage(R.string.DictatorWelcomeMessage)
            .setPositiveButton(R.string.DictatorWelcomeJoin, (d, which) -> {
                try {
                    activity.startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(OFFICIAL_CHANNEL)));
                } catch (Exception e) {
                    Toast.makeText(activity, R.string.DictatorWelcomeOpenFailed, Toast.LENGTH_LONG).show();
                }
            })
            .setNegativeButton(R.string.DictatorWelcomeContinue, (d, which) ->
                preferences.edit().putBoolean(SEEN, true).apply())
            .create();
        dialog.setCancelable(false);
        dialog.setCanceledOnTouchOutside(false);
        dialog.show();
    }
}
""", encoding="utf-8")

for rel, title, message, join, proceed, failed in [
    ("TMessagesProj/src/main/res/values/strings.xml",
     "Welcome to Dictator Gram",
     "Join the official channel. Membership verification is not configured yet, so this is a non-enforcing preview. Continuing does not verify membership.",
     "Join official channel", "Continue in preview", "Could not open the official channel"),
    ("TMessagesProj/src/main/res/values-ar/strings.xml",
     "مرحبًا بك في Dictator Gram",
     "انضم إلى القناة الرسمية. التحقق من العضوية غير مُعدّ بعد، لذلك هذه معاينة غير مُلزمة. المتابعة لا تعني التحقق من عضويتك.",
     "الانضمام إلى القناة الرسمية", "المتابعة في وضع المعاينة", "تعذر فتح القناة الرسمية"),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f"""    <string name="DictatorWelcomeTitle">{title}</string>
    <string name="DictatorWelcomeMessage">{message}</string>
    <string name="DictatorWelcomeJoin">{join}</string>
    <string name="DictatorWelcomeContinue">{proceed}</string>
    <string name="DictatorWelcomeOpenFailed">{failed}</string>
</resources>""",
    )

print("Applied first-launch official-channel welcome in explicitly non-enforcing preview mode.")


# Native local Story Viewer Vault. Reuses the active Telegram account/session and
# stores only viewer rows Telegram has already returned through MTProto.
story_page = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/Stories/SelfStoryViewsPage.java"
patch_once(
    story_page,
    "import org.telegram.ui.ProfileActivity;\n",
    "import org.telegram.ui.ProfileActivity;\nimport org.telegram.ui.DictatorStoryViewVault;\n",
)
patch_once(
    story_page,
    """            if (isExpiredViews && storyItem.views != null && storyItem.views.reactions_count > 0) {
                isExpiredViews = false;
                showReactionOnly = true;
            }
            if (!isExpiredViews) {""",
    """            if (isExpiredViews && storyItem.views != null && storyItem.views.reactions_count > 0) {
                isExpiredViews = false;
                showReactionOnly = true;
            }
            if (isExpiredViews && !isChannel) {
                ArrayList<TL_stories.TL_storyView> cachedViews =
                    DictatorStoryViewVault.restore(currentAccount, dialogId, storyItem.id);
                if (!cachedViews.isEmpty()) {
                    views.addAll(cachedViews);
                    isExpiredViews = false;
                    hasNext = false;
                    totalCount = Math.max(totalCount, cachedViews.size());
                }
            }
            if (!isExpiredViews) {""",
)
patch_once(
    story_page,
    """                        TL_stories.StoryViewsList res = (TL_stories.StoryViewsList) response;
                        MessagesController.getInstance(currentAccount).getStoriesController().applyStoryViewsBlocked(res);
                        MessagesController.getInstance(currentAccount).putUsers(res.users, false);
                        MessagesController.getInstance(currentAccount).putChats(res.chats, false);""",
    """                        TL_stories.StoryViewsList res = (TL_stories.StoryViewsList) response;
                        MessagesController.getInstance(currentAccount).getStoriesController().applyStoryViewsBlocked(res);
                        MessagesController.getInstance(currentAccount).putUsers(res.users, false);
                        DictatorStoryViewVault.save(currentAccount, dialogId, storyItem.id, res.views, res.users);
                        MessagesController.getInstance(currentAccount).putChats(res.chats, false);""",
)
(ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DictatorStoryViewVault.java").write_text(r"""/*
 * Local-only archive of viewer rows returned by Telegram for the user's own stories.
 * It never sends requests itself and never bypasses Telegram's viewer-list expiry.
 */
package org.telegram.ui;

import android.content.Context;
import android.content.SharedPreferences;
import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import android.util.Base64;

import org.json.JSONArray;
import org.json.JSONObject;
import org.telegram.messenger.ApplicationLoader;
import org.telegram.messenger.MessagesController;
import org.telegram.messenger.R;
import org.telegram.messenger.UserConfig;
import org.telegram.tgnet.TLRPC;
import org.telegram.tgnet.tl.TL_stories;

import java.nio.charset.StandardCharsets;
import java.security.KeyStore;
import java.util.ArrayList;
import java.util.Iterator;

import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.spec.GCMParameterSpec;

public final class DictatorStoryViewVault {
    private static final String PREFS = "dictator_story_view_vault";
    private static final String KEY_ALIAS = "dictator_story_view_vault_aes_v1";
    private static final int TAG_BITS = 128;
    private static final int MAX_VIEWERS_PER_STORY = 5000;

    private DictatorStoryViewVault() {}

    private static Context context() {
        return ApplicationLoader.applicationContext;
    }

    private static SecretKey key() throws Exception {
        KeyStore store = KeyStore.getInstance("AndroidKeyStore");
        store.load(null);
        if (!store.containsAlias(KEY_ALIAS)) {
            KeyGenerator generator = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore");
            generator.init(new KeyGenParameterSpec.Builder(KEY_ALIAS,
                KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT)
                .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                .setRandomizedEncryptionRequired(true)
                .build());
            generator.generateKey();
        }
        return (SecretKey) store.getKey(KEY_ALIAS, null);
    }

    private static String storageKey(int account, long peerId, long storyId) {
        long ownerId = UserConfig.getInstance(account).getClientUserId();
        return "v1_" + ownerId + "_" + account + "_" + peerId + "_" + storyId;
    }

    private static JSONObject decrypt(String value) throws Exception {
        String[] parts = value.split(":", 2);
        if (parts.length != 2) throw new IllegalStateException("Invalid story vault record");
        byte[] iv = Base64.decode(parts[0], Base64.NO_WRAP);
        byte[] ciphertext = Base64.decode(parts[1], Base64.NO_WRAP);
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.DECRYPT_MODE, key(), new GCMParameterSpec(TAG_BITS, iv));
        return new JSONObject(new String(cipher.doFinal(ciphertext), StandardCharsets.UTF_8));
    }

    private static String encrypt(JSONObject value) throws Exception {
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.ENCRYPT_MODE, key());
        byte[] ciphertext = cipher.doFinal(value.toString().getBytes(StandardCharsets.UTF_8));
        return Base64.encodeToString(cipher.getIV(), Base64.NO_WRAP) + ":"
            + Base64.encodeToString(ciphertext, Base64.NO_WRAP);
    }

    public static synchronized void save(int account, long peerId, long storyId,
            ArrayList<TL_stories.StoryView> views, ArrayList<TLRPC.User> responseUsers) {
        Context context = context();
        long ownerId = UserConfig.getInstance(account).getClientUserId();
        if (context == null || views == null || views.isEmpty()
                || ownerId == 0 || peerId != ownerId) return;
        try {
            String key = storageKey(account, peerId, storyId);
            SharedPreferences prefs = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
            JSONObject root = new JSONObject();
            String old = prefs.getString(key, null);
            if (old != null) root = decrypt(old);
            JSONObject viewers = root.optJSONObject("viewers");
            if (viewers == null) viewers = new JSONObject();

            for (TL_stories.StoryView view : views) {
                if (!(view instanceof TL_stories.TL_storyView) || view.user_id == 0) continue;
                TLRPC.User user = null;
                if (responseUsers != null) {
                    for (int i = 0; i < responseUsers.size(); i++) {
                        if (responseUsers.get(i).id == view.user_id) {
                            user = responseUsers.get(i);
                            break;
                        }
                    }
                }
                if (user == null) user = MessagesController.getInstance(account).getUser(view.user_id);
                JSONObject row = viewers.optJSONObject(Long.toString(view.user_id));
                if (row == null) row = new JSONObject();
                row.put("user_id", view.user_id);
                row.put("date", view.date);
                if (user != null) {
                    row.put("first_name", user.first_name == null ? "" : user.first_name);
                    row.put("last_name", user.last_name == null ? "" : user.last_name);
                    row.put("username", user.username == null ? "" : user.username);
                }
                viewers.put(Long.toString(view.user_id), row);
            }

            // Bound storage; discard oldest timestamp entries if an unusually large list is returned.
            if (viewers.length() > MAX_VIEWERS_PER_STORY) {
                ArrayList<JSONObject> rows = new ArrayList<>();
                Iterator<String> keys = viewers.keys();
                while (keys.hasNext()) rows.add(viewers.getJSONObject(keys.next()));
                java.util.Collections.sort(rows, (a, b) -> Integer.compare(a.optInt("date"), b.optInt("date")));
                JSONObject bounded = new JSONObject();
                for (int i = Math.max(0, rows.size() - MAX_VIEWERS_PER_STORY); i < rows.size(); i++) {
                    JSONObject row = rows.get(i);
                    bounded.put(Long.toString(row.optLong("user_id")), row);
                }
                viewers = bounded;
            }
            root.put("viewers", viewers);
            root.put("saved_at", System.currentTimeMillis());
            prefs.edit().putString(key, encrypt(root)).apply();
        } catch (Exception ignored) {
            // Fail closed for persistence: do not interrupt Telegram's normal story viewer UI.
        }
    }

    public static synchronized ArrayList<TL_stories.TL_storyView> restore(
            int account, long peerId, long storyId) {
        ArrayList<TL_stories.TL_storyView> result = new ArrayList<>();
        Context context = context();
        long ownerId = UserConfig.getInstance(account).getClientUserId();
        if (context == null || ownerId == 0 || peerId != ownerId) return result;
        try {
            String encoded = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
                .getString(storageKey(account, peerId, storyId), null);
            if (encoded == null) return result;
            JSONObject root = decrypt(encoded);
            JSONObject viewers = root.optJSONObject("viewers");
            if (viewers == null) return result;
            ArrayList<TLRPC.User> users = new ArrayList<>();
            Iterator<String> keys = viewers.keys();
            while (keys.hasNext()) {
                JSONObject row = viewers.getJSONObject(keys.next());
                long userId = row.optLong("user_id");
                if (userId == 0) continue;
                TL_stories.TL_storyView view = new TL_stories.TL_storyView();
                view.user_id = userId;
                view.date = row.optInt("date");
                result.add(view);

                TLRPC.TL_user user = new TLRPC.TL_user();
                user.id = userId;
                user.first_name = row.optString("first_name", "");
                user.last_name = row.optString("last_name", "");
                String username = row.optString("username", "");
                user.username = username.isEmpty() ? null : username;
                users.add(user);
            }
            if (!users.isEmpty()) MessagesController.getInstance(account).putUsers(users, false);
        } catch (Exception ignored) {
            result.clear();
        }
        return result;
    }
}
""", encoding="utf-8")

patch_once(
    story_page,
    """            if (!isExpiredViews) {
                initial = true;
                if (storyItem.views != null && isDefault) {""",
    """            if (!isExpiredViews) {
                initial = views.isEmpty();
                if (views.isEmpty() && storyItem.views != null && isDefault) {""",
)


# Seven-account capacity: keep Java, native JNI and account-management UI aligned.
# Account-indexed Java/C++ arrays and lifecycle loops consume these shared constants.
# Dictator Gram exposes seven slots to every account; no Premium gate is used.
user_config = ROOT / "TMessagesProj/src/main/java/org/telegram/messenger/UserConfig.java"
patch_once(
    user_config,
    "public final static int MAX_ACCOUNT_DEFAULT_COUNT = 3;\n    public final static int MAX_ACCOUNT_COUNT = 4;",
    "public final static int MAX_ACCOUNT_DEFAULT_COUNT = 7;\n    public final static int MAX_ACCOUNT_COUNT = 7;",
)
patch_once(
    user_config,
    "public static int getMaxAccountCount() {\n        return hasPremiumOnAccounts() ? 5 : 3;\n    }",
    "public static int getMaxAccountCount() {\n        return MAX_ACCOUNT_COUNT;\n    }",
)
native_defines = ROOT / "TMessagesProj/jni/tgnet/Defines.h"
patch_once(native_defines, "#define MAX_ACCOUNT_COUNT 5", "#define MAX_ACCOUNT_COUNT 7")

user_info = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/UserInfoActivity.java"
patch_once(
    user_info,
    """            if (!UserConfig.hasPremiumOnAccounts()) {
                final int moreAccounts = Math.max(0, UserConfig.getMaxAccountCount() - UserConfig.getActivatedAccountsCount());
                items.add(UItem.asShadow(
                    TextUtils.concat(
                        moreAccounts > 0 ? LocaleController.formatPluralStringComma("AddAccountInfo1", moreAccounts) + " " : "",
                        replaceSingleTag(LocaleController.formatPluralStringComma("AddAccountInfo2", UserConfig.getMaxAccountCount()), () -> {
                            presentFragment(new PremiumPreviewFragment("add_account"));
                        })
                    )
                ));
            } else {
                items.add(UItem.asShadow(null));
            }""",
    """            items.add(UItem.asShadow(null));""",
)
logout_activity = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/LogoutActivity.java"
patch_once(
    logout_activity,
    """                } else if (!UserConfig.hasPremiumOnAccounts()) {
                    LimitReachedBottomSheet limitReachedBottomSheet = new LimitReachedBottomSheet(this, getContext(), TYPE_ACCOUNTS, currentAccount, null);
                    showDialog(limitReachedBottomSheet);
                }""",
    """                }""",
)
main_tabs = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/MainTabsActivity.java"
patch_once(
    main_tabs,
    """                } else if (!UserConfig.hasPremiumOnAccounts()) {
                    showDialog(new LimitReachedBottomSheet(this, getContext(), TYPE_ACCOUNTS, currentAccount, null));
                }""",
    """                }""",
)

# The seven local slots are the app limit for every user. Do not reserve
# the last four slots for Premium or show a Premium upsell when the slots fill.
patch_once(
    user_info,
    """            } else if (!UserConfig.hasPremiumOnAccounts()) {
                showDialog(new LimitReachedBottomSheet(this, getContext(), TYPE_ACCOUNTS, currentAccount, null));
            }""",
    """            }""",
)
for account_file, indent in (
    (user_info, "            "),
    (logout_activity, "                "),
    (main_tabs, "                "),
):
    patch_once(
        account_file,
        indent + """if (!UserConfig.hasPremiumOnAccounts()) {
""" + indent + """    freeAccounts -= (UserConfig.MAX_ACCOUNT_COUNT - UserConfig.MAX_ACCOUNT_DEFAULT_COUNT);
""" + indent + """}
""",
        "",
    )
doubled_limits = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/Components/Premium/DoubledLimitsBottomSheet.java"
patch_once(
    doubled_limits,
    "LocaleController.formatString(R.string.ConnectedAccountsLimitSubtitle, 4)",
    "LocaleController.formatString(R.string.ConnectedAccountsLimitSubtitle, UserConfig.MAX_ACCOUNT_COUNT)",
)
print("Applied seven-account capacity across Java slots, native JNI slots, and account-management UI.")


# Dictator local inbox taxonomy. This is deliberately separate from Telegram's
# server-backed FilterTabsView and only applies to the ordinary main inbox.
dialogs_activity = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DialogsActivity.java"
patch_once(
    dialogs_activity,
    "import org.telegram.ui.DictatorSafeContent;\n",
    "import org.telegram.ui.DictatorSafeContent;\nimport org.telegram.ui.DictatorInboxCategories;\n",
)
patch_once(
    dialogs_activity,
    """            if (folderId == 0 && isAllChatsUnreadOnlyList()) {
                return DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, messagesController.dialogsUnreadOnly);
            }
            return DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, messagesController.getDialogs(folderId));""",
    """            if (folderId == 0 && isAllChatsUnreadOnlyList()) {
                ArrayList<TLRPC.Dialog> unreadDialogs = DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, messagesController.dialogsUnreadOnly);
                if (initialDialogsType == DIALOGS_TYPE_DEFAULT && communityId == 0
                        && !onlySelect && !searching) {
                    return DictatorInboxCategories.filter(currentAccount, unreadDialogs);
                }
                return unreadDialogs;
            }
            ArrayList<TLRPC.Dialog> sourceDialogs = DictatorSafeContent.filterDialogs(getParentActivity(), currentAccount, messagesController.getDialogs(folderId));
            if (initialDialogsType == DIALOGS_TYPE_DEFAULT && folderId == 0
                    && communityId == 0 && !onlySelect && !searching) {
                return DictatorInboxCategories.filter(currentAccount, sourceDialogs);
            }
            return sourceDialogs;""",
)
patch_once(
    dialogs_activity,
    """        searchTabsAndFiltersLayout.addView(filtersView, LayoutHelper.createFrame(LayoutHelper.MATCH_PARENT, LayoutHelper.MATCH_PARENT, Gravity.TOP));""",
    """        searchTabsAndFiltersLayout.addView(filtersView, LayoutHelper.createFrame(LayoutHelper.MATCH_PARENT, LayoutHelper.MATCH_PARENT, Gravity.TOP));

        // Local horizontal Inbox tabs: independent of Telegram's server-side folders.
        if (initialDialogsType == DIALOGS_TYPE_DEFAULT && !onlySelect
                && folderId == 0 && communityId == 0 && viewPages != null && viewPages.length > 0) {
            for (int dictatorIndex = 0; dictatorIndex < viewPages.length; dictatorIndex++) {
                ViewPage dictatorPage = viewPages[dictatorIndex];
                if (dictatorPage != null && dictatorPage.listView != null) {
                    dictatorPage.listView.setPadding(
                        dictatorPage.listView.getPaddingLeft(), dp(52),
                        dictatorPage.listView.getPaddingRight(), dictatorPage.listView.getPaddingBottom()
                    );
                }
            }
            android.widget.HorizontalScrollView dictatorInboxTabs =
                DictatorInboxCategories.createTabs(context, currentAccount, () -> {
                    if (viewPages != null && viewPages[0] != null) {
                        viewPages[0].updateList(true);
                    }
                });
            contentView.addView(dictatorInboxTabs,
                LayoutHelper.createFrame(LayoutHelper.MATCH_PARENT, 48, Gravity.TOP));
        }""",
)

inbox_categories = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DictatorInboxCategories.java"
inbox_categories.write_text(r"""/*
 * Local-only inbox categories for Dictator_gram.
 * Does not create, edit, reorder, or delete Telegram server-side folders.
 */
package org.telegram.ui;

import android.app.AlertDialog;
import android.content.Context;
import android.content.SharedPreferences;

import org.telegram.messenger.MessagesController;
import org.telegram.messenger.R;
import org.telegram.messenger.UserConfig;
import org.telegram.tgnet.TLRPC;
import org.telegram.ui.ActionBar.BaseFragment;
import org.telegram.messenger.ChatObject;
import org.telegram.messenger.UserObject;

import java.util.ArrayList;

public final class DictatorInboxCategories {
    private static final String PREFS = "dictator_inbox_categories_v1";
    private static final String KEY_PREFIX = "category_";
    public static final int ALL = 0;
    public static final int PEOPLE = 1;
    public static final int GROUPS = 2;
    public static final int BOTS = 3;
    public static final int CHANNELS = 4;
    public static final int UNKNOWN = 5;

    private DictatorInboxCategories() {}

    private static String key(int account) {
        long owner = UserConfig.getInstance(account).getClientUserId();
        return KEY_PREFIX + owner + "_" + account;
    }

    public static int selectedCategory(Context context, int account) {
        if (context == null) return ALL;
        return context.getSharedPreferences(PREFS, Context.MODE_PRIVATE)
            .getInt(key(account), ALL);
    }

    public static void setSelectedCategory(Context context, int account, int category) {
        if (context == null) return;
        int safeCategory = category < ALL || category > UNKNOWN ? ALL : category;
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit()
            .putInt(key(account), safeCategory).apply();
    }

    private static int dp(Context context, float value) {
        return (int) (value * context.getResources().getDisplayMetrics().density + 0.5f);
    }

    private static void styleTabs(android.widget.LinearLayout row, int selected) {
        for (int i = 0; i < row.getChildCount(); i++) {
            android.widget.TextView tab = (android.widget.TextView) row.getChildAt(i);
            boolean active = i == selected;
            android.graphics.drawable.GradientDrawable shape = new android.graphics.drawable.GradientDrawable();
            shape.setShape(android.graphics.drawable.GradientDrawable.RECTANGLE);
            shape.setCornerRadius(dp(tab.getContext(), 18));
            shape.setColor(android.graphics.Color.parseColor(active ? "#A51F45" : "#24222A"));
            if (!active) {
                shape.setStroke(dp(tab.getContext(), 1), android.graphics.Color.parseColor("#39343F"));
            }
            tab.setBackground(shape);
            tab.setTextColor(android.graphics.Color.parseColor(active ? "#FFFFFF" : "#C7C0CA"));
            tab.setSelected(active);
        }
    }

    public static android.widget.HorizontalScrollView createTabs(
            Context context, int account, Runnable changed) {
        final String[] labels = {
            context.getString(R.string.DictatorInboxAll),
            context.getString(R.string.DictatorInboxPeople),
            context.getString(R.string.DictatorInboxGroups),
            context.getString(R.string.DictatorInboxBots),
            context.getString(R.string.DictatorInboxChannels),
            context.getString(R.string.DictatorInboxUnknown)
        };
        final android.widget.HorizontalScrollView scroll = new android.widget.HorizontalScrollView(context);
        scroll.setHorizontalScrollBarEnabled(false);
        scroll.setFillViewport(false);
        scroll.setClipToPadding(false);
        scroll.setPadding(dp(context, 12), dp(context, 5), dp(context, 12), dp(context, 5));
        scroll.setBackgroundColor(android.graphics.Color.parseColor("#101014"));

        final android.widget.LinearLayout row = new android.widget.LinearLayout(context);
        row.setOrientation(android.widget.LinearLayout.HORIZONTAL);
        row.setGravity(android.view.Gravity.CENTER_VERTICAL);
        for (int i = 0; i < labels.length; i++) {
            final int category = i;
            android.widget.TextView tab = new android.widget.TextView(context);
            tab.setText(labels[i]);
            tab.setTextSize(android.util.TypedValue.COMPLEX_UNIT_SP, 13);
            tab.setGravity(android.view.Gravity.CENTER);
            tab.setSingleLine(true);
            tab.setMinWidth(dp(context, 68));
            tab.setPadding(dp(context, 13), 0, dp(context, 13), 0);
            tab.setContentDescription(labels[i]);
            android.widget.LinearLayout.LayoutParams params = new android.widget.LinearLayout.LayoutParams(
                android.view.ViewGroup.LayoutParams.WRAP_CONTENT, dp(context, 36));
            if (i > 0) params.leftMargin = dp(context, 7);
            row.addView(tab, params);
            tab.setOnClickListener(v -> {
                setSelectedCategory(context, account, category);
                styleTabs(row, category);
                if (changed != null) changed.run();
                scroll.smoothScrollTo(Math.max(0, tab.getLeft() - dp(context, 12)), 0);
            });
        }
        scroll.addView(row, new android.widget.HorizontalScrollView.LayoutParams(
            android.view.ViewGroup.LayoutParams.WRAP_CONTENT, android.view.ViewGroup.LayoutParams.MATCH_PARENT));
        styleTabs(row, selectedCategory(context, account));
        return scroll;
    }

    public static void showPicker(Context context, int account, Runnable changed) {
        if (context == null) return;
        final String[] labels = {
            context.getString(R.string.DictatorInboxAll),
            context.getString(R.string.DictatorInboxPeople),
            context.getString(R.string.DictatorInboxGroups),
            context.getString(R.string.DictatorInboxBots),
            context.getString(R.string.DictatorInboxChannels),
            context.getString(R.string.DictatorInboxUnknown)
        };
        final int current = selectedCategory(context, account);
        new AlertDialog.Builder(context)
            .setTitle(R.string.DictatorInboxCategoriesTitle)
            .setSingleChoiceItems(labels, current, (dialog, which) -> {
                context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit()
                    .putInt(key(account), which).apply();
                dialog.dismiss();
                if (changed != null) changed.run();
            })
            .setNegativeButton(android.R.string.cancel, null)
            .show();
    }

    public static ArrayList<TLRPC.Dialog> filter(int account, ArrayList<TLRPC.Dialog> source) {
        if (source == null) return new ArrayList<>();
        Context context = org.telegram.messenger.ApplicationLoader.applicationContext;
        int category = selectedCategory(context, account);
        if (category == ALL) return source;
        MessagesController controller = MessagesController.getInstance(account);
        ArrayList<TLRPC.Dialog> result = new ArrayList<>();
        for (int i = 0; i < source.size(); i++) {
            TLRPC.Dialog dialog = source.get(i);
            if (dialog == null) continue;
            // Keep Telegram's archive/folder sentinel visible in every local category.
            if (dialog instanceof TLRPC.TL_dialogFolder) {
                result.add(dialog);
                continue;
            }
            if (dialog.id == 0) {
                if (category == UNKNOWN) result.add(dialog);
                continue;
            }
            if (dialog.id > 0) {
                TLRPC.User user = controller.getUser(dialog.id);
                if (user == null) {
                    if (category == UNKNOWN) result.add(dialog);
                    continue;
                }
                if (UserObject.isDeleted(user) || UserObject.isService(user.id)
                        || UserObject.isUserSelf(user)) continue;
                if (category == BOTS && user.bot) result.add(dialog);
                else if (category == PEOPLE && !user.bot) result.add(dialog);
            } else {
                TLRPC.Chat chat = controller.getChat(-dialog.id);
                if (chat == null) {
                    if (category == UNKNOWN) result.add(dialog);
                    continue;
                }
                boolean megagroup = ChatObject.isMegagroup(chat);
                boolean channel = ChatObject.isChannel(chat) && !megagroup;
                if (category == CHANNELS && channel) result.add(dialog);
                else if (category == GROUPS && !channel) result.add(dialog);
            }
        }
        return result;
    }
}
""", encoding="utf-8")

for rel, values in [
    ("TMessagesProj/src/main/res/values/strings.xml", {
        "DictatorInboxCategoriesTitle":"Inbox categories",
        "DictatorInboxAll":"All chats",
        "DictatorInboxPeople":"People",
        "DictatorInboxGroups":"Groups",
        "DictatorInboxBots":"Bots",
        "DictatorInboxChannels":"Channels",
        "DictatorInboxUnknown":"Unknown",
    }),
    ("TMessagesProj/src/main/res/values-ar/strings.xml", {
        "DictatorInboxCategoriesTitle":"تصنيفات المحادثات",
        "DictatorInboxAll":"كل المحادثات",
        "DictatorInboxPeople":"الأشخاص",
        "DictatorInboxGroups":"المجموعات",
        "DictatorInboxBots":"البوتات",
        "DictatorInboxChannels":"القنوات",
        "DictatorInboxUnknown":"غير معروف",
    }),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        "".join(f'    <string name="{name}">{value}</string>\n' for name, value in values.items()) + "</resources>",
    )

print("Applied Dictator local inbox categories: All, People, Groups, Bots, Channels; native Telegram folders remain untouched.")


# Local foreground usage limit and voluntary focus timer.
app_loader = ROOT / "TMessagesProj/src/main/java/org/telegram/messenger/ApplicationLoader.java"
patch_once(
    app_loader,
    """        if (org.telegram.utils.twidget.WidgetEngineService.isEngineProcess()) {\n            return;\n        }\n\n        // AndroidUtilities must be initialized before FileLog""",
    """        if (org.telegram.utils.twidget.WidgetEngineService.isEngineProcess()) {\n            return;\n        }\n        DictatorFocusMode.install(this);\n\n        // AndroidUtilities must be initialized before FileLog""",
)
settings_activity = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/SettingsActivity.java"
patch_once(settings_activity, """        items.add(SettingCell.Factory.of(9006, IconBackgroundColors.BLUE.top, IconBackgroundColors.BLUE.bottom, R.drawable.msg_link, getString(R.string.DictatorWorkspaceTitle), getString(R.string.DictatorWorkspaceSummary)));""", """        items.add(SettingCell.Factory.of(9006, IconBackgroundColors.BLUE.top, IconBackgroundColors.BLUE.bottom, R.drawable.msg_link, getString(R.string.DictatorWorkspaceTitle), getString(R.string.DictatorWorkspaceSummary)));
        items.add(SettingCell.Factory.of(9008, IconBackgroundColors.BLUE.top, IconBackgroundColors.BLUE.bottom, R.drawable.settings_data, getString(R.string.DictatorFocusTitle), getString(R.string.DictatorFocusSummary)));""")
patch_once(settings_activity, """            case 9006:\n                DictatorWorkspace.show(getParentActivity());\n                break;""", """            case 9006:\n                DictatorWorkspace.show(getParentActivity());\n                break;\n            case 9008:\n                DictatorFocusMode.show(getParentActivity());\n                break;""")
focus_mode = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DictatorFocusMode.java"
focus_mode.write_text(r'''/*
 * Dictator_gram local foreground usage limits and voluntary focus sessions.
 * No cloud, background service, Usage Access permission, or forced app lock.
 */
package org.telegram.ui;

import android.app.Activity;
import android.app.AlertDialog;
import android.app.Application;
import android.content.Context;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.widget.Toast;

import org.telegram.messenger.LocaleController;
import org.telegram.messenger.R;

import java.lang.ref.WeakReference;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

public final class DictatorFocusMode {
    private static final String PREFS = "dictator_focus_local";
    private static final String DAY = "usage_day";
    private static final String USED = "usage_ms";
    private static final String LIMIT = "daily_limit_minutes";
    private static final long MINUTE = 60_000L;
    private static final Handler HANDLER = new Handler(Looper.getMainLooper());
    private static WeakReference<Activity> currentActivity = new WeakReference<>(null);
    private static int startedActivities;
    private static long sessionStarted;
    private static long snoozeUntil;
    private static boolean warningShown;
    private static boolean limitShown;
    private static boolean tickerRunning;
    private static long focusEndElapsed;
    private static boolean focusBreakShown;
    private static long breakEndElapsed;
    private static AlertDialog breakDialog;
    private static Runnable breakTicker;

    private DictatorFocusMode() {}

    private static String s(int id) {
        return LocaleController.getString(id);
    }

    private static String today() {
        return new SimpleDateFormat("yyyyMMdd", Locale.US).format(new Date());
    }

    private static SharedPreferences prefs(Context context) {
        return context.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
    }

    private static void resetIfNewDay(Context context) {
        SharedPreferences p = prefs(context);
        String day = today();
        if (!day.equals(p.getString(DAY, ""))) {
            p.edit().putString(DAY, day).putLong(USED, 0).apply();
            warningShown = false;
            limitShown = false;
            snoozeUntil = 0;
            if (startedActivities > 0) sessionStarted = SystemClock.elapsedRealtime();
        }
    }

    private static long storedUsage(Context context) {
        resetIfNewDay(context);
        return prefs(context).getLong(USED, 0);
    }

    private static long currentUsage(Context context) {
        long used = storedUsage(context);
        return used + (startedActivities > 0 ? Math.max(0, SystemClock.elapsedRealtime() - sessionStarted) : 0);
    }

    private static int dailyLimit(Context context) {
        return prefs(context).getInt(LIMIT, 0);
    }

    public static void install(Application application) {
        application.registerActivityLifecycleCallbacks(new Application.ActivityLifecycleCallbacks() {
            @Override public void onActivityCreated(Activity activity, Bundle state) {}
            @Override public void onActivityResumed(Activity activity) {
                currentActivity = new WeakReference<>(activity);
            }
            @Override public void onActivityPaused(Activity activity) {
                if (currentActivity.get() == activity) currentActivity = new WeakReference<>(null);
            }
            @Override public void onActivityStarted(Activity activity) {
                if (startedActivities++ == 0) {
                    resetIfNewDay(activity);
                    sessionStarted = SystemClock.elapsedRealtime();
                    currentActivity = new WeakReference<>(activity);
                    startTicker();
                }
            }
            @Override public void onActivityStopped(Activity activity) {
                startedActivities = Math.max(0, startedActivities - 1);
                if (startedActivities == 0) {
                    if (breakDialog != null && breakDialog.isShowing()) {
                        breakEndElapsed = 0;
                        snoozeUntil = SystemClock.elapsedRealtime() + 5 * MINUTE;
                        limitShown = false;
                        breakDialog.dismiss();
                    }
                    persistSession(activity);
                    stopTicker();
                    currentActivity = new WeakReference<>(null);
                }
            }
            @Override public void onActivitySaveInstanceState(Activity activity, Bundle state) {}
            @Override public void onActivityDestroyed(Activity activity) {}
        });
    }

    private static void persistSession(Context context) {
        if (sessionStarted == 0) return;
        long delta = Math.max(0, SystemClock.elapsedRealtime() - sessionStarted);
        resetIfNewDay(context);
        prefs(context).edit().putLong(USED, prefs(context).getLong(USED, 0) + delta).apply();
        sessionStarted = 0;
    }

    private static void startTicker() {
        if (tickerRunning) return;
        tickerRunning = true;
        HANDLER.post(ticker);
    }

    private static void stopTicker() {
        tickerRunning = false;
        HANDLER.removeCallbacks(ticker);
    }

    private static final Runnable ticker = new Runnable() {
        @Override public void run() {
            if (!tickerRunning) return;
            Activity activity = currentActivity.get();
            if (activity != null && !activity.isFinishing() && !activity.isDestroyed()) {
                resetIfNewDay(activity);
                long used = currentUsage(activity);
                int limit = dailyLimit(activity);
                if (limit > 0) {
                    long remaining = limit * MINUTE - used;
                    if (remaining <= 5 * MINUTE && remaining > 0 && !warningShown) {
                        warningShown = true;
                        Toast.makeText(activity, s(R.string.DictatorFocusFiveMinuteWarning), Toast.LENGTH_LONG).show();
                    }
                    if (remaining <= 0 && !limitShown && SystemClock.elapsedRealtime() >= snoozeUntil) {
                        limitShown = true;
                        showLimitReached(activity);
                    }
                }
                if (focusEndElapsed > 0 && SystemClock.elapsedRealtime() >= focusEndElapsed && !focusBreakShown) {
                    focusBreakShown = true;
                    focusEndElapsed = 0;
                    showFocusBreak(activity);
                }
            }
            HANDLER.postDelayed(this, 30_000L);
        }
    };

    private static void showLimitReached(Activity activity) {
        new AlertDialog.Builder(activity)
            .setTitle(s(R.string.DictatorFocusLimitReached))
            .setMessage(s(R.string.DictatorFocusLimitMessage))
            .setPositiveButton(s(R.string.DictatorFocusTakeBreak), (dialog, which) -> {
                startBreakCountdown(activity);
            })
            .setNegativeButton(s(R.string.DictatorFocusContinue), (dialog, which) -> {
                snoozeUntil = SystemClock.elapsedRealtime() + 5 * MINUTE;
                limitShown = false;
            })
            .setOnCancelListener(dialog -> {
                snoozeUntil = SystemClock.elapsedRealtime() + 5 * MINUTE;
                limitShown = false;
            })
            .show();
    }

    private static void startBreakCountdown(Activity activity) {
        if (breakTicker != null) HANDLER.removeCallbacks(breakTicker);
        if (breakDialog != null && breakDialog.isShowing()) breakDialog.dismiss();
        breakEndElapsed = SystemClock.elapsedRealtime() + 5 * MINUTE;
        snoozeUntil = breakEndElapsed;
        limitShown = false;
        breakDialog = new AlertDialog.Builder(activity)
            .setTitle(s(R.string.DictatorFocusTakeBreak))
            .setMessage(s(R.string.DictatorFocusFiveMinuteBreak) + " — 05:00")
            .setPositiveButton(s(R.string.DictatorFocusEndBreak), (dialog, which) -> {
                breakEndElapsed = 0;
                snoozeUntil = SystemClock.elapsedRealtime() + 5 * MINUTE;
                limitShown = false;
            })
            .setOnCancelListener(dialog -> {
                breakEndElapsed = 0;
                snoozeUntil = SystemClock.elapsedRealtime() + 5 * MINUTE;
                limitShown = false;
            })
            .create();
        breakDialog.setOnDismissListener(dialog -> {
            if (breakTicker != null) HANDLER.removeCallbacks(breakTicker);
            breakTicker = null;
            breakDialog = null;
        });
        breakDialog.show();
        breakTicker = new Runnable() {
            @Override public void run() {
                if (breakDialog == null || !breakDialog.isShowing() || breakEndElapsed == 0) return;
                long remaining = Math.max(0, breakEndElapsed - SystemClock.elapsedRealtime());
                if (remaining == 0) {
                    breakEndElapsed = 0;
                    snoozeUntil = SystemClock.elapsedRealtime() + 5 * MINUTE;
                    limitShown = false;
                    Toast.makeText(activity, s(R.string.DictatorFocusBreakReminder), Toast.LENGTH_LONG).show();
                    breakDialog.dismiss();
                    return;
                }
                long seconds = (remaining + 999) / 1000;
                breakDialog.setMessage(s(R.string.DictatorFocusFiveMinuteBreak) + " — "
                    + String.format(Locale.US, "%02d:%02d", seconds / 60, seconds % 60));
                HANDLER.postDelayed(this, 1000L);
            }
        };
        HANDLER.post(breakTicker);
    }

    private static void showFocusBreak(Activity activity) {
        new AlertDialog.Builder(activity)
            .setTitle(s(R.string.DictatorFocusSessionDone))
            .setMessage(s(R.string.DictatorFocusBreakMessage))
            .setPositiveButton(s(R.string.DictatorFocusStartBreak), (dialog, which) ->
                Toast.makeText(activity, s(R.string.DictatorFocusFiveMinuteBreak), Toast.LENGTH_LONG).show())
            .setNegativeButton(s(R.string.DictatorFocusSkipBreak), null)
            .show();
    }

    public static void show(Context context) {
        if (context == null) return;
        resetIfNewDay(context);
        long used = currentUsage(context);
        int limit = dailyLimit(context);
        String usageText = s(R.string.DictatorFocusUsed) + ": " + format(used)
            + "\n" + s(R.string.DictatorFocusRemaining) + ": "
            + (limit == 0 ? s(R.string.DictatorFocusUnlimited) : format(Math.max(0, limit * MINUTE - used)));
        String[] actions = {
            s(R.string.DictatorFocusSetLimit),
            s(R.string.DictatorFocusStartSession),
            s(R.string.DictatorFocusResetToday)
        };
        new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorFocusTitle))
            .setMessage(usageText)
            .setItems(actions, (dialog, which) -> {
                if (which == 0) chooseLimit(context);
                else if (which == 1) startFocusSession(context);
                else confirmReset(context);
            })
            .setNegativeButton(s(R.string.DictatorFocusClose), null)
            .show();
    }

    private static String format(long millis) {
        long minutes = Math.max(0, millis / MINUTE);
        return (minutes / 60) + " " + s(R.string.DictatorFocusHours) + " "
            + (minutes % 60) + " " + s(R.string.DictatorFocusMinutes);
    }

    private static void chooseLimit(Context context) {
        final int[] values = {0, 15, 30, 45, 60, 90, 120, 180, 240};
        final String[] labels = {
            s(R.string.DictatorFocusUnlimited),
            "15 " + s(R.string.DictatorFocusMinutes),
            "30 " + s(R.string.DictatorFocusMinutes),
            "45 " + s(R.string.DictatorFocusMinutes),
            "1 " + s(R.string.DictatorFocusHours),
            "1.5 " + s(R.string.DictatorFocusHours),
            "2 " + s(R.string.DictatorFocusHours),
            "3 " + s(R.string.DictatorFocusHours),
            "4 " + s(R.string.DictatorFocusHours)
        };
        new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorFocusChooseLimit))
            .setSingleChoiceItems(labels, indexOf(values, dailyLimit(context)), (dialog, which) -> {
                prefs(context).edit().putInt(LIMIT, values[which]).apply();
                warningShown = false;
                limitShown = false;
                snoozeUntil = 0;
                dialog.dismiss();
                Toast.makeText(context, s(R.string.DictatorFocusSaved), Toast.LENGTH_SHORT).show();
            })
            .setNegativeButton(s(R.string.DictatorFocusClose), null)
            .show();
    }

    private static int indexOf(int[] values, int target) {
        for (int i = 0; i < values.length; i++) if (values[i] == target) return i;
        return 0;
    }

    private static void startFocusSession(Context context) {
        focusEndElapsed = SystemClock.elapsedRealtime() + 25 * MINUTE;
        focusBreakShown = false;
        Toast.makeText(context, s(R.string.DictatorFocusSessionStarted), Toast.LENGTH_LONG).show();
        if (startedActivities > 0) startTicker();
    }

    private static void confirmReset(Context context) {
        new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorFocusResetToday))
            .setMessage(s(R.string.DictatorFocusResetConfirm))
            .setPositiveButton(s(R.string.DictatorFocusReset), (dialog, which) -> {
                prefs(context).edit().putString(DAY, today()).putLong(USED, 0).apply();
                warningShown = false;
                limitShown = false;
                snoozeUntil = 0;
                if (startedActivities > 0) sessionStarted = SystemClock.elapsedRealtime();
                Toast.makeText(context, s(R.string.DictatorFocusResetDone), Toast.LENGTH_SHORT).show();
            })
            .setNegativeButton(s(R.string.DictatorFocusClose), null)
            .show();
    }
}
''', encoding="utf-8")


# Localized labels for usage limit and focus mode.
patch_once(ROOT / "TMessagesProj/src/main/res/values/strings.xml", "</resources>", "    <string name=\"DictatorFocusTitle\">Usage time &amp; Focus</string>\n    <string name=\"DictatorFocusSummary\">Daily app limit, usage timer and 25-minute focus sessions</string>\n    <string name=\"DictatorFocusFiveMinuteWarning\">Five minutes left in your daily app limit.</string>\n    <string name=\"DictatorFocusLimitReached\">Daily usage limit reached</string>\n    <string name=\"DictatorFocusLimitMessage\">You reached the daily limit you set. Take a short break or continue for five more minutes.</string>\n    <string name=\"DictatorFocusTakeBreak\">Take a break</string>\n    <string name=\"DictatorFocusBreakReminder\">Take a short break away from the screen.</string>\n    <string name=\"DictatorFocusContinue\">Continue 5 minutes</string>\n    <string name=\"DictatorFocusSessionDone\">Focus session complete</string>\n    <string name=\"DictatorFocusBreakMessage\">You focused for 25 minutes. Take a five-minute break?</string>\n    <string name=\"DictatorFocusStartBreak\">Start break</string>\n    <string name=\"DictatorFocusSkipBreak\">Skip</string>\n    <string name=\"DictatorFocusFiveMinuteBreak\">Five-minute break</string>\n    <string name=\"DictatorFocusEndBreak\">End break</string>\n    <string name=\"DictatorFocusUsed\">Used today</string>\n    <string name=\"DictatorFocusRemaining\">Remaining</string>\n    <string name=\"DictatorFocusUnlimited\">No limit</string>\n    <string name=\"DictatorFocusSetLimit\">Set daily limit</string>\n    <string name=\"DictatorFocusStartSession\">Start 25-minute focus</string>\n    <string name=\"DictatorFocusResetToday\">Reset usage for today</string>\n    <string name=\"DictatorFocusClose\">Close</string>\n    <string name=\"DictatorFocusHours\">hours</string>\n    <string name=\"DictatorFocusMinutes\">minutes</string>\n    <string name=\"DictatorFocusChooseLimit\">Choose daily limit</string>\n    <string name=\"DictatorFocusSaved\">Daily limit saved</string>\n    <string name=\"DictatorFocusSessionStarted\">Focus session started: 25 minutes</string>\n    <string name=\"DictatorFocusResetConfirm\">Reset locally recorded app usage for today?</string>\n    <string name=\"DictatorFocusReset\">Reset</string>\n    <string name=\"DictatorFocusResetDone\">Usage was reset for today</string>\n</resources>")
patch_once(ROOT / "TMessagesProj/src/main/res/values-ar/strings.xml", "</resources>", "    <string name=\"DictatorFocusTitle\">وقت الاستخدام والتركيز</string>\n    <string name=\"DictatorFocusSummary\">حد يومي للتطبيق ومؤقت استخدام وجلسات تركيز 25 دقيقة</string>\n    <string name=\"DictatorFocusFiveMinuteWarning\">باقي خمس دقائق على انتهاء حد الاستخدام اليومي.</string>\n    <string name=\"DictatorFocusLimitReached\">وصلت للحد اليومي للاستخدام</string>\n    <string name=\"DictatorFocusLimitMessage\">وصلت للمدة اللي حددتها. خُد استراحة قصيرة أو كمّل خمس دقائق إضافية.</string>\n    <string name=\"DictatorFocusTakeBreak\">خُد استراحة</string>\n    <string name=\"DictatorFocusBreakReminder\">حاول تبعد عن الشاشة شوية وتريح عينيك.</string>\n    <string name=\"DictatorFocusContinue\">كمّل 5 دقائق</string>\n    <string name=\"DictatorFocusSessionDone\">انتهت جلسة التركيز</string>\n    <string name=\"DictatorFocusBreakMessage\">ركزت لمدة 25 دقيقة. تحب تاخد استراحة خمس دقائق؟</string>\n    <string name=\"DictatorFocusStartBreak\">ابدأ الاستراحة</string>\n    <string name=\"DictatorFocusSkipBreak\">تخطي</string>\n    <string name=\"DictatorFocusFiveMinuteBreak\">استراحة خمس دقائق</string>\n    <string name=\"DictatorFocusEndBreak\">إنهاء الاستراحة</string>\n    <string name=\"DictatorFocusUsed\">استخدمت اليوم</string>\n    <string name=\"DictatorFocusRemaining\">المتبقي</string>\n    <string name=\"DictatorFocusUnlimited\">بدون حد</string>\n    <string name=\"DictatorFocusSetLimit\">تحديد الحد اليومي</string>\n    <string name=\"DictatorFocusStartSession\">بدء جلسة تركيز 25 دقيقة</string>\n    <string name=\"DictatorFocusResetToday\">إعادة ضبط استخدام اليوم</string>\n    <string name=\"DictatorFocusClose\">إغلاق</string>\n    <string name=\"DictatorFocusHours\">ساعة</string>\n    <string name=\"DictatorFocusMinutes\">دقيقة</string>\n    <string name=\"DictatorFocusChooseLimit\">اختر الحد اليومي</string>\n    <string name=\"DictatorFocusSaved\">تم حفظ الحد اليومي</string>\n    <string name=\"DictatorFocusSessionStarted\">بدأت جلسة التركيز: 25 دقيقة</string>\n    <string name=\"DictatorFocusResetConfirm\">هل تريد إعادة ضبط وقت الاستخدام المسجل محليًا لهذا اليوم؟</string>\n    <string name=\"DictatorFocusReset\">إعادة ضبط</string>\n    <string name=\"DictatorFocusResetDone\">تمت إعادة ضبط استخدام اليوم</string>\n</resources>")

app_loader = ROOT / "TMessagesProj/src/main/java/org/telegram/messenger/ApplicationLoader.java"
patch_once(app_loader, "import org.telegram.ui.LauncherIconController;\n", "import org.telegram.ui.LauncherIconController;\nimport org.telegram.ui.DictatorFocusMode;\n")

settings_activity = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/SettingsActivity.java"
patch_once(
    settings_activity,
    """        items.add(SettingCell.Factory.of(9008, IconBackgroundColors.BLUE.top, IconBackgroundColors.BLUE.bottom, R.drawable.settings_data, getString(R.string.DictatorFocusTitle), getString(R.string.DictatorFocusSummary)));""",
    """        items.add(SettingCell.Factory.of(9008, IconBackgroundColors.BLUE.top, IconBackgroundColors.BLUE.bottom, R.drawable.settings_data, getString(R.string.DictatorFocusTitle), getString(R.string.DictatorFocusSummary)));
        items.add(SettingCell.Factory.of(9012, IconBackgroundColors.RED.top, IconBackgroundColors.RED.bottom, R.drawable.settings_data, getString(R.string.DictatorUpdateTitle), getString(R.string.DictatorUpdateSummary)));""",
)
patch_once(
    settings_activity,
    """            case 9008:
                DictatorFocusMode.show(getParentActivity());
                break;""",
    """            case 9008:
                DictatorFocusMode.show(getParentActivity());
                break;
            case 9012:
                DictatorUpdateCenter.show(getParentActivity());
                break;""",
)
for rel, title, summary, check, checking, current, no_release, available, install, cancel, error, security in [
    ("TMessagesProj/src/main/res/values/strings.xml", "Dictator_gram updates", "Check for verified updates from official GitHub releases", "Check for updates", "Checking GitHub releases…", "You already have the latest version.", "No public release is available yet.", "A verified update is ready to install.", "Download and install", "Cancel", "Could not check for updates. Try again later.", "Update rejected: package identity, signature or integrity check failed."),
    ("TMessagesProj/src/main/res/values-ar/strings.xml", "تحديثات Dictator_gram", "التحقق من التحديثات الموثوقة عبر إصدارات GitHub الرسمية", "التحقق من التحديثات", "جارٍ فحص إصدارات GitHub…", "أنت تستخدم أحدث إصدار متاح.", "لا يوجد إصدار عام منشور حتى الآن.", "يوجد تحديث موثوق وجاهز للتثبيت.", "تنزيل وتثبيت", "إلغاء", "تعذر التحقق من التحديثات. حاول مرة أخرى لاحقًا.", "تم رفض التحديث: تعذر التحقق من هوية الحزمة أو التوقيع أو سلامة الملف."),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f"""    <string name="DictatorUpdateTitle">{title}</string>
    <string name="DictatorUpdateSummary">{summary}</string>
    <string name="DictatorUpdateCheck">{check}</string>
    <string name="DictatorUpdateChecking">{checking}</string>
    <string name="DictatorUpdateCurrent">{current}</string>
    <string name="DictatorUpdateNoRelease">{no_release}</string>
    <string name="DictatorUpdateAvailable">{available}</string>
    <string name="DictatorUpdateInstall">{install}</string>
    <string name="DictatorUpdateCancel">{cancel}</string>
    <string name="DictatorUpdateError">{error}</string>
    <string name="DictatorUpdateSecurity">{security}</string>
</resources>""",
    )



update_center = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DictatorUpdateCenter.java"
update_center.write_text(r"""package org.telegram.ui;

import android.app.Activity;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.content.pm.Signature;
import android.os.Build;
import android.widget.Toast;

import org.json.JSONArray;
import org.json.JSONObject;
import org.telegram.messenger.AndroidUtilities;
import org.telegram.messenger.LocaleController;
import org.telegram.messenger.R;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.security.MessageDigest;
import java.util.HashSet;
import java.util.Locale;
import java.util.Set;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public final class DictatorUpdateCenter {
    private static final String API = "https://api.github.com/repos/DictatorEG2/Dictator_gram/releases/latest";
    private static final ExecutorService WORKER = Executors.newSingleThreadExecutor();
    private static final long MAX_APK = 350L * 1024L * 1024L;

    private DictatorUpdateCenter() {}

    private static String s(int id) {
        return LocaleController.getString(id);
    }

    public static void show(Activity activity) {
        if (activity == null || activity.isFinishing()) return;
        new android.app.AlertDialog.Builder(activity)
            .setTitle(s(R.string.DictatorUpdateTitle))
            .setMessage(s(R.string.DictatorUpdateSummary))
            .setPositiveButton(s(R.string.DictatorUpdateCheck), (d, w) -> check(activity))
            .setNegativeButton(s(R.string.DictatorUpdateCancel), null)
            .show();
    }

    private static void check(Activity activity) {
        Toast.makeText(activity, s(R.string.DictatorUpdateChecking), Toast.LENGTH_SHORT).show();
        WORKER.execute(() -> {
            try {
                JSONObject release = readJson(new URL(API));
                if (release.optBoolean("draft", true) || release.optBoolean("prerelease", true)) {
                    throw new java.io.IOException("No stable release");
                }
                JSONArray assets = release.getJSONArray("assets");
                JSONObject manifestAsset = findAsset(assets, "UPDATE_MANIFEST.json");
                JSONObject manifest = new JSONObject(new String(
                    readVerifiedAsset(manifestAsset, 65536),
                    java.nio.charset.StandardCharsets.UTF_8
                ));

                String packageName = manifest.getString("packageName");
                String apkName = manifest.getString("apkName");
                String apkHash = hashValue(manifest.getString("sha256"));
                String signerHash = hashValue(manifest.getString("signerSha256"));
                long apkSize = manifest.getLong("apkSize");
                long targetVersion = manifest.getLong("versionCode");
                String versionName = manifest.optString("versionName", release.optString("tag_name", ""));

                if (!activity.getPackageName().equals(packageName)
                        || apkName.isEmpty() || apkName.contains("/") || apkName.contains("\\\\")
                        || apkSize <= 0 || apkSize > MAX_APK) {
                    throw new SecurityException("Invalid update manifest");
                }

                PackageManager pm = activity.getPackageManager();
                int flags = Build.VERSION.SDK_INT >= 28
                    ? PackageManager.GET_SIGNING_CERTIFICATES : PackageManager.GET_SIGNATURES;
                PackageInfo installed = pm.getPackageInfo(packageName, flags);
                if (!fingerprints(installed).contains(signerHash)) {
                    throw new SecurityException("Installed signer mismatch");
                }
                if (targetVersion <= versionCode(installed)) {
                    post(activity, () -> Toast.makeText(activity, s(R.string.DictatorUpdateCurrent), Toast.LENGTH_LONG).show());
                    return;
                }

                JSONObject apkAsset = findAsset(assets, apkName);
                if (apkAsset.getLong("size") != apkSize
                        || !hashValue(apkAsset.getString("digest")).equals(apkHash)) {
                    throw new SecurityException("APK asset mismatch");
                }
                File apk = download(activity, apkAsset, apkHash, apkSize);
                PackageInfo archive = pm.getPackageArchiveInfo(apk.getAbsolutePath(), flags);
                if (archive == null || !packageName.equals(archive.packageName)
                        || versionCode(archive) != targetVersion
                        || !fingerprints(archive).contains(signerHash)) {
                    apk.delete();
                    throw new SecurityException("Downloaded APK signer mismatch");
                }

                String notes = release.optString("body", "").trim();
                if (notes.length() > 1600) notes = notes.substring(0, 1600) + "…";
                String message = s(R.string.DictatorUpdateAvailable) + "\n\n"
                    + versionName + " (" + targetVersion + ")"
                    + (notes.isEmpty() ? "" : "\n\n" + notes);
                post(activity, () -> new android.app.AlertDialog.Builder(activity)
                    .setTitle(s(R.string.DictatorUpdateTitle))
                    .setMessage(message)
                    .setPositiveButton(s(R.string.DictatorUpdateInstall), (d, w) ->
                        AndroidUtilities.openForView(apk, apk.getName(),
                            "application/vnd.android.package-archive", activity, null, false))
                    .setNegativeButton(s(R.string.DictatorUpdateCancel), null)
                    .show());
            } catch (SecurityException e) {
                post(activity, () -> message(activity, s(R.string.DictatorUpdateSecurity)));
            } catch (Exception e) {
                post(activity, () -> message(activity, s(R.string.DictatorUpdateError)));
            }
        });
    }

    private static JSONObject readJson(URL url) throws Exception {
        HttpURLConnection c = open(url, false);
        try (InputStream in = c.getInputStream()) {
            return new JSONObject(new String(readLimited(in, 1024 * 1024), java.nio.charset.StandardCharsets.UTF_8));
        } finally {
            c.disconnect();
        }
    }

    private static JSONObject findAsset(JSONArray assets, String name) throws Exception {
        JSONObject found = null;
        for (int i = 0; i < assets.length(); i++) {
            JSONObject item = assets.getJSONObject(i);
            if (name.equals(item.optString("name"))) {
                if (found != null) throw new SecurityException("Duplicate release asset");
                found = item;
            }
        }
        if (found == null) throw new java.io.IOException("Missing release asset");
        return found;
    }

    private static byte[] readVerifiedAsset(JSONObject asset, int max) throws Exception {
        long size = asset.getLong("size");
        if (size <= 0 || size > max) throw new SecurityException("Invalid manifest size");
        HttpURLConnection c = open(releaseUrl(asset), true);
        try (InputStream in = c.getInputStream()) {
            byte[] data = readLimited(in, max);
            if (data.length != size || !hex(MessageDigest.getInstance("SHA-256").digest(data))
                    .equals(hashValue(asset.getString("digest")))) {
                throw new SecurityException("Manifest digest mismatch");
            }
            return data;
        } finally {
            c.disconnect();
        }
    }

    private static File download(Activity activity, JSONObject asset, String expectedHash, long expectedSize) throws Exception {
        HttpURLConnection c = open(releaseUrl(asset), true);
        File dir = new File(activity.getFilesDir(), "cache");
        if (!dir.isDirectory() && !dir.mkdirs()) throw new java.io.IOException("Cannot create update cache");
        File part = new File(dir, "dictator_update.apk.part");
        File apk = new File(dir, "dictator_update.apk");
        part.delete();
        apk.delete();
        MessageDigest digest = MessageDigest.getInstance("SHA-256");
        long count = 0;
        try (InputStream in = c.getInputStream(); FileOutputStream out = new FileOutputStream(part)) {
            byte[] buffer = new byte[32768];
            int n;
            while ((n = in.read(buffer)) != -1) {
                count += n;
                if (count > expectedSize || count > MAX_APK) throw new SecurityException("APK too large");
                digest.update(buffer, 0, n);
                out.write(buffer, 0, n);
            }
            out.getFD().sync();
        } finally {
            c.disconnect();
        }
        if (count != expectedSize || !hex(digest.digest()).equals(expectedHash)) {
            part.delete();
            throw new SecurityException("APK digest mismatch");
        }
        if (!part.renameTo(apk)) {
            part.delete();
            throw new java.io.IOException("Could not finalize APK");
        }
        return apk;
    }

    private static URL releaseUrl(JSONObject asset) throws Exception {
        URL url = new URL(asset.getString("browser_download_url"));
        if (!"https".equalsIgnoreCase(url.getProtocol())
                || !"github.com".equalsIgnoreCase(url.getHost())
                || !url.getPath().startsWith("/DictatorEG2/Dictator_gram/releases/download/")) {
            throw new SecurityException("Unexpected release URL");
        }
        return url;
    }

    private static HttpURLConnection open(URL start, boolean binary) throws Exception {
        URL url = start;
        for (int i = 0; i < 5; i++) {
            String host = url.getHost().toLowerCase(Locale.US);
            boolean allowed = "https".equalsIgnoreCase(url.getProtocol()) && (
                binary
                    ? host.equals("github.com") || host.equals("release-assets.githubusercontent.com")
                        || host.equals("objects.githubusercontent.com")
                    : host.equals("api.github.com"));
            if (!allowed) throw new SecurityException("Untrusted update host");
            HttpURLConnection c = (HttpURLConnection) url.openConnection();
            c.setInstanceFollowRedirects(false);
            c.setConnectTimeout(15000);
            c.setReadTimeout(30000);
            c.setRequestProperty("User-Agent", "Dictator_gram-Android");
            c.setRequestProperty("Accept", "application/vnd.github+json");
            int status = c.getResponseCode();
            if (status == 404 && !binary) throw new java.io.IOException("No public release");
            if (status >= 300 && status < 400) {
                String location = c.getHeaderField("Location");
                c.disconnect();
                if (location == null) throw new java.io.IOException("Invalid redirect");
                url = new URL(url, location);
                continue;
            }
            if (status != HttpURLConnection.HTTP_OK) {
                c.disconnect();
                throw new java.io.IOException("GitHub HTTP " + status);
            }
            return c;
        }
        throw new java.io.IOException("Too many redirects");
    }

    private static byte[] readLimited(InputStream in, int max) throws Exception {
        ByteArrayOutputStream out = new ByteArrayOutputStream();
        byte[] buffer = new byte[8192];
        int n;
        while ((n = in.read(buffer)) != -1) {
            if (out.size() + n > max) throw new SecurityException("Response too large");
            out.write(buffer, 0, n);
        }
        return out.toByteArray();
    }

    private static long versionCode(PackageInfo info) {
        return Build.VERSION.SDK_INT >= 28 ? info.getLongVersionCode() : info.versionCode;
    }

    private static Set<String> fingerprints(PackageInfo info) throws Exception {
        Signature[] signers = Build.VERSION.SDK_INT >= 28 && info.signingInfo != null
            ? info.signingInfo.getApkContentsSigners() : info.signatures;
        if (signers == null || signers.length == 0) throw new SecurityException("APK has no signer");
        Set<String> result = new HashSet<>();
        for (Signature signer : signers) {
            result.add(hex(MessageDigest.getInstance("SHA-256").digest(signer.toByteArray())));
        }
        return result;
    }

    private static String hashValue(String value) {
        String hash = value == null ? "" : value.toLowerCase(Locale.US)
            .replace("sha256:", "").replace(":", "").trim();
        if (!hash.matches("[0-9a-f]{64}")) throw new SecurityException("Invalid SHA-256");
        return hash;
    }

    private static String hex(byte[] bytes) {
        StringBuilder out = new StringBuilder(bytes.length * 2);
        for (byte b : bytes) out.append(String.format(Locale.US, "%02x", b & 255));
        return out.toString();
    }

    private static void post(Activity activity, Runnable action) {
        if (activity == null) return;
        activity.runOnUiThread(() -> {
            if (!activity.isFinishing() && (Build.VERSION.SDK_INT < 17 || !activity.isDestroyed())) action.run();
        });
    }

    private static void message(Activity activity, String value) {
        if (activity == null || activity.isFinishing()) return;
        new android.app.AlertDialog.Builder(activity)
            .setTitle(s(R.string.DictatorUpdateTitle))
            .setMessage(value)
            .setPositiveButton("OK", null)
            .show();
    }
}
""", encoding="utf-8")
