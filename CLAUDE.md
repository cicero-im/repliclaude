# repliclaude

## What This Is
AI-powered scientific paper replication. Three phases: **Understand → Replicate → Synthesize**. Drop a paper, get a replication report.

## First Interaction

When you start a session, check if `publication.pdf` exists in the project root.

**No PDF found?** Welcome the user and explain what to do:
- This is repliclaude — an AI paper replication framework
- They need to drop a PDF of the paper they want to replicate as `publication.pdf` in the project root
- They also need a `.env` file with `GEMINI_API_KEY=...` (for PDF extraction via Gemini)
- Once the PDF is in place, they just say "replicate this" and the pipeline runs
- Briefly describe the 3 phases: Understand (extract and structure the paper), Replicate (implement and run the methods), Synthesize (write the replication report)

**PDF found?** Read `FRAMEWORK.md` for the full operating manual and begin Phase 1.

## Pipeline

```
publication.pdf
     |
     v
 [1] UNDERSTAND --> understand/brief.md + targets.json
     |               (what the paper does, every number to match)
     v
 [2] REPLICATE  --> replicate/ (code, results, comparison)
     |               (data, implementation, auto-comparison)
     v
 [3] SYNTHESIZE --> report/replication_report.md
                     (process, results, critique, proposed extensions)
```

Total human touchpoints: 2-3 for a simple paper.

## Key Files
- `FRAMEWORK.md` — full operating manual (read before starting any phase)
- `templates/understand.md`, `replicate.md`, `synthesize.md` — sub-agent prompts
- `replic.py` — git checkpoint/tag/status tool
- `tools/extract_pdf_gemini.py` — PDF extraction via Gemini
- `tools/run.sh` — venv wrapper for all Python execution

## Critical Rules
- **Never use bare `python3` or `pip3`.** Always `bash tools/run.sh <script>`. The venv is the only safe Python.
- **API keys** go in `.env` (gitignored): `GEMINI_API_KEY` and/or `GOOGLE_API_KEY`
- **Default Gemini model:** `gemini-3-flash-preview`
- **Git checkpoints:** use `bash tools/run.sh replic.py checkpoint "message"` at phase boundaries
