# PROGRESS.md

Claude Code updates this file at the end of every session.

## Current phase
Phase 0: finished locally on 2026-12-19. Going live needs Sanjay's steps below.

## Done
**Phase 0: setup**
- Local Git repo on `main`. Secrets, `node_modules`, venvs and `knowledge/raw` are ignored.
- `web`: Next.js placeholder page with a link to the classic site and a live API status line.
- `api`: FastAPI with `/health`. It validates everything in `config` at startup.
- `config`: `models.yaml` (7 agents; dev, free and paid modes), `repos.yaml` (empty),
  `limits.yaml` (placeholder numbers, not enforced yet).
- `scripts`: `setup.ps1`, `dev.ps1`, `check.ps1`.
- Deployment files: `render.yaml` and `.github/workflows/ci.yml`.

Verified on this PC: lint, types, 10 API tests, 5 web tests, the production build, and the
page reaching the API in a browser on desktop and mobile sizes.
Not verified: CI and the live deployments. They can't run until the steps below are done.

## Next
- Phase 1: draft the knowledge base from the material in `knowledge/raw`.

## Waiting on Sanjay

### Needed for Phase 1
- [ ] Put raw material in `F:\sanjay-agent-portfolio\knowledge\raw`: resume, project READMEs,
      internship notes, numbers, screenshots. Git ignores this folder, so keep a backup.

### Put the site online (can be done at any time, in this order)

Button names may differ slightly if a site has changed its layout.

**Step 1. GitHub: create the repo and push**
- [ ] 1. Open https://github.com/new and sign in.
- [ ] 2. Repository name: `sanjay-agent-portfolio`. Choose **Private** (you can change it later).
- [ ] 3. Leave the README, .gitignore and licence options off. Click **Create repository**.
- [ ] 4. Open PowerShell and run these one at a time, with your GitHub username in the second:
  ```powershell
  cd F:\sanjay-agent-portfolio
  git remote add origin https://github.com/YOUR-USERNAME/sanjay-agent-portfolio.git
  git push -u origin main
  ```
- [ ] 5. If a sign-in window opens, choose **Sign in with your browser** and approve it.
- [ ] 6. On the repo page, open the **Actions** tab. Wait for the **CI** run to turn green.
      If it turns red, tell Claude Code.

**Step 2. Vercel: deploy the website**
- [ ] 1. Open https://vercel.com/new and sign in.
- [ ] 2. Find `sanjay-agent-portfolio` and click **Import**. If it isn't listed, use the link to
      adjust GitHub permissions and give Vercel access to this one repo.
- [ ] 3. Next to **Root Directory**, click **Edit**, choose `web`, and confirm.
- [ ] 4. Leave everything else alone and click **Deploy**.
- [ ] 5. Copy the site's address, such as `https://something.vercel.app`. The page will say the
      agents' server is offline. That is expected until Step 4.

**Step 3. Render: deploy the API (free)**
- [ ] 1. Open https://dashboard.render.com and sign up with GitHub.
- [ ] 2. Click **New**, then **Blueprint**. Connect `sanjay-agent-portfolio`, giving Render access
      to this one repo if asked.
- [ ] 3. Render reads `render.yaml` and asks for `CORS_ORIGINS`. Paste the Vercel address from
      Step 2, with `https://` and no slash at the end.
- [ ] 4. Check that the plan says **Free**, then click the button to apply or deploy.
      The region is Singapore, which can't be changed later. To use another one, tell Claude
      Code before this step.
- [ ] 5. When it is live, copy its address, such as `https://something.onrender.com`. Add `/health`
      to the end in your browser. You should see `{"status":"ok"}`.

**Step 4. Connect the two**
- [ ] 1. In Vercel, open the project, then **Settings**, then **Environment Variables**.
- [ ] 2. Add `NEXT_PUBLIC_API_URL` with the Render address as its value, with no slash at the end. Save.
- [ ] 3. Open **Deployments**, click the **...** menu on the newest one, then **Redeploy**.
- [ ] 4. Open the site. The status line should turn to "online". It can take about a minute if
      the API was asleep.

### Needed for Phase 2 and later
- [ ] Phase 2: create a Supabase account.
- [ ] Phase 2: create accounts with the chosen model provider(s).
- [ ] Phase 3: decide which public repos Codewright may read (`config/repos.yaml`).
- [ ] Phase 7: create a Resend account.
- [ ] Phase 8: choose the production model mode, `free` or `paid`, **together with** always-on
      hosting (see "Revisit at Phase 8").

## Revisit at Phase 8
- **Always-on hosting:** Render's free tier sleeps after 15 idle minutes and takes about a minute
  to wake. Decide whether to pay for always-on hosting (Render paid, or Railway) at the same
  time as the free/paid model decision, since both set the monthly running cost.

## Decisions log
- Models: open-source only. Dev on Ollama; production supports both free and paid modes.
- 2026-12-19, Sanjay: stay on Render's free tier for now; revisit at Phase 8.
- 2026-12-19: Python 3.11 for the API, for AI library compatibility. `uv` manages packages.
- 2026-12-19: TypeScript stays below 6.1 and ESLint on 9, because Next's lint plugins don't
  support newer versions yet. ESLint 9 is no longer maintained, so upgrade when they do.
- 2026-12-19: Render deploys only after CI passes. Vercel deploys on every push.
- 2026-12-19: the placeholder page is hidden from search engines (`robots` in
  `web/app/layout.tsx`). Remove that when the first usable version ships in Phase 4.

## Findings (provider limits, prices, eval results)
Checked 2026-12-19:
- Render free: 512 MB RAM, 0.1 CPU, 750 hours a month per workspace, sleeps after 15 idle minutes.
  Memory is tight for the Phase 2 embedding model: use a lightweight runtime and measure it.
- Railway Hobby: $5 a month, including $5 of usage.
- This PC: RTX 3060, 16 GB RAM. Ollama has `llama3.2:3b`.
- `uv`'s default cache in AppData fails inside the Claude desktop app, so the scripts set
  `UV_CACHE_DIR` to `.cache\uv` in the project.
- FastAPI's test client shows a harmless deprecation warning about `httpx`.
- Model provider limits and prices: not checked yet (Phase 2).
