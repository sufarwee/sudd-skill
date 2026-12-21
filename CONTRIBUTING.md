<!-- Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com -->
# Contributing to sudd

Thanks for helping. Contributions are licensed under Apache-2.0 (see `LICENSE`), like the rest of the project.

## Set up and test
```
python3 -m unittest discover -s tests -v     # all tests, standard library only
python3 -m py_compile skills/sudd/scripts/*.py src/sudd_skill/install.py
node --check bin/install.js
```
CI (`.github/workflows/check.yml`) runs the same checks plus the installers in a temporary `HOME`. Open the pull request only when they pass.

## Where things live
- `skills/sudd/scripts/distill.py`: the engine (distill, stats, status, providers, word-trigger chores).
- `skills/sudd/scripts/prompt_hook.py`: the `UserPromptSubmit` hook (distill, `/sudd status|stats|help`, word-trigger).
- `src/sudd_skill/install.py` and `bin/install.js`: the two installers. Keep their questions and flags the same.
- `skills/sudd/config.json`: config defaults. `tests/`: tests.

## Add a word-trigger chore (the common contribution)
Chores answer a prompt with plain code and cost no model tokens. They are read-only unless they only create a new file (zip).
1. In `distill.py`, write `def _my_chore(m, text, cwd) -> str`. `m` is the regex match, `cwd` the folder to search. For a plain grep, write a builder returning `(compiled_regex, label, exts, names)` and wrap it with `_search(...)` as the others do.
2. Add one `(regex, fn)` row to `CHORES`. Order matters: the first match wins, so put specific rules before general ones. Name the lookup `(?P<n>...)`.
3. Add the prompt and the line you expect to `test_web_dev_chores` in `tests/test_plugin_hook.py`.
4. Add a row to the table in `README.md` and `README.th.md` (and the same note in the other `README.*.md` translations).

Rules for chores: never delete or overwrite; move only inside the current folder, and only to a path that does not exist; cap output (`CAP` lines); skip `SKIP_DIRS`; if the phrasing is unclear return `None` so the prompt falls through to the lite model.

## Other rules
- Keep the author credit header in source files you create, and never remove anyone's credit.
- The hook must fail open: on any error it prints nothing and exits 0, so the user's prompt is never lost.
- No new dependency for a few lines of code.
- Report security problems privately to the maintainer, not in a public issue.
