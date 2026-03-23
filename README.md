# repliclaude

AI-powered scientific paper replication. Give it a paper, get a replication report.

Built for [Claude Code](https://docs.anthropic.com/en/docs/claude-code). Three phases: **Understand** → **Replicate** → **Synthesize**.

## What It Does

1. **Understand** — Extracts and structures the paper: methods, data sources, assumptions, and every number to reproduce
2. **Replicate** — Downloads data, implements methods, runs models, auto-compares results against the paper
3. **Synthesize** — Writes a replication report with verdict, critique, and proposed extensions

Total human touchpoints: 2–3 for a simple paper. You review, Claude does the rest.

## Quick Start

### Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) (CLI)
- A Gemini API key for PDF extraction — get one at [Google AI Studio](https://aistudio.google.com/apikey)

### Setup

1. **Clone this repo**
   ```bash
   git clone <this-repo>
   cd repliclaude
   ```

2. **Create a `.env` file** with your API key:
   ```
   GEMINI_API_KEY=your_key_here
   ```

3. **Set up Python** (one time):
   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```

4. **Drop your paper** as `publication.pdf` in the project root

5. **Start Claude Code:**
   ```bash
   claude
   ```

6. **Say:** "Replicate this paper"

That's it. Claude reads the framework, extracts the PDF, and runs the full pipeline.

## How It Works

```
 publication.pdf
      │
      ▼
  [1] UNDERSTAND ──→ brief.md + targets.json
      │                (what the paper does, every number to match)
      ▼  you confirm scope
  [2] REPLICATE  ──→ code + results + comparison.json
      │                (acquire data, implement, auto-compare)
      ▼  you review verdict
  [3] SYNTHESIZE ──→ replication_report.md
                       (process, results, critique, extensions)
```

See [`FRAMEWORK.md`](FRAMEWORK.md) for the detailed operating manual.

## Project Structure

```
├── CLAUDE.md              ← Claude Code reads this automatically
├── FRAMEWORK.md           ← Full pipeline operating manual
├── publication.pdf        ← YOUR PAPER GOES HERE
├── replic.py              ← Git checkpoint/tag/status tool
├── requirements.txt       ← Python dependencies
├── templates/
│   ├── understand.md      ← Phase 1 sub-agent prompt
│   ├── replicate.md       ← Phase 2 sub-agent prompt
│   └── synthesize.md      ← Phase 3 sub-agent prompt
└── tools/
    ├── run.sh             ← Python venv wrapper (always use this)
    ├── extract_pdf_gemini.py  ← PDF → markdown via Gemini
    └── extract_pdf.py     ← PDF → markdown via pymupdf (fallback)
```

## What Makes a Good Paper for This

- **Public data** — no proprietary or access-restricted datasets
- **Standard methods** — well-known algorithms, not bespoke simulations
- **Quantitative results** — tables of numbers to reproduce
- **Moderate complexity** — complex enough to be interesting, not so complex it requires months of domain expertise

## Honest Expectations

This will not produce perfect replications. Expect:

- **80–95%** of values to match, not 100%
- **Data acquisition** to be the most fragile step (URLs break, formats change)
- **Ambiguous methodology** to force assumptions — different assumptions produce different results
- **Domain knowledge gaps** to surface — the AI may misunderstand subtle methodological choices

The point is not perfection. The point is: how far can AI get, and where does it break down?
