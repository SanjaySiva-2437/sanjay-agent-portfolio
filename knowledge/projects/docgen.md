---
id: docgen
title: DocGen
type: project
importance: 3
summary: Offline Windows app that reads purchase orders with OCR and a fine-tuned on-device language model, then generates the business's PDF and DOCX documents. Nothing leaves the machine.
dates: { start: 2026-06, end: 2026-09 }
role: Worked across every part, with support from two teammates
tags: [local-ai, fine-tuning, qlora, ocr, document-automation, fastapi, electron, desktop-app]
links: [aca-technologies, local-llms, fine-tuning, backend-engineering]
repo: null
demo: null
sources: [resume, DocGen/README.md]
---

## Problem

ACA Technologies, a trainer-staffing business, produced purchase orders, MoUs, invoices,
offer letters and certificates by hand in Word. DocGen automates that workflow end to end,
and it had to run fully offline: no external API calls, everything on the office machine.

## What I built

DocGen was built during Sanjay's internship at ACA Technologies (June to September 2026)
and is in production use there. Sanjay worked on every part of it (backend, document
engine, extraction pipeline, model, frontend and packaging) with support from his teammates
Sarvesh Sathyanarayanan and Sanchai.

- **Extraction:** upload a client PO (PDF or DOCX). The text layer is read first, with an OCR
  fallback (Poppler + Tesseract); regex picks up labelled fields, and a fine-tuned 1.1B model
  extracts free-form names. A person reviews the result before anything is generated.
- **Generation:** POs, MoUs, offer letters and certificates as PDF (Jinja2 rendered through
  Chromium); trainer invoices as DOCX (docxtpl). Atomic per-type numbering such as
  `PO-ACA-0001`.
- **Operations:** trainer, MoU-company and intern tracking with documents auto-linked to
  their owner; finance records; document history; expiry warnings by email; SMTP sending;
  password vault; one-click backup and restore.
- **Packaging:** a single Windows installer (PyInstaller `onedir` backend + Electron Builder
  + Inno Setup).

## Architecture

Electron starts and supervises a FastAPI backend, a SQLite database, a Chromium PDF
renderer and a local Ollama server (reusing one that's already running), and passes the
bundled Tesseract, Poppler and Chromium paths to the backend.

Layers, for the exploded view: **ingestion** (PDF/DOCX upload, text layer) → **OCR and
parsing** (Poppler, Tesseract, regex) → **on-device model** (fine-tuned TinyLlama for
free-form fields; Llama 3.2 3B polishes certificate text) → **human review** →
**templating and generation** (Jinja2/Chromium PDF, docxtpl DOCX) → **records and
delivery** (SQLite, history, SMTP).

Stack: Electron, React 19, TypeScript, Vite, Tailwind CSS 4, FastAPI, SQLAlchemy, SQLite,
Pydantic, Jinja2, Playwright/Chromium, docxtpl, pdfplumber, Tesseract, Ollama, PyInstaller.

## Key decisions

- **Local-first, zero external API calls.** Business documents never leave the machine.
- **Fine-tuned a small model instead of calling a large one.** TinyLlama-1.1B fine-tuned
  with QLoRA (rank 32, alpha 64) on 300+ synthetic examples, served through Ollama as a
  GGUF q8_0 model. Training loss went from 0.65 to 2×10⁻⁵ over 8 epochs.
- **Regex first, model second, human last.** Cheap, reliable patterns handle labelled
  fields; the model handles only the free-form ones; a person confirms before generation.
- **WeasyPrint → Playwright/Chromium.** Sanjay diagnosed GTK3 as the main blocker to
  packaging WeasyPrint for Windows and moved PDF rendering to Chromium.

## Results

Measured on the repository in a Linux container (indicative, not a Windows benchmark):

- PDF generation: 0.63 to 0.67 s median per document (p90 under 0.72 s), including a cold
  Chromium launch
- DOCX invoice generation: 64 ms median
- 77 REST operations over 57 paths; 18 database tables
- About 4.5k lines of Python, 6.1k lines of TypeScript, 5 document templates

Extraction check on three generated POs (regex + OCR only, model not loaded): quantity,
rate, total, GSTIN, PAN and trainer email recovered on 3 of 3. This is a self-consistency
test on generated documents, not an accuracy claim on real client POs.

## Limitations and next steps

- Date and location patterns still need tuning for the generated PO layout.
- No held-out evaluation set for the extraction model yet; field-level accuracy is not
  published.
- No automated end-to-end tests in CI yet.

## Sharing

ACA Technologies has given permission to use the project's content. The repository is
proprietary, so Codewright does not read its code; the site may show its screenshots
(fictional seed data), sample output and architecture diagrams from `docs/`.
