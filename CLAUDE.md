# repliclaude

## What This Is
AI-powered scientific paper replication. Three phases: **Understand → Replicate → Synthesize**. Provide a paper, get a replication report.

## First Interaction

When you start a session, check what the user has provided. Look for:
1. `publication.pdf` in the project root
2. Any markdown file with paper content (e.g., `publication.md`, `paper.md`, or a file the user points you to)
3. A `.env` file with `GEMINI_API_KEY` or `GOOGLE_API_KEY`
4. Whether `understand/extraction.md` already exists (extraction already done)

Then adapt:

### Nothing here yet
Welcome the user. Explain:
- This is **repliclaude** — an AI framework that replicates scientific papers
- They can provide their paper in one of two ways:
  - **PDF** (recommended): drop it as `publication.pdf` in the project root
  - **Markdown**: if they already have the paper content as markdown (e.g., extracted text, tables, equations), drop it as `publication.md` or into `understand/extraction.md` directly
- Walk them through the 3 phases briefly:
  1. **Understand** — extract and structure the paper (methods, data, every number to reproduce)
  2. **Replicate** — download data, implement methods, run models, auto-compare against the paper
  3. **Synthesize** — write a replication report with verdict, critique, and extensions
- Ask them to provide a paper to get started

### PDF found, but no API key
The best extraction uses Gemini (handles tables, figures, and equations natively). Offer the user a choice:
- **Option A (recommended):** Set up a Gemini API key — it's free. Get one at https://aistudio.google.com/apikey, then create a `.env` file with `GEMINI_API_KEY=your_key_here`
- **Option B:** Proceed without Gemini. Use the local extraction tool (`tools/extract_pdf.py`) which uses pymupdf/pdfplumber. It's decent for text and tables but won't understand figures or equations as well. Run: `bash tools/run.sh tools/extract_pdf.py publication.pdf understand/` then use `understand/full_text.md` as the extraction.
- **Option C:** The user can extract the paper themselves (copy-paste, another tool, etc.) and provide it as markdown

Let the user choose. Don't block on this.

### PDF found + API key available
Best path. Extract with Gemini:
```
bash tools/run.sh tools/extract_pdf_gemini.py publication.pdf understand/extraction.md
```
Then read `FRAMEWORK.md` and begin Phase 1 (UNDERSTAND).

### Markdown provided (no PDF needed)
Skip extraction. If the content isn't already at `understand/extraction.md`, move or copy it there. Then read `FRAMEWORK.md` and begin Phase 1.

### Extraction already done
`understand/extraction.md` exists. Read `FRAMEWORK.md` and pick up wherever the pipeline left off (check `bash tools/run.sh replic.py status`).

## Pipeline

```
paper (PDF or markdown)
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
- `tools/extract_pdf_gemini.py` — PDF extraction via Gemini (best quality)
- `tools/extract_pdf.py` — PDF extraction via pymupdf/pdfplumber (local fallback)
- `tools/run.sh` — venv wrapper for all Python execution

## Critical Rules
- **Never use bare `python3` or `pip3`.** Always `bash tools/run.sh <script>`. The venv is the only safe Python.
- **API keys** go in `.env` (gitignored): `GEMINI_API_KEY` and/or `GOOGLE_API_KEY`
- **Default Gemini model:** `gemini-3-flash-preview`
- **Git checkpoints:** use `bash tools/run.sh replic.py checkpoint "message"` at phase boundaries
