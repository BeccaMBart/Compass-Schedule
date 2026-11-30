# Q2W8 — Manual classroom handoff

Readiness checked November 30, 2026. This is preparation for the existing
curriculum, not a replacement lesson or evidence that week 8 is complete.

## Starting checkpoint

Q2W7 Monday–Wednesday is teacher-verified and formally recorded complete.
PR [#20](https://github.com/BeccaMBart/Compass-Schedule/pull/20) merged the
application and documentation into main at 95d6ba5. Local main was fast-forwarded
to that checkpoint during this readiness check. All three completion records
remain in README, board, and prompt log; older records are preserved.

The database is at q2w7_003 with room, teacher, course, section, and
alembic_version tables. There are no Term/Meeting tables, meeting routes, or
planner yet. No week 8 application feature or completion record was created.

| Existing fictional record | Verified values |
| --- | --- |
| Room 101 | ID 1, capacity 24 |
| Art Studio | ID 2, capacity 18 |
| Science Lab | ID 3, capacity 20 |
| Alex Example / Jordan Example | Teacher IDs 1 / 2 |
| Algebra / Art | Course IDs 1 / 2 |
| Section A | ID 1, course 1, teacher 1, limit 24 |
| Section B | ID 2, course 2, teacher 2, limit 18 |

The prior personal .gitignore change excluding the teacher instruction file is
preserved. Review that known change before staging; do not accidentally include
it with a lesson. Student contributions and Q2W7 Thursday/Friday grades remain
unreported in the repository; reconcile them in the teacher's gradebook rather
than inventing application evidence.

## Start services in VS Code terminals

The temporary API/frontend previews were stopped after validation so students
can start and stop their own normal terminal processes. Docker/PostgreSQL is
still running and healthy; records and volumes were not cleared.

Use the repository root as the starting directory in each terminal.

Terminal 1 — database readiness:

```bash
docker compose up -d db
docker compose ps
```

Expect db healthy. Do not recreate private environment settings or delete a
volume to start class.

Terminal 2 — existing API:

```bash
cd backend
.venv/bin/python -m alembic current
.venv/bin/python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Expect q2w7_003 and a working http://127.0.0.1:8000/docs. The existing virtual
environment already uses Python 3.12.16; no temporary helper script is needed.

Terminal 3 — frontend on this prepared classroom Mac:

```bash
source ~/.nvm/nvm.sh
nvm use 22
node --version
npm --prefix frontend run dev
```

Expect Node 22.23.5 (the course requires 22.12+ within Node 22). Open the exact
URL Vite prints, normally http://127.0.0.1:5173/. Port 5173 was checked with the
current proxy and returned real API JSON. The old stale preview was stopped;
there is no need to use port 5174 for the new classroom session.

If this Mac needs the global python3.12 command for environment preparation,
activate the existing user installation with `source ~/.local/bin/env`, then
check `python3.12 --version`. Other classroom machines need the course versions
through their school-approved setup; these local activation paths are not
student prerequisites. Students do not need Codex, uv, temporary browser tools,
or the teacher's personal configuration to follow the curriculum.

Use Control+C in each API/frontend terminal to stop its own process. Monday's
schema work must stop the API before applying any reviewed migration.

## Follow the original Monday workflow

Read [the full Q2W8 extract](curriculum-weeks/Q2W8.md) and use its supplied
prompts, review instructions, checks, and failure-repair steps.

1. In VS Code Source Control, review Changes/Staged Changes and preserve earlier
   work. Commit/publish the reviewed readiness repair before a shared classroom
   session if other machines need the corrected snapshot script. Do not stage
   personal ignore changes or private/runtime files.
2. Fetch and Pull the reviewed main checkpoint using the normal VS Code GUI.
   The teacher creates lesson/q2w8-mon during Monday's lesson, or resumes that
   exact branch if it already exists. No week 8 lesson branch was created in this check.
3. Generate the new source snapshot from that actual lesson branch:

   ```bash
   bash scripts/classroom-context.sh Q2W8 Monday
   open -R /tmp/class-scheduler-context.txt
   ```

   The script now writes to the exact /tmp path used by the curriculum and
   keeps an identical repository tmp/class-scheduler-context.txt copy for an
   existing IDE tab. It includes migration versions, the Alembic template, and
   the public placeholder .env.example; private .env is excluded. The teacher
   reviews the generated file privately before attaching it to the browser chat.
4. The teacher chooses one active term before generating dependent Monday
   configuration. Use the actual created term ID when it exists; no term name
   or record was invented during preparation.
5. Follow Monday's Add the Meeting record prompt only. Preserve the catalog;
   apply the reviewed migration on the separate database first, back up the
   working database privately, then apply it with the API stopped. Use Monday's
   valid-ID/day/period acceptance checks and record actual results.
6. Review, commit, push, and merge through the normal VS Code GUI workflow.
   Begin Tuesday only from the reviewed merged checkpoint. Teacher attestation
   and committed application changes are required before formal completion
   recording. No completion command was run during this readiness check.

The week's order and boundaries remain:

| Lesson | Exact title | Acceptance target |
| --- | --- | --- |
| Q2W8 Monday | Add the Meeting record | Valid references; reject invalid weekdays, periods, and missing records. |
| Q2W8 Tuesday | Build the manual planner | Section A remains at Monday P1 in Room 101 after reload; rows follow day/period order. |
| Q2W8 Wednesday | Add move and remove actions | Move affects only the selected meeting; confirmed removal affects only its row; cancel changes nothing. |

Use Monday–Friday and P1–P3, one active term, and the teacher derived from the
section. Automatic scheduling and variable time ranges are outside scope.
Conflict/capacity protections remain next week's work, so the week 8 draft
prototype must not be represented as ready for operational staff use.
Thursday/Friday student instructions are in the extract; copy only its student
portion, retaining the paper option and due/grace policy. Student work remains
actual classroom/gradebook evidence, not automatic app completion.

## Observed readiness checks

- Repository root verified; week 7 formal records and merged main checked.
- Original Word archive readable; all three Q2W8 extracts match it after
  whitespace normalization. Index titles/targets match the daily instructions.
- After activating the installed course versions: Node 22.23.5, Python 3.12.16.
  npm --prefix frontend run build passed (26 modules, Vite 7.3.7, 409 ms).
- backend/.venv/bin/python -m pip check: No broken requirements found. A cache
  warning did not affect this dependency check.
- docker compose ps: db healthy. Alembic current reports q2w7_003 (head);
  Alembic check reports no new upgrade operations. No migration was applied.
- Read-only GETs returned 200 for all four catalogs. Counts: 3 rooms, 2 teachers,
  2 courses, 2 sections; all required fixtures and references verified. No
  records were added, edited, deleted, or reset.
- Fresh Node 22 Vite on port 5173 returned application/json for /api/rooms,
  matching the API. Native Chrome rendered the heading, rooms, and both section
  relationships at the normal classroom URL.
- The first browser-helper attempt found an expired temporary Playwright
  installation. Native Chrome was used successfully instead; the interactive
  filter script was not rerun in this readiness check. The prior week 7 browser
  evidence and teacher attestation remain recorded in its daily notes.
- bash -n scripts/classroom-context.sh passed. Running the Q2W8 Monday context
  command created /tmp/class-scheduler-context.txt and an identical IDE copy;
  required source/migration files are present and private/runtime files are
  excluded. The Finder action itself was not launched in this audit.
- git diff --check passed. Application source, schema, and dependencies were
  unchanged. Only the classroom snapshot workflow and handoff documents changed.
