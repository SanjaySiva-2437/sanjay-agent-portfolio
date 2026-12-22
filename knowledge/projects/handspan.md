---
id: handspan
title: HandSpan (ISL Translator)
type: project
importance: 3
summary: Real-time Indian Sign Language to English text and speech, running entirely in the browser. 263 signs, 95.9% test accuracy, about 1 ms per sign.
dates: { start: 2026-10, end: 2026-10 }
role: Data pipeline, model and web app
tags: [computer-vision, deep-learning, edge-ai, mediapipe, pytorch, onnx, accessibility]
links: [computer-vision, edge-ai, deep-learning]
repo: https://github.com/SanjaySiva-2437/isl-translator
demo: https://sanjaysiva-2437.github.io/isl-translator/
sources: [resume, isl-translator/README.md, include_data/spec.md]
---

## Problem

Indian Sign Language is used across the subcontinent, but India has only about 300
certified sign-language interpreters, and most hearing people can't understand a signer.
HandSpan turns signing in front of an ordinary webcam or phone camera into English text and
speech, live, without the video ever leaving the device.

## What I built

An end-to-end system built by Sanjay around October 2026 for the Neural Networks and Deep
Learning course in his 7th semester: dataset pipeline, model, and the in-browser app.

- **Data pipeline:** downloads the INCLUDE dataset (AI4Bharat / IIT Madras, 4,284 videos),
  extracts MediaPipe hand and pose landmarks, builds train/validation/test splits, and merges
  custom clips.
- **Model:** a bidirectional GRU (680k parameters, 2.6 MB as ONNX) with pointing-direction
  features, trained with landmark-space augmentation, AdamW + OneCycle, label smoothing and
  early stopping on an RTX 3060.
- **Web app:** live landmarks, sign segmentation (pause/hold detection), ONNX Runtime Web
  inference, a rule-based sentence builder that rewrites ISL word order as English
  ("I happy not" → "I am not happy."), and speech through the Web Speech API. Hosted on
  GitHub Pages via GitHub Actions.
- **Personalisation:** a collect mode records the user's own clips, which are merged into
  training.

## Architecture

Layers, for the exploded view: **camera** (30 fps) → **MediaPipe Hands + Pose** →
**142 numbers per frame**, shoulder-normalised → **sign segmenter** → **32-frame clip** →
**BiGRU classifier** (ONNX Runtime Web) → **word + confidence** → **sentence builder** →
**text + speech**.

A shared landmark specification keeps the Python training side and the JavaScript app
identical: 63 numbers per hand, 7 pose points, two presence flags; coordinates centred on
the shoulder midpoint and scaled by shoulder width; each sign resampled to 32 frames. Test
vectors check that the JavaScript implementation matches Python within 1e-3.

Stack: Python, PyTorch, MediaPipe Tasks, NumPy, ONNX (opset 17), ONNX Runtime Web, vanilla
JavaScript, Web Speech API, GitHub Actions/Pages.

## Key decisions

- **Landmarks instead of raw video.** 142 numbers per frame make the model tiny and fast,
  and it never needs the image itself.
- **Everything in the browser.** No server and no upload, so it's private and works on
  phones.
- **Augmentation in landmark space.** Keeps accuracy around 96% under tilt, turned bodies,
  high or low cameras and left-handed signers, where a baseline model drops to 31% when
  mirrored.

## Results

- 263 signs in 16 categories (INCLUDE + custom)
- Top-1 95.9%, top-5 99.2% on 661 held-out test clips; macro F1 0.956
- 240 of 263 words recognised perfectly on the test set
- About 1 ms inference per sign on a CPU
- Earlier 40-word model: 98.5% in 5-fold cross-validation (682 clips)
- 100% on the signer's own held-out clips after personalisation

Honest context: the split is random and stratified, so the same signers can appear in
training and test. The INCLUDE paper's 85.6% used an official signer-based split, so the
numbers aren't directly comparable.

## Limitations and next steps

- Signer-independent evaluation (CISLR)
- Continuous signing without pauses
- Sentence-level translation with a sequence model
- Facial expression and mouth features for questions and negation
- Fully offline mode; English → ISL with an avatar; Hindi and Tamil speech
