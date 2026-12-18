# Dictator AI Agent — Integration Proposal

**Status:** Planning only. No application code, runtime, provider credentials, or paid service has been added.
**Base:** `feature/full-approved-scope`
**Purpose:** Add Dictator AI inside Dictator_gram without replacing the Telegram client or introducing a mandatory paid dependency.

## Decision

Use a modular AI gateway and provider adapter layer. Keep the AI feature isolated from Telegram chat/session data by default.

Evaluate the open-source `@librechat/agents` runtime as an optional orchestration component. Do not embed the complete LibreChat web application inside the Android APK. The full LibreChat deployment is a separate self-hosted web stack with backend/database requirements; it is not a native Android library and is not a drop-in Cloudflare Worker service.

Repository: https://github.com/LibreChat-AI/LibreChat
Agent runtime: https://github.com/LibreChat-AI/agents
Package: https://www.npmjs.com/package/@librechat/agents

The Agent package is MIT-licensed according to the LibreChat Agents repository metadata. Before adopting it, run a small compatibility proof-of-concept for the selected Node/edge runtime, dependencies, streaming, tool calls, and license notices. If it is not compatible with the chosen low-cost runtime, retain the same adapter contract and implement a smaller native router rather than deploying the full LibreChat stack.

## Target architecture

1. **Dictator_gram Android UI**
   - A dedicated Dictator AI conversation entry.
   - Streaming responses, conversation history, model selector, file/image attachment controls as supported.
   - Clear labels when a provider is unavailable or a free quota is exhausted.

2. **Dictator AI gateway**
   - A small authenticated backend/edge gateway, initially evaluated on Cloudflare Workers.
   - Keeps provider API keys out of the APK.
   - Applies per-user quotas, request-size limits, timeouts, rate limits, redacted logs, and cost ceilings.
   - Never treats a free provider quota as unlimited or guaranteed.
   - Does not proxy arbitrary user-supplied URLs or expose provider credentials.

3. **Agent orchestration**
   - Evaluate `@librechat/agents` as a sidecar/runtime dependency, not as a replacement app UI.
   - Provide a stable internal interface for tool selection, streaming, approvals, cancellation, and bounded subagent/task execution.
   - Only enable tools that have explicit schemas and least-privilege authorization.
   - Require confirmation for consequential actions (publishing, deleting, sending messages, changing account settings, or modifying repositories).

4. **Provider registry and model router**
   - Adapter interface for OpenAI-compatible APIs and provider-specific APIs.
   - Candidate providers: NVIDIA API Catalog/NIM, Hugging Face Inference Providers, OpenRouter free models, and other providers only after current terms/quota checks.
   - Maintain a manually verified capability registry: text, vision, audio, image generation, tool calling, context window, rate limits, region, and current free/paid status.
   - Route by task capability and availability; fallback only to providers with valid credentials and permitted quotas.
   - No scraping or rotating accounts to evade quotas, rate limits, or provider terms.
   - Do not claim that a GitHub model repository itself provides hosted inference; a model requires a real hosted endpoint or separately approved compute.

5. **Storage**
   - Local encrypted conversation history and user-controlled retention initially.
   - No mandatory database service until a real multi-device/cloud-sync requirement is approved.
   - No API keys, Telegram sessions, bot tokens, or Telegram API hashes in client storage or ordinary logs.

## Initial user-visible scope

- General questions and conversational assistance.
- Writing, translation, summarization of user-authored text, and coding help.
- Web research through an explicitly configured search provider.
- User-selected files/images only where the provider and policy allow them.
- Model/provider selection and automatic fallback.
- Local chat history and clear/delete controls.
- Tool execution added incrementally with approval gates.

## Telegram data boundary — mandatory

Telegram's API Terms and Content Licensing terms restrict using data obtained from Telegram to train, fine-tune, validate, benchmark, or otherwise develop, enhance, or deploy AI/ML systems. The Content Licensing terms describe a narrow exception requiring explicit, informed, affirmative, continued consent from every relevant user for the specific content and context.

Therefore:
- Dictator AI must not automatically read, import, index, summarize, classify, translate, transcribe, or send Telegram-originated messages/media to external or local AI models.
- Do not connect AI to Telegram chat history, Saved Messages, groups, channels, or media by default.
- Keep the initial assistant limited to general prompts and content the user independently authors or supplies outside Telegram-originated content, unless authoritative policy clearance is obtained for a specific use case.
- Any future exception requires a separate policy review, precise consent flow, data minimization, and explicit approval before implementation.

Reference: https://core.telegram.org/api/terms
Reference: https://telegram.org/tos/content-licensing

## Free-tier and cost policy

- Free tiers are optional, quota-limited, and may change or be withdrawn.
- No mandatory paid provider, automatic paid fallback, or silent billing.
- Store provider credentials only in server-side secrets.
- Disable a provider when its quota is exhausted; report the reason and try another configured eligible provider.
- Enforce a hard spend limit of zero unless the owner explicitly changes the policy.
- The gateway itself may have platform quotas; verify current Cloudflare plan limits before deployment.

## Explicit non-goals for the first release

- No image generation, video generation, voice generation, or local model downloads in the initial AI release.
- No full LibreChat web UI embedded in the Android app.
- No self-hosted MongoDB/Redis/Meilisearch stack unless a later deployment decision and resources justify it.
- No Telegram chat ingestion or background analysis.
- No paid API, paid hosting, VPS, GPU rental, or mandatory external database.

## Acceptance gates before implementation

1. Confirm Telegram data policy boundary and keep prohibited data paths disabled.
2. Verify the license and exact version of the selected LibreChat Agent package and all transitive dependencies.
3. Prove the orchestration package can run in the chosen backend runtime; test streaming, tool calls, cancellation, and memory use.
4. Verify at least one currently available free provider end-to-end, including quota exhaustion and provider failure.
5. Demonstrate API keys never enter the Android APK or logs.
6. Verify the no-paid-fallback rule and zero-spend guard.
7. Define authentication and per-user abuse/rate controls before exposing the gateway.
8. Keep all changes on a dedicated branch; do not merge to `main` or alter release signing configuration without approval.

## Relationship to existing Dictator_gram scope

This proposal is additive. It does not remove or defer any owner-approved Telegram-client feature in `APPROVED_FEATURES.md`. It does not authorize notification feature work (still excluded), server-side Telegram bypasses, Premium entitlement bypasses, fake reactions, or public-group privacy claims that Telegram's server cannot enforce.

The existing client feature register remains authoritative for multi-account management, stories and local Story Vault, reactions, category tabs/custom lists, Saved Messages organization, blocked-user classification, privacy/security, downloads/storage, search, local library/backup, bot fleet, Control Center, Theme Studio, performance, accessibility/RTL, and pain-point remedies.
