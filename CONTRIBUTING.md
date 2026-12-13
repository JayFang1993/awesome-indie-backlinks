# Contributing to Awesome Indie Backlinks

Thank you for helping keep this backlink directory list accurate and paywall-free!

## How to Add or Update a Directory

1. Edit **`data/directories.json`** (this is the single source of truth — do not hand-edit only the Markdown tables).
2. Follow the scoring rules in [docs/scoring-rubric.md](./docs/scoring-rubric.md) and include:
   - `dr_display` + `dr_source` (never fabricate DR values)
   - `link_type` (`dofollow`, `dofollow_conditional`, `nofollow`, `ugc_nofollow`)
   - `pricing` and accurate `requirements` (`registration`, `badge_required`, `captcha_or_2fa`, `no_ai_submission`, `typical_wait`)
   - Concise `notes_en` and `notes_zh`
3. Regenerate both READMEs and verify:
   ```bash
   python3 scripts/generate_docs.py
   python3 scripts/generate_docs.py --check
   ```
4. Open a Pull Request describing what you verified live (date, link attribute, pricing check).
