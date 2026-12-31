---
name: orchestvee
description: "Sonnet does the work, Opus checks and fixes it, without switching the session model. Works in a Sonnet or an Opus session. /orchestvee <task>"
argument-hint: "<task>"
disable-model-invocation: true
---

# orchestvee (`/orchestvee <task>`)
Author: Sufarwee Dunyamat (SufarweeDeDev) — https://github.com/sufarwee

Task: $ARGUMENTS

No task given: ask for it in one line and stop. Otherwise look at which model you are and follow one row:

| This session runs on | 1. Work | 2. Check and fix |
|---|---|---|
| Sonnet, or a smaller model | You do it yourself | Call the `suddsummon-opus` agent once |
| Opus, or a larger model | Call the `suddsummon-sonnet` agent once | Call the `suddsummon-opus` agent once |

- Agents do not see this conversation. Give each one the full brief: goal, files, constraints, decisions already made, how to test, and the project rules that apply. Pass the checker the original brief too, not only the worker's report.
- Run the agents one after the other and wait for each. Never switch the session model: that would drop its prompt cache.
- Simple, repetitive work with no code logic or design (sort or rename many files, pull data into a table): give the work step to the `suddsummon-haiku` agent instead, in either session, then check a sample yourself. Call `suddsummon-opus` only if the result matters or looks wrong.
- One spot to change (a colour, a word, a logo): do it yourself, call nobody, and say so.
- The user says check only ("ไม่ต้องแก้"): tell `suddsummon-opus` to edit nothing.
- If the checker leaves a problem open, fix it yourself once and test it. Do not start another round without asking.
- An agent is missing: say so and suggest running the sudd installer again, then open a new session.
- Never commit or push unless the user asked.
- End with at most 5 lines in the user's language: what was made, what the checker fixed, what was not tested.
