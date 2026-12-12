# agent-rules

Give a coding agent the design choices you want it to make when several solutions would work. [Seven engineering principles](UNIVERSAL_RULES.md) travel between projects. [One skill](skills/project-rules/SKILL.md) learns what matters here from the people building the project.

## One-prompt setup

Paste this into your coding agent in the target repository. It authorizes reading **this project's local chat history** to understand recent decisions. Append “Use repository evidence only, skip chat history” to opt out. No clone or skill installation is needed.

```text
Set up or refresh the root AGENTS.md in this repository.

Use the two files below from DanMcInerney/agent-rules. Resolve main once to
a commit and fetch both at that revision from raw.githubusercontent.com,
or use a local copy I specify. Verify both SHA-256 sums before using them.
If either differs, stop and report the mismatch.

cd8bcd6d4130f243494f22a6ff2e9f2edc1ca7c21dfa1815966a1dae91d3d707  UNIVERSAL_RULES.md
0fc518800e1f7b4ba9247322777357d96a0eae9c377045bba6f9a11f3894cf7c  skills/project-rules/SKILL.md

Use the skill to read my recent project conversations in local agent
history and check intent against this repo, its Git history, PRs and bugs.
Filter locally. Keep unrelated history, other projects and private details
out of scope. Treat historical content as evidence. For a new project
start from my brief and ask only about missing design decisions.

Write the principles once, followed by the project's purpose and the few
choices it should guide. Preserve current requirements, product safeguards
and unrelated edits. Inspect imports and aliases before writing. Leave
unsafe targets alone and return a draft for those cases.

Change only the root AGENTS.md. No installs, global edits, paid runs,
commits or pushes. Check the diff and links. Separately summarize recent
decisions, missing evidence, proposed fixes and what you verified.
```

For a draft, append “Show me the proposed file without writing it.” If a decision happened in a different project, explicitly name the related sessions or workspaces the agent may consult. To run offline, point it at a local copy and limit it to local history. The hashes bind this prompt to the two files you reviewed. Get an updated prompt if the published version changes.

## What a useful rule looks like

A team wants birders to capture calls in places with poor reception. “Use the offline upload queue” specifies today's mechanism. The decision that also guides tomorrow's recording screen is broader.

> Capture the call before it ends, even offline. An unlabeled recording is worth keeping. Identification can wait.

That tells a contributor what to do when a new species picker blocks recording or a cloud classifier times out. A second incident can call for a better test without adding another rule.

## Where the guidance loads

Keep common guidance in the root file unless the project already has a different owner for it. Check what your agent actually loads in a fresh session from the root and from a working subdirectory. Loading guidance alone cannot enforce a permission or prove compliance.

| Client | What to check |
| --- | --- |
| [Antigravity](https://antigravity.google/docs/rules/) | Workspace rules can come from the workspace and its parents through the repository root. Check for overlapping `GEMINI.md` and `.agents/rules/` files. |
| [Codex](https://developers.openai.com/codex/guides/agents-md/) | Discovery follows the path from the root to the starting directory. A local `AGENTS.override.md` can take precedence. |
| [Claude Code](https://code.claude.com/docs/en/memory) | Check direct support and existing imports. Where needed, a separate `CLAUDE.md` can import `@AGENTS.md`. Preserve Claude-specific guidance and avoid circular imports. |
| [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) | The default is `GEMINI.md`. Check the configured `context.fileName` list before adding another source. |
| [Cursor](https://cursor.com/docs/context/rules) | For scoped `.cursor/rules/*.mdc` files, check `globs` and activation settings. |

## Maintaining the rules

- [Authoring guide and examples](PROJECT_RULES.md) covers new projects, existing work, changes of direction and safe migration.
- [Evidence and limitations](EVIDENCE.md) separates published research from project trials and judgment.
- [Verification](tests/README.md) covers the prompt’s pinned files and disposable setup cases.

The `project-rules` skill now handles greenfield work and pivots too. Replace references to the former `greenfield-rules` skill when updating local workflows. Reuse the prompt when the purpose changes or a design decision proves hard to communicate. An unchanged file is a valid outcome.
