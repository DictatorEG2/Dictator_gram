# Dictator Gram — project agent instructions

Follow the shared Dictator engineering workflow and the central [Dictator_Tools- toolkit](https://github.com/DictatorEG-coder/Dictator_Tools-). Reuse its DUCS prompts and focused skills when relevant. DUCS slash aliases are prompt-library conventions, not native commands.

## Project invariants
- Repository: DictatorEG2/Dictator_gram.
- Development branch: feature/full-approved-scope; keep main untouched.
- Pinned Telegram Android source: 4a0740dc2a41e53bbb563eee9dafdcf3999bb8d7.
- Approved account capacity: seven slots across Java and native JNI. Never change only one side of the Java/C++ capacity.
- Preserve each Telegram account's independent session, preferences, controller state, and local data.
- Do not add Firebase or notification features. Do not add paid infrastructure, R2, VPS, or new paid services.
- Do not alter signing keys or release-signing configuration without explicit approval.
- Preserve the approved feature scope in APPROVED_FEATURES.md and update PROJECT_STATE.md and AUDIT.md with evidence.

## Engineering workflow
- Inspect the pinned source and overlay anchors before modifying code.
- Make guarded, reversible overlay changes; fail closed if an upstream anchor changes.
- Use the shared dictator-project-workflow, DUCS architecture/performance, code-review, and test-engineer skills where relevant.
- Run Python syntax, pristine-source restore, pinned SHA verification, overlay application, and overlay verifier checks.
- Attempt Java/Gradle and native compilation only when the configured environment and secrets permit; report missing prerequisites honestly.
- Distinguish source implementation, overlay validation, compilation, APK creation, emulator tests, and physical-device tests.
- Do not claim unrun checks passed. Never commit tokens, API hashes, signing material, or private data.
