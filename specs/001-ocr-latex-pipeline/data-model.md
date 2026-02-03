# Data Model: OCR-to-LaTeX Pipeline

**Date**: 2026-02-02
**Phase**: 1
**Input**: Entities from [spec.md](spec.md)

## Entities

### PDF Document
**Purpose**: Input document container  
**Fields**:
- `path`: str (absolute file path, required, must exist and be readable)
- `num_pages`: int (calculated, > 0)

**Relationships**: 1:N with PNG Images  
**Validation**: File extension .pdf, valid PDF format

### PNG Image
**Purpose**: Rasterized page from PDF  
**Fields**:
- `path`: str (absolute file path, required)
- `page_num`: int (1-based, required, > 0)
- `source_pdf`: PDF Document (reference)

**Relationships**: 1:1 with PDF Document, 1:1 with hOCR File  
**Validation**: File exists, page_num within PDF range

### hOCR File
**Purpose**: OCR output with text and layout  
**Fields**:
- `content`: str (XML content, required)
- `page_num`: int (1-based, required)
- `source_png`: PNG Image (reference)

**Relationships**: 1:1 with PNG Image, 1:1 with LaTeX Fragment  
**Validation**: Valid XML, contains text content

### LaTeX Fragment
**Purpose**: Page-level LaTeX content  
**Fields**:
- `content`: str (LaTeX markup, required)
- `page_num`: int (1-based, required)
- `source_hocr`: hOCR File (reference)

**Relationships**: 1:1 with hOCR File, N:1 with LaTeX Document  
**Validation**: Valid LaTeX syntax (basic check)

### LaTeX Document
**Purpose**: Final assembled document  
**Fields**:
- `content`: str (complete LaTeX document, required)
- `pages`: list[LaTeX Fragment] (ordered by page_num)

**Relationships**: 1:N with LaTeX Fragments  
**Validation**: Compilable LaTeX, contains all pages

### Configuration
**Purpose**: User settings and paths  
**Fields**:
- `poppler_path`: str (pdftoppm executable path)
- `tesseract_path`: str (tesseract executable path)
- `pandoc_path`: str (pandoc executable path)
- `languages`: str (Tesseract language codes, default "deu+eng")
- `psm`: int (page segmentation mode, 0-13)
- `oem`: int (OCR engine mode, 0-3)

**Relationships**: Referenced by processing modules  
**Validation**: Executables exist and executable, valid ranges for psm/oem

## State Transitions

1. PDF Document → PNG Images (extraction)
2. PNG Images → hOCR Files (OCR)
3. hOCR Files → LaTeX Fragments (conversion)
4. LaTeX Fragments → LaTeX Document (assembly)