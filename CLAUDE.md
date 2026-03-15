# CLAUDE.md — Claude Scientific Skills

## Repository Overview

This is **Claude Scientific Skills**, an open-source collection of 175+ AI-ready scientific skills by K-Dense Inc. It follows the [Agent Skills standard](https://agentskills.io) and works with Cursor, Claude Code, Codex, and other compatible AI agents. The skills transform AI agents into research assistants capable of executing complex multi-step scientific workflows.

- **Version:** 2.27.0 (defined in `.claude-plugin/marketplace.json`)
- **License:** MIT (individual skills may specify different licenses in their `SKILL.md`)
- **Maintainer:** K-Dense Inc.

## Project Structure

```
claude-scientific-skills/
├── CLAUDE.md                    # This file
├── README.md                    # Main repo documentation
├── LICENSE.md                   # MIT License
├── .gitignore
├── .gitattributes               # Git LFS config for binary files
├── .claude-plugin/
│   └── marketplace.json         # Plugin registry — lists all 175 skills with paths
├── .github/
│   └── workflows/
│       ├── scan-skills.yml      # Cisco AI Defense skill scanner (runs on PRs)
│       └── release.yml          # Auto-release on marketplace.json version bump
├── docs/
│   ├── README.md                # Extended getting-started guide
│   ├── scientific-skills.md     # Complete skill reference (all 175)
│   ├── examples.md              # 23 real-world workflow examples
│   └── open-source-sponsors.md  # Open source credits
└── scientific-skills/           # All 175 skill directories
    ├── biopython/
    ├── rdkit/
    ├── scanpy/
    ├── ...
    └── <skill-name>/
```

## Skill Directory Convention

Every skill follows this structure:

```
<skill-name>/
├── SKILL.md           # Required — main documentation with YAML frontmatter
├── references/        # Optional — detailed reference guides (*.md)
├── scripts/           # Optional — helper Python scripts
├── assets/            # Optional — images, templates, supplementary files
└── examples/          # Optional — example notebooks or data
```

### SKILL.md Format

Each `SKILL.md` starts with YAML frontmatter:

```yaml
---
name: skill-name
description: One-line description of the skill
license: MIT
metadata:
    skill-author: K-Dense Inc.
---
```

Followed by markdown sections:
1. **Overview** — what the skill does
2. **When to Use This Skill** — trigger scenarios
3. **Core Capabilities** — modular feature list
4. **Installation and Setup** — pip/conda commands
5. **Quick Start** — code examples
6. **Detailed Workflows** — domain-specific sections
7. **References** — links to reference docs in `references/`

## Skill Categories (~20 domains)

| Domain | Examples | Count |
|--------|----------|-------|
| Bioinformatics & Genomics | biopython, scanpy, gget, pysam | 20+ |
| Cheminformatics & Drug Discovery | rdkit, datamol, deepchem, diffdock | 13+ |
| Scientific Databases | UniProt, PDB, ChEMBL, PubChem, Ensembl | 37+ |
| Clinical Research | ClinicalTrials.gov, ClinVar, PyHealth | 16+ |
| ML & AI | pytorch-lightning, transformers, scikit-learn | 16+ |
| Data Analysis & Visualization | matplotlib, plotly, dask, polars | 17+ |
| Scientific Communication | scientific-writing, pdf, pptx, latex-posters | 24+ |
| Research Methodology | hypothesis-generation, literature-review | 11+ |
| Materials Science & Physics | pymatgen, astropy, qiskit, pennylane | 7+ |
| Laboratory Automation | pylabrobot, opentrons, benchling | 6+ |
| Financial & SEC Research | edgartools, fred-economic-data | 5 |
| Protein Engineering | esm, glycoengineering, adaptyv | 3 |

| Microsoft 365 | ms365-outlook, ms365-teams, ms365-sharepoint, ms365-pnp-cli | 8 |

See `docs/scientific-skills.md` for the full catalog.

## Skill Routing Rules

When the user makes a request, you MUST check whether it matches a skill and load its `SKILL.md` before responding. Read the relevant `SKILL.md` and follow its instructions, workflows, and code examples. Do NOT improvise when a skill exists — use it.

### Microsoft 365 Skills

| User says... | Load this skill | Path |
|-------------|----------------|------|
| "send email", "read inbox", "outlook", "mail", "email" | **ms365-outlook** | `scientific-skills/ms365-outlook/SKILL.md` |
| "calendar", "schedule", "meeting", "appointment", "book a room", "free/busy" | **ms365-calendar** | `scientific-skills/ms365-calendar/SKILL.md` |
| "teams", "teams chat", "channel message", "post to teams", "adaptive card" | **ms365-teams** | `scientific-skills/ms365-teams/SKILL.md` |
| "sharepoint", "document library", "sharepoint list", "sharepoint site" | **ms365-sharepoint** | `scientific-skills/ms365-sharepoint/SKILL.md` |
| "onedrive", "upload file", "my files", "cloud storage", "share a file" | **ms365-onedrive** | `scientific-skills/ms365-onedrive/SKILL.md` |
| "onenote", "notebook", "notes", "note-taking" | **ms365-onenote** | `scientific-skills/ms365-onenote/SKILL.md` |
| "tenant admin", "user provisioning", "conditional access", "MFA", "offboarding", "Azure AD", "Entra ID", "license management" | **ms365-tenant-manager** | `scientific-skills/ms365-tenant-manager/SKILL.md` |
| "PnP CLI", "m365 cli", "CLI for Microsoft 365", "site provisioning" | **ms365-pnp-cli** | `scientific-skills/ms365-pnp-cli/SKILL.md` |

### Document Creation Skills

| User says... | Load this skill | Path |
|-------------|----------------|------|
| "word document", "docx", "create a report/memo/letter" | **docx** | `scientific-skills/docx/SKILL.md` |
| "spreadsheet", "xlsx", "excel", "csv data" | **xlsx** | `scientific-skills/xlsx/SKILL.md` |
| "presentation", "slides", "pptx", "pitch deck" | **pptx** | `scientific-skills/pptx/SKILL.md` |
| "pdf", "fillable form", "pdf report" | **pdf** | `scientific-skills/pdf/SKILL.md` |

### Scientific Skills (General Rule)

For any scientific, research, or data analysis request, check if a matching skill exists under `scientific-skills/`. The `description` field in each `SKILL.md` frontmatter lists trigger keywords. When in doubt, search `marketplace.json` for a matching skill name.

### How to Use a Skill

1. **Read** the skill's `SKILL.md` file
2. **Follow** its workflows, code examples, and API references
3. **Read** files from `references/` when you need deeper detail on a subtopic
4. **Use** the skill's recommended libraries, packages, and API patterns — do not substitute alternatives
5. **Cite** which skill you are using when responding to the user

## Plugin Registry

`.claude-plugin/marketplace.json` is the central registry:
- Lists every skill with its relative path under `plugins[0].skills`
- Used by agent platforms for skill discovery
- `strict: false` allows flexible skill matching

**When adding a new skill**, you must also add its path to `marketplace.json`.

## CI/CD

### Security Scanning (`scan-skills.yml`)
- Triggers on PRs that modify `scientific-skills/`
- Runs Cisco AI Defense Skill Scanner for prompt injection, data exfiltration, and malicious code detection
- Requires `security-events: write` permission

### Automated Releases (`release.yml`)
- Triggers when `.claude-plugin/marketplace.json` changes on `main`
- Reads version from `marketplace.json`, creates a GitHub release with auto-generated changelog
- Tags follow the version string in `marketplace.json`

## Git LFS

Binary files are tracked via Git LFS (configured in `.gitattributes`):
- **Images:** `*.png`, `*.jpg`, `*.jpeg`, `*.gif`, `*.svg`, `*.webp`
- **Model weights:** `*.pt`, `*.pth`, `*.ckpt`, `*.safetensors`, `*.bin`, `*.h5`, `*.onnx`
- **Data files:** `*.parquet`, `*.feather`, `*.pkl`, `*.pickle`
- **Archives:** `*.zip`, `*.tar`, `*.tar.gz`

## Development Guidelines

### Adding a New Skill

1. Create `scientific-skills/<skill-name>/SKILL.md` with proper YAML frontmatter
2. Add a `references/` directory if the skill needs detailed sub-guides
3. Add `scripts/` for any helper Python scripts
4. Add the skill path to `.claude-plugin/marketplace.json` under `plugins[0].skills`
5. Bump the version in `marketplace.json` if releasing
6. Ensure the `SKILL.md` follows the standard format (see existing skills as templates)

### Editing an Existing Skill

- Keep changes within the skill's own directory
- Do not alter other skills unless there is a cross-dependency
- Maintain the YAML frontmatter format
- Preserve existing section structure in `SKILL.md`

### Code and Content Standards

- Python scripts in `scripts/` should be self-contained and well-commented
- Reference docs in `references/` should be markdown with clear headings
- Use code blocks with language annotations in all documentation
- Keep `SKILL.md` comprehensive but focused on practical usage
- Do not add `pyproject.toml`, `uv.lock`, `.venv/`, `.env`, or `main.py` (all gitignored)

### Testing

There is no automated test suite. Validation happens through:
- CI security scanning on PRs (Cisco AI Defense)
- Manual review of skill documentation and scripts
- Agent-level integration testing (skills are tested by running them in compatible agents)

### Commit and PR Conventions

- PRs modifying `scientific-skills/` trigger the security scanner
- Version bumps in `marketplace.json` trigger a release — only bump when ready to release
- Keep commits focused: one skill or one logical change per commit

## Key Files Reference

| File | Purpose |
|------|---------|
| `.claude-plugin/marketplace.json` | Central skill registry with version and all skill paths |
| `docs/scientific-skills.md` | Complete skill reference documentation |
| `docs/examples.md` | 23 real-world scientific workflow examples |
| `.github/workflows/scan-skills.yml` | PR security scanning |
| `.github/workflows/release.yml` | Automated release on version bump |
| `.gitattributes` | Git LFS tracking rules |
