# repliclaude — Project Memory

## Project
AI paper replication framework for Shoulders (founder's thought leadership content). 3-phase pipeline: Understand → Replicate → Synthesize.

## Key Files
- `FRAMEWORK.md` — orchestrator operating manual (v2, 3 phases)
- `templates/understand.md`, `replicate.md`, `synthesize.md` — sub-agent templates
- `replic.py` — lightweight git checkpoint/tag/status tool
- `tools/extract_pdf_gemini.py` — PDF extraction via Gemini
- `tools/run.sh` — venv wrapper. ALWAYS use `bash tools/run.sh` for Python, never bare `python3`

## Critical Rules
- **Never use bare python3/pip3.** Always `.venv/bin/python` via `tools/run.sh`. Python 3.14 and pip3 resolve to different Python versions on this machine.
- API keys in `.env` (gitignored): `GEMINI_API_KEY` / `GOOGLE_API_KEY`
- Default Gemini model: `gemini-3-flash-preview`

## Current State
- v2 framework complete and committed
- Gemini extraction done: `understand/extraction.md` (54K chars)
- Ready to run Phase 1 (UNDERSTAND)

## Paper
Huygens S, Versteegh M, Hemels M, Linz D, Rienstra M, Yap S-C (2026). "The Cost Utility of Rhythm Control Treatment Sequences in Patients with Atrial Fibrillation: Anti-arrhythmic Drugs Versus Catheter Ablation." PharmacoEconomics. DOI: 10.1007/s40273-026-01604-5. Cost-effectiveness model comparing AADs vs catheter ablation for AF rhythm control in the Netherlands.
