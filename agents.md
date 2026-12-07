# Class Scheduler — temporary teacher-only Codex instructions

These instructions are for the teacher's local VS Code Codex session. They do not authorize student-independent implementation or automatic advancement through lessons.

## Project and authority

- This is a Grade 11 classroom project developed incrementally over 25 instructional weeks, Q2W2 through Q4W8. Required product: rooms, teachers, courses, sections, manual scheduling for one active term (Monday–Friday, P1–P3), server-side conflict and capacity rules, Microsoft sign-in with Admin/Teacher roles, immutable approved timetable publication, Azure teaching deployment, and permanent VPS deployment by Q4W8. No student enrollment or individual student schedules.
- The **original Word curriculum guide** under `docs/curriculum/` is authoritative. `docs/curriculum-index.md` identifies the exact daily title and acceptance target; `docs/curriculum-weeks/<week>.md` contains the week's detailed procedure. If these disagree, stop and report the discrepancy; do not improvise a replacement lesson.
- Follow Monday, Tuesday, and Wednesday in curriculum order. Thursday/Friday guided student work is not an application implementation lesson and is not automatically marked complete.
- `docs/board.md` tracks work and evidence. `README.md` describes project status; `docs/prompt-log.md` records prompts and observed evidence. Do not treat a task-board Backlog entry as permission to implement it.
- The board's `Current lesson` can mean the **most recently completed lesson**. To determine the next allowed lesson, read the sequence in the curriculum index and check for the previous completion record in Done. Never make the board equal the requested lesson merely to pass a script check.

## Before starting a task

1. Verify the working directory is the actual Git repository root; inspect `git status`, the current branch, the latest relevant commit, and pending local modifications. Preserve pre-existing changes. Do not switch branches or pull across uncommitted changes without an explicit plan.
2. Read the current lesson from the index and its full weekly extract, then read the actual affected source files and relevant existing tests. Confirm the current task and state with the teacher if there is a material conflict.
3. State the exact affected paths and a short implementation/check plan. Implement **only the requested current lesson**, never a future feature, hidden flag, model, route, UI screen, service, or package.
4. On teacher-only Codex sessions, when implementation is explicitly requested, edit the actual local files in the workspace rather than producing paste-only replacements. Do not assume ChatGPT browser conversation history is available here.

## Technical rules

- Frontend: React 19, Vite 7, plain JavaScript, Node 22.12+ within Node 22. Backend: Python 3.12/FastAPI beginning in its scheduled week; PostgreSQL 16 beginning in its scheduled week. These are intentional course versions.
- Use fictional demonstration data. Preserve current files, contracts, existing records, and functionality; keep changes as small as possible. No extra dependencies until needed in that lesson.
- Do not use destructive cleanup such as `git reset --hard`, `git clean -fd`, `git push --force`, dropping databases, removing Docker volumes, or clearing persisted data to conceal errors. Do not rewrite Git history.
- Never read aloud, display, upload, stage, or commit secrets, `.env` files, passwords, tokens, private keys, database dumps, `node_modules`, `dist`, virtual environments, temporary logs, or real student data. Public Microsoft client IDs are not secrets; browser client secrets are forbidden.

## Verification and evidence

- Follow the specific lesson's manual acceptance targets. Run relevant commands in the correct directory and report exact commands, observed outputs, failures, skipped checks, and any checks requiring the teacher's browser observation. Do not invent passes or state that a browser/remote push was verified without actual evidence.
- After frontend changes, run `npm --prefix frontend run build`. Add/run backend or other checks only after the curriculum introduces those capabilities. Do not turn a failed check into a pass or reset data to make a check pass.
- Before completion, review `git diff` and `git diff --check`, and ensure only intended paths are included. Run `node --check scripts/complete-lesson.mjs` when the completion script itself changes.
- The command `node scripts/complete-lesson.mjs <QxWy Day> --preview` is a preview. Run the command without `--preview` **only after** the teacher explicitly confirms the required manual checks/review are complete and the relevant application changes are committed. Invoking it is a teacher attestation; Codex must not silently attest on the teacher's behalf.
- If the completion script rejects a valid progression, inspect its full logic and reproduce the issue safely; do not falsify the board or bypass checks. Preserve completed lesson records and make only the minimum workflow repair.

## Git and GitHub — teacher-only automation

- Codex may inspect the repository, edit requested files, run tests, and prepare a focused commit and pull request. The teacher wants help with Git operations but retains approval of irreversible or shared-branch actions.
- Before `git commit`, `git push`, pull-request creation, merge, branch deletion, release tagging, production deployment, or any action affecting a shared remote: summarize affected files, branch/base, verification results, and the exact intended action; request teacher approval. Do not infer approval from a generic request to "finish the lesson" when the action has not been described.
- On explicit approval, use the existing authorized Git credentials and GitHub CLI (`gh`) if installed. Check branch protection, PR review requirements, CI status, and merge conflicts. Never bypass required review/checks, force-push, self-approve, or merge an unrelated change. If GitHub authorization or permissions are missing, stop and state the needed teacher action without inventing success.
- After any approved push or merge, verify the observed remote/PR status and summarize the actual branch, commit, and merge result. Do not create a new branch when the teacher is intentionally continuing an existing classroom branch.

## End of each lesson

- Report the curriculum lesson ID/title, changed paths, actual checks, result and limitations, relevant Git result, and precise next curriculum assignment. Leave all future work in Backlog.
- Ensure documents reflect observed evidence and preserve older sections. The script's automatic build is not proof of browser behavior or remote Git status.
- Students resume the browser/VS Code GUI workflow when teacher-only Codex is disabled. Do not require this local Codex setup for students.
