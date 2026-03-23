# repliclaude

AI-powered scientific paper replication. Provide a paper, get a replication report.

Built for [Claude Code](https://docs.anthropic.com/en/docs/claude-code). Three phases: **Understand** → **Replicate** → **Synthesize**.

## What It Does

1. **Understand** — Extracts and structures the paper: methods, data sources, assumptions, and every number to reproduce
2. **Replicate** — Downloads data, implements methods, runs models, auto-compares results against the paper
3. **Synthesize** — Writes a replication report with verdict, critique, and proposed extensions

Total human touchpoints: 2–3 for a simple paper. You review, Claude does the rest.

## Quick Start

### Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) (CLI)
- A paper to replicate (PDF or markdown)
- *(Optional but recommended)* A Gemini API key for high-quality PDF extraction — free at [Google AI Studio](https://aistudio.google.com/apikey)

### Setup

1. **Clone this repo**
   ```bash
   git clone <this-repo>
   cd repliclaude
   ```

2. **Set up Python** (one time):
   ```bash
   python3 -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```

3. **Provide your paper** — one of:
   - Drop it as `publication.pdf` in the project root *(most common)*
   - Or provide the paper content as a markdown file (e.g., `publication.md`)

4. *(Optional)* **Add a Gemini API key** for best PDF extraction. Create a `.env` file:
   ```
   GEMINI_API_KEY=your_key_here
   ```
   Without this, Claude will use a local extraction tool or ask you to provide the paper as markdown. It still works — Gemini just does a better job with tables, figures, and equations.

5. **Start Claude Code and go:**
   ```bash
   claude
   ```
   Claude will detect what you've provided and guide you from there.
   Or just say: **"Replicate this paper"**

## How It Works

```
 paper (PDF or markdown)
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
repliclaude/
├── CLAUDE.md              ← Claude reads this automatically on startup
├── FRAMEWORK.md           ← Detailed pipeline operating manual
├── replic.py              ← Git checkpoint/tag/status tool
├── requirements.txt       ← Python dependencies
├── templates/
│   ├── understand.md      ← Phase 1 sub-agent prompt
│   ├── replicate.md       ← Phase 2 sub-agent prompt
│   └── synthesize.md      ← Phase 3 sub-agent prompt
└── tools/
    ├── run.sh             ← Python venv wrapper (always use this)
    ├── extract_pdf_gemini.py  ← PDF → markdown via Gemini (best quality)
    └── extract_pdf.py     ← PDF → markdown via pymupdf (local fallback)
```

After you provide a paper, Claude creates these directories as it works:
```
├── publication.pdf        ← your paper (or publication.md)
├── understand/            ← Phase 1 outputs (brief, targets)
├── replicate/             ← Phase 2 outputs (code, data, results)
└── report/                ← Phase 3 output (replication report)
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
