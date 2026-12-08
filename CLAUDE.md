# Claude / LLM Agent Guide — landclearinggastonia.com

See `AGENTS.md`, `handoff-landclearinggastonia.md`, `handoff-gastonia-navigation.md`, and `design-system.md` for full build and design specifications.

## Quick Workflow
1. All site constants, silos, sub-services, towns, and image sizes live in `tools/gen/config.py`. Never hard-code brand, phone, domain, or city names in templates.
2. Shared HTML/JSON-LD/navigation renderers live in `tools/gen/lib.py`; page content lives in `tools/gen/build_*.py`. The generator is the source of truth — never hand-edit generated HTML.
3. All visual design follows `design-system.md` (tokens and components are implemented in `gastonia-land-clearing/style.css`).
4. Whenever you add, remove, rename, or edit any page or design element:
   ```powershell
   python tools/gen/build_all.py      # every builder + sync.py (headers, footers, placeholders, sitemap)
   python tools/qa.py
   powershell -ExecutionPolicy Bypass -File tools/screenshots.ps1 -Pages home, <slug>   # visual QA
   ```
5. Never commit or finish a phase if `python tools/qa.py` reports any broken links, stale `data-href` placeholders, sitemap mismatches, or rule violations. Review its "OWNER TODO" list (placeholder photos).
