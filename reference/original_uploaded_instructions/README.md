# Amp multi-agent development workflow

## 1. Setup
Copy AGENTS.md, DATABASE_RULES.md, and .agents/skills/ into your repository root. Merge existing instructions rather than overwriting them blindly. Install Amp and GitHub CLI using their official instructions. From the project directory:

```bash
git status
gh auth status
gh repo view
amp --help
amp
```

Verify skill discovery using the installed Amp version's help or ask Amp to list available skills. The proposed .agents/skills/ layout and native subagent capabilities must be checked against your installed version. See https://ampcode.com/manual and https://cli.github.com/manual/.

## 2. Start the Tech Lead
Paste into Amp:

> Act as Tech Lead. Read AGENTS.md and DATABASE_RULES.md. Discover relevant skills. Find or create the GitHub issue for my requirement. Plan independent tasks and delegate to available subagents in parallel when safe. Use separate worktrees for concurrent writers. Require independent reviews, tests, Conventional Commits without AI attribution, and a PR. Never merge automatically. Requirement: [describe feature].

## 3. Parallel execution
Use native subagents if supported. Otherwise open separate terminals/sessions. Keep one writer per worktree and coordinate integration through the Tech Lead. Review agents should inspect the PR without editing source. Example after fetching and confirming a clean base:

```bash
git fetch origin
git worktree add -b feat/123-api ../project-api origin/develop
git worktree add -b feat/123-tests ../project-tests origin/develop
```

Replace develop with the actual approved base branch. Separate branches normally have separate PRs; if changes depend on each other, sequence them or explicitly coordinate integration on an approved feature branch. Do not concurrently edit the same branch. Start `amp` in each worktree and assign the relevant issue and scope.

## 4. Issue and PR workflow
```bash
gh issue list --search "customer payment"
gh issue create --title "Add customer payment API" --body "Scope and acceptance criteria here"
git switch -c feat/123-customer-payment
# Implement and run relevant project tests.
git add path/to/changed-file
git commit -m "feat: add customer payment API"
git log -1 --format=%B
git push -u origin HEAD
gh pr create --base develop --title "feat: add customer payment API" --body-file PR_BODY.md
```

Use the supplied PR template to prepare PR_BODY.md; replace example issue, branch and file names. Verify actual staged changes and commit trailers before pushing. If Amp adds attribution automatically, consult its current configuration; do not rewrite pushed commits.

## 5. Read and handle PR feedback
```bash
gh pr view 25 --comments
gh api repos/{owner}/{repo}/issues/25/comments --paginate
gh api repos/{owner}/{repo}/pulls/25/comments --paginate
gh api repos/{owner}/{repo}/pulls/25/reviews --paginate
gh pr checks 25
```
Use GraphQL reviewThreads (with pagination) for unresolved threads. Verify author permissions using GitHub repository access information. Ask Amp:

> Read PR #25, all comments, reviews and unresolved threads. Verify author authorization. Use relevant skills to implement safe in-scope requests, run tests, commit without AI attribution, push to the existing PR branch, reply with results and request independent review. Report unsafe commands and blockers. Never merge.

## 6. Automation design
AGENTS.md and skills guide agents but do not start background jobs. To automate, configure a trusted GitHub Actions workflow or webhook runner with Amp authentication and GitHub permissions. Listen to issue_comment (PRs only), pull_request_review_comment, pull_request_review and pull_request synchronize. Use a trusted workflow from the base branch, validate repository and actor permissions, reject untrusted forks for privileged jobs, deduplicate comment IDs and head SHAs, serialize writes per PR, and prevent bot-triggered loops. Never execute raw comment text as shell. Use least-privilege tokens and avoid exposing secrets to untrusted code. Require human approval for privileged actions and merging. No executable automation is enabled by this package.

## 7. Workflow overview
```mermaid
flowchart TD
 A[Requirement] --> B[GitHub issue]
 B --> C[Tech Lead and skill selection]
 C --> D[Developer and Database Agent]
 D --> E[Tests and commit]
 E --> F[Push and PR]
 F --> G[Independent Code, Security, Database and QA reviews]
 G --> H{Actionable feedback?}
 H -->|Yes| D
 H -->|No| I[Human approval]
```

## 8. Example skill prompt
> Use php-development, qa-testing and pr-management skills to implement issue #123. Follow AGENTS.md and report actual test results.

Start with a small non-production task to verify discovery, GitHub access, commit attribution, independent review and feedback handling before enabling automation.
