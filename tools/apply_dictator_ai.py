#!/usr/bin/env python3
"""Apply the first functional Dictator AI module to the pinned Telegram source.

The assistant accepts only text deliberately typed or pasted into its own prompt.
It never reads Telegram chats, messages, contacts, sessions, or media.
Provider configuration is user-supplied, HTTPS-only, and encrypted at rest.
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


settings = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/SettingsActivity.java"
patch_once(
    settings,
    """        items.add(SettingCell.Factory.of(9002, IconBackgroundColors.RED.top, IconBackgroundColors.RED.bottom, R.drawable.msg_delete, getString(R.string.DictatorHubDeleteAccount), getString(R.string.DictatorHubDeleteAccountInfo)));

        items.add(UItem.asShadow(null));
""",
    """        items.add(SettingCell.Factory.of(9002, IconBackgroundColors.RED.top, IconBackgroundColors.RED.bottom, R.drawable.msg_delete, getString(R.string.DictatorHubDeleteAccount), getString(R.string.DictatorHubDeleteAccountInfo)));
        items.add(SettingCell.Factory.of(9003, IconBackgroundColors.BLUE.top, IconBackgroundColors.BLUE.bottom, R.drawable.settings_data, getString(R.string.DictatorAITitle), getString(R.string.DictatorAIInfo)));

        items.add(UItem.asShadow(null));
""",
)
patch_once(
    settings,
    """            case 9002:
                DictatorHub.showDeleteAccount(getParentActivity());
                break;

            case 11:
""",
    """            case 9002:
                DictatorHub.showDeleteAccount(getParentActivity());
                break;
            case 9003:
                DictatorAI.show(getParentActivity());
                break;

            case 11:
""",
)

for rel, title, info, configure, ask, endpoint, model, api_key, save, prompt, send, cancel, sending, error, privacy, copy in [
    ("TMessagesProj/src/main/res/values/strings.xml",
     "Dictator AI", "Optional AI assistant for text you explicitly provide",
     "Configure provider", "New request", "HTTPS API endpoint", "Model name", "API key",
     "Save securely", "Write or paste your own text here", "Send request", "Cancel",
     "Sending…", "AI request failed", "Only text you submit here is sent to your selected provider. Telegram chats are not accessed.", "Copy response"),
    ("TMessagesProj/src/main/res/values-ar/strings.xml",
     "Dictator AI", "مساعد اختياري للنصوص التي تدخلها بنفسك",
     "إعداد مزود الذكاء الاصطناعي", "طلب جديد", "رابط واجهة HTTPS", "اسم النموذج", "مفتاح API",
     "حفظ بشكل آمن", "اكتب أو الصق النص بنفسك هنا", "إرسال الطلب", "إلغاء",
     "جارٍ الإرسال…", "فشل طلب الذكاء الاصطناعي", "يُرسل فقط النص الذي تختاره هنا إلى المزود الذي تحدده. لا يتم الوصول إلى محادثات تيليجرام.", "نسخ الرد"),
]:
    patch_once(
        ROOT / rel,
        "</resources>",
        f"""    <string name="DictatorAITitle">{title}</string>
    <string name="DictatorAIInfo">{info}</string>
    <string name="DictatorAIConfigure">{configure}</string>
    <string name="DictatorAIAsk">{ask}</string>
    <string name="DictatorAIEndpoint">{endpoint}</string>
    <string name="DictatorAIModel">{model}</string>
    <string name="DictatorAIKey">{api_key}</string>
    <string name="DictatorAISave">{save}</string>
    <string name="DictatorAIPrompt">{prompt}</string>
    <string name="DictatorAISend">{send}</string>
    <string name="DictatorAICancel">{cancel}</string>
    <string name="DictatorAISending">{sending}</string>
    <string name="DictatorAIError">{error}</string>
    <string name="DictatorAIPrivacy">{privacy}</string>
    <string name="DictatorAICopy">{copy}</string>
