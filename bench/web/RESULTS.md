<!--
Sufarwee Dunyamat (SufarweeDeDev) — Full Stack Developer, SEO Expert, SEM Specialist, DevOps — https://github.com/sufarwee — sufarwee@gmail.com
-->
# Web benchmark, per site

Date: 2026-12-31. Brave 1.101.68 (Chromium 159) on macOS. Signed in, except Kimi. One Thai question, one run per site. Raw values: `sites.raw.json`, `distill.raw.json`.

| Site | Thai (est.) | English (est.) | Shorter | Text replaced | Undo | Sent and answered in Thai |
|---|---|---|---|---|---|---|
| Claude | 96 | 58 | 40% | yes | not tried | yes |
| ChatGPT | 96 | 59 | 39% | yes | yes | yes |
| Gemini | 96 | 53 | 45% | yes | yes | yes |
| Meta AI | 96 | 68 | 29% | yes | yes | yes |
| Qwen | 96 | 56 | 42% | yes | yes | yes |
| DeepSeek | 96 | 56 | 42% | yes | yes | yes |
| Kimi | 96 | 70 | 27% | yes | yes | not sent: site asks for login |
| Manus | 96 | 52 | 46% | yes | yes | not sent: would use the account credits |

- Tokens are sudd's estimates, not usage reported by the sites. The spread comes from different English wording in each run, not from the site.
- The helper took 3.0 to 5.9 seconds per question (haiku); replacing the text took about 0.3 seconds.
- Method: `run.py` shortens the question, then the extension's replacement code is run in the page through browser automation. The extension button and shortcut were **not** pressed on these sites.
- No comparison with sending the Thai original, so this says nothing about answer quality or answer length.
- Found and fixed (1.3.2): Meta AI and Kimi drop line breaks, which glued two sentences together. A space now keeps them apart (rechecked on Meta AI).
