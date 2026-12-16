# LLMSimulate leaked-keys remediation — runbook (2026-12-17)

Source: `llmsimulate/SOURCE_OF_TRUTH.md` P1 (UNRESOLVED):
provider keys (MiniMax, commandcode) were committed in early
history; working tree is sanitised. **No key values appear in
this document.**

## Verified exposure (counts only, 2026-12-17)

- Local repo: `github.com/shehzadahmed-xx/llmsimulate`,
  HEAD then `5c97c2d`.
- Commits touching the `sk-cp-` pattern in history: **3**.
- Cleaned mirror prepared locally:
  `/tmp/llmsimulate-clean` (bare mirror, git-filter-repo with
  regex replacements `sk-cp-…`, `sk-…(16+)`, `user_…(8+)` →
  `REDACTED`). Verified: 0 commits/files with those patterns
  across all revisions; new HEAD `5de392f…` (history rewritten).

## Owner actions, in order (only the owner can do step 1)

1. **Revoke/rotate both keys at the provider consoles**
   (MiniMax + commandcode). History cleaning does NOT revoke;
   a live key in a cleaned history is still live. Do this
   first, today.
2. Rotate to new keys stored only in env files (never committed);
   confirm `.gitignore` covers `.env*` (it does in working tree).
3. Confirm mirror verification yourself:
   `git -C /tmp/llmsimulate-clean log --all --oneline -S 'sk-cp-'`
   must be empty; token-pattern file count must be 0.
4. Force-push the rewritten history (destructive to remote
   history — all clones must re-clone):
   `cd /tmp/llmsimulate-clean && git push --force --mirror <origin>`
   after step 1 is confirmed done.
5. Notify any collaborators/clones to discard old clones;
   GitHub cached views/caches expire per GitHub's process.
6. Record new-key dates (not values) here + in the repo's
   SOURCE_OF_TRUTH P1 update, then close P1.

## Status

Steps prepared: mirror built + verified (this doc).
Pending owner: step 1 (console revocation), then step 4.