</resources>""",
    )

ai = ROOT / "TMessagesProj/src/main/java/org/telegram/ui/DictatorAI.java"
ai.write_text(r"""/*
 * Dictator AI — user-directed, provider-neutral assistant.
 *
 * Privacy boundary:
 * - This screen only sends text explicitly entered into its own prompt.
 * - It does not access Telegram chats, messages, contacts, media, or sessions.
 * - No provider key or endpoint is embedded in the APK.
 * - Provider settings are encrypted with an Android Keystore AES-GCM key.
 * - Requests require an HTTPS endpoint and an explicit Send action.
 */
package org.telegram.ui;

import android.app.AlertDialog;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.SharedPreferences;
import android.os.Handler;
import android.os.Looper;
import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import android.text.InputType;
import android.view.ViewGroup;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.Toast;

import android.util.Base64;

import org.json.JSONArray;
import org.json.JSONObject;
import org.telegram.messenger.LocaleController;
import org.telegram.messenger.R;

import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.security.KeyStore;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

import javax.crypto.Cipher;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.spec.GCMParameterSpec;

public final class DictatorAI {
    private static final String PREFS = "dictator_ai_secure";
    private static final String KEY_ALIAS = "dictator_ai_config_key_v1";
    private static final String CONFIG = "encrypted_provider_config";
    private static final int TAG_BITS = 128;
    private static final ExecutorService EXECUTOR = Executors.newSingleThreadExecutor();
    private static final Handler MAIN = new Handler(Looper.getMainLooper());

    private DictatorAI() {}

    private static String s(int id) {
        return LocaleController.getString(id);
    }

