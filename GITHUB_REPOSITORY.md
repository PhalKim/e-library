# GitHub Handoff

Target repository: https://github.com/PhalKim/e-library.git

## Before handing this package to Amp
1. Extract this ZIP.
2. Open the extracted folder in VS Code.
3. Open an integrated terminal and verify the folder is the intended project.
4. Ensure GitHub CLI is installed and authenticated (`gh auth status`).
5. Start Amp in the project folder.
6. Paste the complete contents of `AMP_INITIAL_PROMPT.md`.

## Required Amp behavior
- Verify the remote is exactly `https://github.com/PhalKim/e-library.git` (or the equivalent SSH URL for the same repository).
- Inspect the existing repository before changing anything.
- Preserve existing content and history.
- Create or reuse a GitHub issue.
- Implement real source code and tests, not only empty folders.
- Work on a feature branch; push the branch and create a PR.
- Never force-push, push directly to the default branch, or merge automatically.
- Never commit `.env`, secrets, private keys, database files containing real data, or credentials.
- If GitHub authentication/access fails, stop and explain how the user can authenticate. Never request tokens/passwords in chat.

## Important
This ZIP is a starter/governance package and detailed build instruction. It is not a completed Library Management System. Amp must implement and test the application source code before reporting it as complete.
