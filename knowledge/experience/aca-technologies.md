---
id: aca-technologies
title: Software Intern, ACA Technologies
type: experience
importance: 3
summary: Built DocGen, an offline document-automation desktop app now in production use at the company.
dates: { start: 2026-06, end: 2026-09 }
role: Software Intern
tags: [internship, local-ai, document-automation, backend-engineering]
links: [docgen]
repo: null
demo: null
sources: [resume, DocGen/README.md]
---

## Role

Software Intern at ACA Technologies, Chennai, from June to September 2026.

## What I did

- Built DocGen, a local-first Windows desktop app (Electron, React, TypeScript, FastAPI,
  SQLite) that automates the company's document workflows end to end with zero external API
  calls. See [[docgen]].
- Fine-tuned TinyLlama-1.1B with QLoRA (rank 32, alpha 64) on 300+ synthetic examples for
  structured field extraction from purchase orders; training loss fell from 0.65 to 2×10⁻⁵
  over 8 epochs.
- Built template-driven PDF and DOCX generation for POs, MoUs, trainer invoices and
  internship certificates, and moved rendering from WeasyPrint to Playwright/Chromium after
  diagnosing GTK3 as the main cross-platform packaging blocker.
- Shipped trainer, MoU-company and finance-tracking modules with automated SMTP email, and
  packaged everything as a native Windows installer (PyInstaller + Electron Builder).
