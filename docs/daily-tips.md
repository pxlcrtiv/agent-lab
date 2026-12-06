# Agent & web3-safety tips of the day

> Maintained by `scripts/daily_update.py` (Daily Green automation) — one
> dated, non-empty safety tip per day, rotated from the pool in
> `scripts/tips_pool.json`. Pause by creating a `.daily-pause` file in the
> repo root, or unload the scheduler job (see README, Daily Green).


## 2026-10-04 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-10-05 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-10-06 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-10-07 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-10-08 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-10-09 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-10-10 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-10-11 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-10-12 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-10-13 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-10-14 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-10-15 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-10-16 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-10-17 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-10-18 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-10-19 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-10-20 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-10-21 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-10-22 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-10-23 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-10-24 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-10-25 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-10-26 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-10-27 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-10-28 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-10-29 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-10-30 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-10-31 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-11-01 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-11-02 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-11-03 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-11-04 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-11-05 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-11-06 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-11-07 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-11-08 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-11-09 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-11-10 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-11-11 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-11-12 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-11-13 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-11-14 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-11-15 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-11-16 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-11-17 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-11-18 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-11-19 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-11-20 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-11-21 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-11-22 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-11-23 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-11-24 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-11-25 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-11-26 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-11-27 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-11-28 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-11-29 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-11-30 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-12-01 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`


## 2026-12-02 — Agent & web3-safety tip: Architecture scan is idempotent

The architecture scan script only commits when the report content changes. Running it multiple times per day produces no extra commits — safe for CI schedules.

> `python3 scripts/architecture_scan.py .`


## 2026-12-03 — Agent & web3-safety tip: Keep commit messages imperative

Write commit messages in the imperative mood: 'Fix bug' not 'Fixed bug'. This matches the convention used across the portfolio repos.

> `git log --oneline -5`


## 2026-12-04 — Agent & web3-safety tip: Use .daily-pause to skip a run

Touch .daily-pause in the repo root to pause Daily Green for that repo only. Remove the file to resume. Useful when a repo is in active development and you don't want daily commits.

> `ls .daily-pause 2>/dev/null && echo paused || echo active`


## 2026-12-05 — Agent & web3-safety tip: Verify branch before pushing

Always run `git status` and `git diff --stat` before pushing to a shared branch. This catches uncommitted changes and accidental commits to the wrong branch.

> `git status --short`


## 2026-12-06 — Agent & web3-safety tip: Check GitHub token scopes

If PR creation or draft-state updates fail, check token scopes with `gh auth status`. The `repo` scope is required for write operations on pull requests.

> `gh auth status --show-token 2>&1 | head -10`

