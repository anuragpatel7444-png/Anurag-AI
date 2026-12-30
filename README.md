# Anurag AI • Workspace

[Open dashboard](https://anuragpatel7444-png.github.io/Anurag-AI/)

Type or dictate a task, then choose an action. The planner uses command patterns and similar app names. Only the optional local chat uses a language model. This project does not require a paid API key.

| Try | Result |
| --- | --- |
| Gmail aur Drive kholo | Separate buttons for both apps |
| Sales Qty match phir email draft | Reviewable steps, with manual transfer of results |
| PDF merge | Reorder PDFs, merge or extract pages such as 1,3-5 |
| Search Fatehpur | Google search link |
| WhatsApp hello | Edit a message before opening WhatsApp |
| 350 * 12 | Basic two-number calculation |
| Note: Monday audit | Save locally in this browser |

My shortcuts saves a phrase for a trusted HTTPS website or an app. Notes and shortcuts are stored by browser origin. Clearing site data removes them. Avoid storing secrets. The public site is not an authenticated personal vault. Microphone support varies by browser and its speech service may process audio remotely. Links open external services only when you click. Sending messages, transferring results and attaching reports are manual. There is no unattended screen control.

## Files

Files are processed in browser memory, with no upload endpoint. The dashboard loads integrity-checked ExcelJS and pdf-lib from jsDelivr when needed. Use trusted documents only. PDF output is page-based, so bookmarks, signatures and interactive features may be lost. Use unencrypted PDFs up to 25 MB total.

Excel match accepts two XLSX workbooks up to 12 MB combined. Use the first sheet, first nonempty row as headers and select matching product keys and a numeric quantity column. Prefer the same text SKU on both sides, including leading zeros. Case and extra spaces are ignored. Repeated source rows sum. Duplicate list keys, missing values, unmatched keys and nonnumeric quantities need review. Check the Review sheet and totals before use. Output is a new values-only workbook. Recalculate and save formulas before matching. Numeric quantities should use decimal points without grouping separators. Limits per input sheet are 50,000 rows, 250 columns and 500,000 cells.

## Windows 11

1. [Download ZIP](https://github.com/anuragpatel7444-png/Anurag-AI/archive/refs/heads/main.zip) and Extract All. Install [Python 3](https://www.python.org/downloads/windows/) with PATH enabled if needed.
2. Double-click Start.cmd and leave the terminal open. Open http://127.0.0.1:18764/ if needed. Stop with Ctrl+C. Use only one instance.
3. Windows mode lists Start Menu shortcuts. Review each name before launching. Some Store apps are absent. The public dashboard cannot call the launcher. Download a fresh ZIP for local updates.

For optional in-dashboard chat, run Ollama locally with a downloaded small text model such as qwen2.5:0.5b. The launcher uses the smallest eligible installed model up to 1.6 GB on localhost port 11434. It does not download models. Free up RAM first. Generated answers may be inaccurate. Chat uses limited context and does not run commands. In web mode copy the prompt into ChatGPT manually.

## Deployment

GitHub Pages serves the docs directory on main. Keep the local launcher's configuration placeholder in docs/index.html intact. Never commit personal files or credentials.
