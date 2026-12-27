# Word trigger test

Date: 2026-12-25. Each prompt ran through the real hook in a throwaway git repo with a local remote. The CLI programs were replaced by a stub that fails, so nothing could reach a model. The left format is shared by Claude Code, Codex and Qwen CLI.

| Prompt | Expected | Claude Code / Codex / Qwen format | agy format |
|---|---|---|---|
| `git status in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `เช็ค git status ในโฟลเดอร์` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `git diff in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `git log short in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `git branch in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `commit เลย` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `push เลย` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `commit push เลย` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `commitpushเลย` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `/sudd commit fix: typo` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `/sudd push` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `หาไฟล์ README ในโฟลเดอร์` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `find file README in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `find function greet in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `find css class btn in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `หาคำว่า hello ในโฟลเดอร์` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `list todo in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `list files in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `ไฟล์ใหญ่สุด ในโฟลเดอร์` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `มีกี่ไฟล์ ในโฟลเดอร์` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `new folder icons in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `move style.css to main.css in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `zip assets in folder` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `/sudd stats` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `/sudd status` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `/sudd help` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `/sudd trigger list` | answered by the hook | PASS, 0 tokens | PASS, 0 tokens |
| `raw: หาไฟล์ README ในโฟลเดอร์` | goes to the main model | PASS | PASS |
| `ช่วยบอกหน่อยว่า push เลย ดีไหม` | goes to the main model | PASS | PASS |
| `delete app.py` | goes to the main model | PASS | PASS |

60/60 passed

Also run live: a file search in Claude Code, agy and Qwen CLI, each reporting 0 input and 0 output tokens. Not run live in Codex (hook not trusted).
