# AGENTS.md — Universal Rules for Coding Agents

These rules apply equally to **Claude Code**, **OpenAI Codex**, **Google Antigravity**, and any other automated coding assistant operating on this repository.

## 1. Mandatory Execution Loop

Follow this five-step sequence for every non-trivial change:

1. **Explore**: Read relevant files, configs, and existing tests before proposing edits. Never guess file contents or directory layout.
2. **Plan**: State the exact files to modify, the invariants to preserve, and how the change will be verified.
3. **Code**: Implement the smallest clean change that fulfills the plan.
4. **Verify**: Run automated checks, syntax/lint checks, and count/schema reconciliation before declaring success.
5. **Commit**: Keep commits atomic, descriptive, and free of untracked artifacts, secrets, or copyrighted data.

## 2. Diff & Partial Modification Principle

- Prefer **targeted, minimal diffs** over full-file rewrites.
- Do not reformat, rename, or refactor unrelated sections outside the scope of the requested task.
- Preserve existing public interfaces, DOM IDs, CSS tokens, and environment variable names (`STUDY_MEDIA_DIR`, `PORT`) unless a breaking change is explicitly requested.

## 3. Fail-Closed Verification (Anti-Silent-Drop Rule)

Silent data drops are treated as critical defects. All build, parse, and sync scripts must be **fail-closed**:

- **Never rely on weak existence checks** (e.g., `if len(items) > 0` or "at least one file matched").
- **Reconcile exact counts and IDs**: Assert that every expected input record appears in the generated manifest/output, with zero unexplained omissions.
- **Fail loudly**: Any missing required slot, malformed JSON/HTML, or unmatched manifest entry must exit with a non-zero status code and a clear diagnostic message rather than silently skipping the item.
- **Verify after write**: Re-read generated outputs to confirm valid UTF-8 encoding, expected structure, and non-empty payloads.

## 4. Strict Copyright, Privacy & Secret Hygiene

- **Zero Copyrighted Study Material**: NEVER commit exam questions, explanations, textbook text, proprietary figures, screenshots, or lecture slides from third-party resources.
- **Zero Secrets or Credentials**: NEVER commit API keys, OAuth tokens, `.env` files, cookies, or private certificates.
- **Zero Personal Paths**: NEVER hardcode user-specific absolute paths (e.g., `C:\Users\<name>\...`, `/Users/<name>/...`, personal Google Drive URLs, or local vault paths). Always resolve local assets dynamically via relative paths or environment variables (`STUDY_MEDIA_DIR`).
- **Placeholder-Only Public UI**: Keep public templates (`index.html`) strictly free of real clinical, medical, or exam-specific content.

## 5. Runtime & Compatibility Standards

- Use **UTF-8** encoding for all source files, HTTP responses, and JSON manifests.
- Keep `serve.py` dependent solely on the Python 3 standard library and bound to `127.0.0.1` by default.
- Ensure `index.html` runs cleanly offline without external CDN scripts or tracking pixels.
