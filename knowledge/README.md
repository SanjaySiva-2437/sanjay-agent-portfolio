# Knowledge base

The only source of facts about Sanjay. Agents may not state anything that isn't here,
and the Atlas page is drawn from these files.

- `raw/`: private source material. Ignored by Git.
- Everything else: one Markdown file per subject, written from source material only.
  Anything uncertain is marked `TODO(Sanjay):` and must be resolved before launch.

## Folders

| Folder | `type` | What goes in it |
|---|---|---|
| `profile/` | `profile` | Who Sanjay is: bio, education, achievements, certifications |
| `projects/` | `project` | One file per project, flagship or small |
| `experience/` | `experience` | One file per internship or role |
| `research/` | `research` | Areas of research and study |
| `skills/` | `skill` | Skill areas, linking to the projects that prove them |
| `notes/` | `note` | Smaller write-ups: decisions, lessons, stories |

## Front matter (every file)

```yaml
---
id: docgen                 # unique, lowercase, used in links
title: DocGen
type: project              # profile | project | experience | research | skill | note
importance: 3              # 3 flagship, 2 notable, 1 minor (Atlas node size)
summary: One sentence a recruiter can read in five seconds.
dates: { start: 2026-06, end: 2026-09 }   # YYYY-MM; end: present if ongoing
role: What Sanjay did, in a few words
tags: [local-ai, ocr, fastapi]            # free-form topics
links: [aca-technologies, local-llms]     # ids of related files (Atlas edges)
repo: https://github.com/...              # public repo, or null
demo: https://...                         # live demo, or null
sources: [resume, DocGen/README.md]       # where every fact came from
---
```

## Body (projects)

`## Problem` · `## What I built` · `## Architecture` · `## Key decisions` ·
`## Results` · `## Limitations and next steps`

Other types use whatever headings fit, but every fact must be traceable to `sources`.