    public static void show(Context context) {
        if (context == null) return;
        new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorAITitle))
            .setMessage(s(R.string.DictatorAIPrivacy))
            .setPositiveButton(s(R.string.DictatorAIAsk), (d, w) -> ask(context))
            .setNeutralButton(s(R.string.DictatorAIConfigure), (d, w) -> configure(context))
            .setNegativeButton(s(R.string.DictatorAICancel), null)
            .show();
    }

    private static void configure(Context context) {
        LinearLayout layout = new LinearLayout(context);
        layout.setOrientation(LinearLayout.VERTICAL);
        int pad = dp(context, 18);
        layout.setPadding(pad, pad, pad, 0);

        EditText endpoint = field(context, s(R.string.DictatorAIEndpoint), false);
        EditText model = field(context, s(R.string.DictatorAIModel), false);
        EditText key = field(context, s(R.string.DictatorAIKey), true);
        key.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_PASSWORD);
        layout.addView(endpoint, matchWrap());
        layout.addView(model, matchWrap());
        layout.addView(key, matchWrap());

        JSONObject saved = loadConfig(context);
        if (saved != null) {
            endpoint.setText(saved.optString("endpoint", ""));
            model.setText(saved.optString("model", ""));
        }

        new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorAIConfigure))
            .setView(layout)
            .setPositiveButton(s(R.string.DictatorAISave), (d, w) -> {
                String url = endpoint.getText().toString().trim();
                String modelName = model.getText().toString().trim();
                String apiKey = key.getText().toString().trim();
                if (!validEndpoint(url) || modelName.isEmpty() || (apiKey.isEmpty() && (saved == null || saved.optString("key", "").isEmpty()))) {
                    Toast.makeText(context, s(R.string.DictatorAIError), Toast.LENGTH_LONG).show();
                    return;
                }
                try {
                    JSONObject config = new JSONObject();
                    config.put("endpoint", url);
                    config.put("model", modelName);
                    config.put("key", apiKey.isEmpty() && saved != null ? saved.optString("key", "") : apiKey);
                    saveConfig(context, config);
                    Toast.makeText(context, s(R.string.DictatorAISave), Toast.LENGTH_SHORT).show();
                } catch (Exception e) {
                    Toast.makeText(context, s(R.string.DictatorAIError), Toast.LENGTH_LONG).show();
                }
            })
            .setNegativeButton(s(R.string.DictatorAICancel), null)
            .show();
    }

    private static void ask(Context context) {
        JSONObject config = loadConfig(context);
        if (config == null || !validEndpoint(config.optString("endpoint", ""))
            || config.optString("model", "").isEmpty() || config.optString("key", "").isEmpty()) {
            new AlertDialog.Builder(context)
                .setTitle(s(R.string.DictatorAIConfigure))
                .setMessage(s(R.string.DictatorAIInfo))
                .setPositiveButton(s(R.string.DictatorAIConfigure), (d, w) -> configure(context))
                .setNegativeButton(s(R.string.DictatorAICancel), null)
                .show();
            return;
        }

        EditText prompt = field(context, s(R.string.DictatorAIPrompt), false);
        prompt.setMinLines(5);
        prompt.setMaxLines(10);
        prompt.setGravity(android.view.Gravity.TOP | android.view.Gravity.START);
        prompt.setInputType(InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_FLAG_MULTI_LINE
            | InputType.TYPE_TEXT_FLAG_CAP_SENTENCES);
        new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorAIAsk))
            .setMessage(s(R.string.DictatorAIPrivacy) + "\n\nProvider: " + config.optString("endpoint"))
            .setView(prompt)
            .setPositiveButton(s(R.string.DictatorAISend), (d, w) -> {
                String text = prompt.getText().toString().trim();
                if (text.isEmpty()) return;
                if (text.length() > 24000) {
                    Toast.makeText(context, s(R.string.DictatorAIError), Toast.LENGTH_LONG).show();
                    return;
                }
                send(context, config, text);
            })
            .setNegativeButton(s(R.string.DictatorAICancel), null)
            .show();
    }

    private static void send(Context context, JSONObject config, String prompt) {
        final AlertDialog progress = new AlertDialog.Builder(context)
            .setTitle(s(R.string.DictatorAITitle))
            .setView(new ProgressBar(context))
            .setCancelable(false)
            .create();
        progress.show();

        EXECUTOR.execute(() -> {
            String answer = null;
            String failure = null;
            try {
                answer = request(config, prompt);
            } catch (Exception e) {
                failure = e.getMessage() == null ? "Request failed" : e.getMessage();
            }
            final String result = answer;
            final String error = failure;
            MAIN.post(() -> {
                if (progress.isShowing()) progress.dismiss();
                if (result != null) {
                    EditText output = field(context, "Dictator AI", false);
                    output.setText(result);
                    output.setKeyListener(null);
                    output.setTextIsSelectable(true);
                    new AlertDialog.Builder(context)
                        .setTitle(s(R.string.DictatorAITitle))
                        .setView(output)
                        .setPositiveButton(s(R.string.DictatorAICopy), (d, w) -> {
                            ClipboardManager clipboard = (ClipboardManager) context.getSystemService(Context.CLIPBOARD_SERVICE);
                            if (clipboard != null) {
                                clipboard.setPrimaryClip(ClipData.newPlainText("Dictator AI response", result));
                                Toast.makeText(context, s(R.string.DictatorAICopy), Toast.LENGTH_SHORT).show();
                            }
                        })
                        .setNegativeButton("OK", null)
                        .show();
                } else {
                    Toast.makeText(context, s(R.string.DictatorAIError) + ": " + safeError(error), Toast.LENGTH_LONG).show();
                }
            });
        });
    }

    private static String request(JSONObject config, String prompt) throws Exception {
        String base = config.getString("endpoint").trim();
        String target = base.endsWith("/") ? base + "chat/completions" : base + "/chat/completions";
        URL url = new URL(target);
        if (!"https".equalsIgnoreCase(url.getProtocol())) throw new IllegalArgumentException("HTTPS required");

        JSONObject system = new JSONObject();
        system.put("role", "system");
        system.put("content", "You are Dictator AI, a helpful assistant. Only process the user-provided prompt. Do not request or assume access to Telegram chats, messages, contacts, or account data.");

        JSONObject user = new JSONObject();
        user.put("role", "user");
        user.put("content", prompt);

        JSONArray messages = new JSONArray();
        messages.put(system);
        messages.put(user);

        JSONObject payload = new JSONObject();
        payload.put("model", config.getString("model"));
        payload.put("messages", messages);

        HttpURLConnection connection = (HttpURLConnection) url.openConnection();
        try {
            connection.setRequestMethod("POST");
            connection.setInstanceFollowRedirects(false);
            connection.setUseCaches(false);
            connection.setConnectTimeout(15000);
            connection.setReadTimeout(45000);
            connection.setDoOutput(true);
            connection.setRequestProperty("Content-Type", "application/json; charset=utf-8");
            connection.setRequestProperty("Accept", "application/json");
            connection.setRequestProperty("Authorization", "Bearer " + config.getString("key"));
            byte[] bytes = payload.toString().getBytes(StandardCharsets.UTF_8);
            connection.setFixedLengthStreamingMode(bytes.length);
            try (OutputStream out = connection.getOutputStream()) { out.write(bytes); }

            int status = connection.getResponseCode();
            InputStream stream = status >= 200 && status < 300 ? connection.getInputStream() : connection.getErrorStream();
            String body = readAll(stream);
            if (status < 200 || status >= 300) throw new IllegalStateException("Provider HTTP " + status);
            JSONObject response = new JSONObject(body);
            return response.getJSONArray("choices").getJSONObject(0)
                .getJSONObject("message").getString("content");
        } finally {
            connection.disconnect();
        }
    }

    private static String readAll(InputStream stream) throws Exception {
        if (stream == null) return "";
        StringBuilder result = new StringBuilder();
        try (BufferedReader reader = new BufferedReader(new InputStreamReader(stream, StandardCharsets.UTF_8))) {
            String line;
            while ((line = reader.readLine()) != null) {
                result.append(line);
                if (result.length() > 1000000) throw new IllegalStateException("Provider response too large");
            }
        }
        return result.toString();
    }

    private static boolean validEndpoint(String value) {
        try {
            URL url = new URL(value);
            return "https".equalsIgnoreCase(url.getProtocol()) && url.getHost() != null
                && !url.getHost().isEmpty() && url.getUserInfo() == null
                && url.getQuery() == null && url.getRef() == null;
        } catch (Exception e) {
            return false;
        }
    }

    private static SecretKey key() throws Exception {
        KeyStore store = KeyStore.getInstance("AndroidKeyStore");
        store.load(null);
        if (!store.containsAlias(KEY_ALIAS)) {
            KeyGenerator generator = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore");
            generator.init(new KeyGenParameterSpec.Builder(
                KEY_ALIAS, KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT
            ).setBlockModes(KeyProperties.BLOCK_MODE_GCM)
             .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
             .setRandomizedEncryptionRequired(true).build());
            generator.generateKey();
        }
        return (SecretKey) store.getKey(KEY_ALIAS, null);
    }

    private static void saveConfig(Context context, JSONObject config) throws Exception {
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.ENCRYPT_MODE, key());
        byte[] encrypted = cipher.doFinal(config.toString().getBytes(StandardCharsets.UTF_8));
        String value = Base64.encodeToString(cipher.getIV(), Base64.NO_WRAP) + ":"
            + Base64.encodeToString(encrypted, Base64.NO_WRAP);
        if (!context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(CONFIG, value).commit()) {
            throw new IllegalStateException("Could not persist encrypted provider settings");
        }
    }

    private static JSONObject loadConfig(Context context) {
        try {
            String value = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(CONFIG, null);
            if (value == null) return null;
            String[] parts = value.split(":", 2);
            if (parts.length != 2) return null;
            byte[] iv = Base64.decode(parts[0], Base64.NO_WRAP);
            byte[] data = Base64.decode(parts[1], Base64.NO_WRAP);
            Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
            cipher.init(Cipher.DECRYPT_MODE, key(), new GCMParameterSpec(TAG_BITS, iv));
            return new JSONObject(new String(cipher.doFinal(data), StandardCharsets.UTF_8));
        } catch (Exception e) {
            return null;
        }
    }

    private static EditText field(Context context, String hint, boolean singleLine) {
        EditText input = new EditText(context);
        input.setHint(hint);
        input.setSingleLine(singleLine);
        input.setTextSize(16);
        return input;
    }

    private static LinearLayout.LayoutParams matchWrap() {
        return new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
    }

    private static int dp(Context context, int value) {
        return (int) (value * context.getResources().getDisplayMetrics().density + 0.5f);
    }

    private static String safeError(String error) {
        if (error == null) return "unknown";
        String clean = error.replace('\n', ' ').replace('\r', ' ');
        return clean.length() > 80 ? clean.substring(0, 80) : clean;
    }
}
""", encoding="utf-8")

print("Applied Dictator AI provider-neutral assistant module.")
