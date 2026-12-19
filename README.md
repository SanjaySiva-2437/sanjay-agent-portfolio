# Sanjay's AI-agent portfolio

A portfolio run by a team of AI agents. See [CLAUDE.md](CLAUDE.md) for the design and
[PROGRESS.md](PROGRESS.md) for current status.

## Run it on Windows

You need Python 3.11, Node 24 and Git. In PowerShell, from this folder:

```powershell
.\scripts\setup.ps1   # once, and after packages change
.\scripts\dev.ps1     # website on http://localhost:3000, API on http://localhost:8000
.\scripts\check.ps1   # the same checks as CI
```

If PowerShell refuses to run scripts, run
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that window first.

No `.env` file is needed yet. `.env.example` lists every setting.

## Layout

| Folder | Contents |
|---|---|
| `web` | Next.js website, deployed on Vercel |
| `api` | FastAPI backend, deployed on Render through `render.yaml` |
| `config` | Models, limits and the repo allow-list, validated when the API starts |
| `knowledge` | The facts agents may use. `knowledge/raw` is private and ignored by Git |
| `evals` | Test questions, from Phase 3 |
| `scripts` | PowerShell scripts for setup, development and checks |
