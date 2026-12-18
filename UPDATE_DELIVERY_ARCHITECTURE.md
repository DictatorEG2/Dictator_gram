# Dictator_gram — Source retention and update delivery design

**Status:** Approved architecture for implementation planning; not implemented.

## Goals
- Keep the Telegram upstream baseline pinned and reproducible instead of fetching a moving master branch.
- Keep Dictator_gram changes as a reviewable overlay/fork history.
- Avoid needless full APK builds on documentation-only changes.
- Reuse cached source and build dependencies on ephemeral GitHub-hosted runners.
- Deliver verified updates with a full APK fallback and optional exact-base delta packages.

## Source strategy
1. Keep the exact upstream commit recorded in build metadata.
2. Maintain a source mirror/fork or versioned source snapshot under a separate repository boundary, with upstream updates imported deliberately and reviewed.
3. Cache the pinned source checkout keyed by upstream commit, toolchain and submodule revisions. Cache Gradle/Android dependencies separately.
4. On cache hit, restore source and fetch only the required missing commits; on cache miss or invalid cache, perform a clean pinned checkout.
5. GitHub-hosted runners are ephemeral: no workflow may assume that a previous workspace still exists. GitHub cache is an optimization, not the source of truth; it can be evicted.
6. Keep docs-only paths out of APK workflow triggers. Build triggers must include source overlays, app code, build scripts, dependencies and workflow changes.

## Update types
- **Remote config/content pack:** for safe, non-executable configuration or content that can be loaded by the already-installed app. No APK rebuild is needed only when the app already contains a compatible feature reader.
- **Native app update:** Java/Kotlin, Android resources, native libraries, manifest, or dependencies require a newly built and signed Android package.
- **Delta package:** optional optimization from one exact prior APK to one exact target APK. The client checks the installed base SHA-256, downloads the patch, applies it to a temporary file, validates target SHA-256, package identity, version code and signing certificate, then hands the reconstructed APK to Android's installer. Any mismatch, interrupted patch, unsupported version, or verification failure discards the patch and uses the full APK.

## Update manifest
Each release publishes a signed manifest with:
- schema version and release channel;
- package/application ID;
- version code and version name;
- minimum supported version;
- release notes and mandatory/optional flag;
- full APK URL, byte size and SHA-256;
- signing-certificate fingerprint;
- optional delta entries with exact base version/base SHA-256, patch URL/size/SHA-256, and target SHA-256.

The manifest signature must be verified using a public verification key embedded in the app. The private manifest-signing key stays in protected CI secrets. Artifact integrity and Android APK signature are both checked; neither check replaces the other.

## User update flow
1. Check the signed manifest at app startup or manually, with bounded frequency and no notification feature work.
2. Display version, release notes and download size; user selects Update.
3. Download to temporary storage with resume where safe; verify the downloaded artifact.
4. Prefer delta only when the exact base version/hash matches; otherwise fetch the full APK.
5. Reconstruct and verify the target APK; launch Android Package Installer.
6. Preserve app data through same package ID and signing certificate. Handle cancellation and installer failure without deleting the existing app.
7. On next launch, confirm installed version and record success locally. Keep the prior full artifact in the release archive for recovery.

## Hard limits
- A normal Android app cannot guarantee silent installation of its own APK on ordinary consumer devices. The package installer may require user confirmation. Managed/device-owner environments are a separate deployment model and are not assumed.
- A native code change cannot be delivered as a simple remote JSON/config update. It needs a signed package update.
- A delta patch is not a universal replacement for full APK delivery; the base binary must match exactly and a full fallback is mandatory.
- The app cannot safely change its package ID or signing key during an ordinary update. Existing signing material must be preserved.
- No update pipeline is accepted until clean install, in-place upgrade, data preservation, hash/signature validation, patch failure fallback and real-device installer behavior are tested.

## CI regression controls
- Run Python syntax checks for overlay scripts before source checkout/build.
- Pin JDK, Android SDK, NDK, CMake, Gradle wrapper and upstream source revision.
- Record upstream SHA, overlay commit, version code/name, APK SHA-256 and signing fingerprint in build metadata.
- Upload build logs and test reports as artifacts even when the build fails.
- Do not label a successful Gradle compile as a completed feature or accepted release.
