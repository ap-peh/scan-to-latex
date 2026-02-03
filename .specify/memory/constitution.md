<!-- Sync Impact Report
Version change: none → 1.0.0
List of modified principles: All principles added (7 new)
Added sections: Purpose, External Context Constraints
Removed sections: SECTION_3 (not applicable)
Templates requiring updates: plan-template.md ✅ updated
Follow-up TODOs: None
-->
# OCR-to-LaTeX Pipeline Constitution

## Purpose
Provide a cross-platform (Windows, Linux, macOS) OCR pipeline that extracts text
from PDF documents, including scientific notation, and converts them into valid
LaTeX documents. The pipeline shall use only offline tools (Poppler, Tesseract, Pandoc),
and a Python-based orchestration layer to maximize OS-independence across environments.

## Core Principles

### I. Cross-Platform Execution
Cross-platform execution must be preserved (Python orchestrates external tools).

### II. Configurable Binaries
External binaries must be replaceable via configuration (no hard-coded paths).

### III. Deterministic OCR
OCR output must be deterministic and reproducible.

### IV. Artefact Preservation
Intermediate artefacts (PNG, hOCR) must be preserved for debugging.

### V. Graceful Degradation
The pipeline must degrade gracefully (e.g., no formula recognition → plain text).

### VI. Offline Processing
No cloud access. All processing is offline.

### VII. Modular Tools
Tools must remain modular: PDF converter (Poppler), OCR (Tesseract), converter (Pandoc).

## External Context Constraints
- User may run the pipeline under Windows, Linux, or macOS.
- Poppler installation path may differ per OS.
- Tesseract binary names and paths differ by OS.
- PDF input documents may contain mixed German/English text.

## Governance
Constitution supersedes all other practices; Amendments require documentation, approval, migration plan

All PRs/reviews must verify compliance; Complexity must be justified; Use constitution for runtime development guidance

**Version**: 1.0.0 | **Ratified**: 2026-02-02 | **Last Amended**: 2026-02-02
