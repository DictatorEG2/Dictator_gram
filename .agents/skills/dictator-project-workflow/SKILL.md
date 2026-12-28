---
name: dictator-project-workflow
description: Reusable inspect-plan-implement-test-security workflow for any Dictator application or shared tooling repository.
---

# Dictator project workflow

Use this skill whenever planning, implementing, reviewing, or testing software in any Dictator project.

## Apply the shared toolkit

1. Identify the application repository and read its local `AGENTS.md`, if present.
2. Consult the central toolkit repository's `README.md`, `docs/TOOLING-STACK.md`, and relevant templates/skills.
3. For reusable task prompts, consult `docs/DUCS/README.md`, resolve the relevant alias in `docs/DUCS/COMMAND-INDEX.md`, and load only the matching command prompt.
4. Reuse tools already available in the current environment. Do not assume a tool is installed merely because it appears in the central toolkit.
5. Route focused work to relevant DUCS skills: code reviewer, authorized security testing, test engineer, secret guardian, model/budget router, design director, architecture/performance, and supply-chain/observability. Load only the skills needed.
5. Keep application code, dependencies, environment configuration, data, and secrets in that application's own repository/environment. The central toolkit stores reusable standards and workflows, not app-specific secrets or production data.

## Workflow

1. **Inspect:** establish the actual language, framework, entry points, data flows, dependencies, scripts, tests, and deployment context. Never infer a stack from the project name.
2. **Plan:** for meaningful work, state the goal, non-goals, files likely to change, risks, and verification plan.
3. **Implement:** make the smallest maintainable and reversible change; follow local conventions and reuse existing dependencies.
4. **Test:** reproduce defects where practical; add/update focused tests; run relevant tests, lint, type checks, and build.
5. **Review security:** trace trust boundaries and authorization; validate scanner findings manually; test only owned or explicitly authorized targets.
6. **Report:** summarize changed files, checks actually run, results, limitations, and any manual action still required.

## Efficiency and secret handling

- Use the least expensive available model/reasoning tier that reliably meets task complexity and risk; escalate selectively and never claim a model switch the host did not confirm.
- Control context and tool usage by retrieving relevant files/ranges, avoiding repeated context, and preserving a concise verified project state.
- Never print or commit tokens, passwords, private keys, cookies, or secret values. Use supported secret injection, redaction, and least privilege.

## Safety constraints

- Never expose secrets or place credentials in source control.
- Never test systems outside the owner's explicit authorization.
- Never run destructive or production-facing security tests by default.
- Do not install a new framework, database, or large dependency set without evidence it is needed.
- Do not claim a tool is installed merely because setup instructions or configuration examples are stored in a repository.
- DUCS aliases are library conventions, not native commands in every AI platform; load the prompt text when needed.
