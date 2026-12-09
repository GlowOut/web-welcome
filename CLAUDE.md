# GlowOut partner website (web-welcome)

Static marketing site for partners at helloglowout.com, served by GitHub Pages (Jekyll, see `_config.yml`). Sibling repos: `a:\web-main` (Laravel API), `a:\app-partner`, `a:\app-glowout`. This file is in the `_config.yml` exclude list so it isn't published; keep any new notes files out of the site the same way.

**Before starting:** `git fetch` and `git status -sb`, then `git pull --ff-only`. The user also pushes to `main` from other devices and Cursor agents, so local is often behind.

**No branches:** work and commit on `main`. Never create feature, fix or worktree branches, and don't open pull requests from new branches. Pull before pushing and never force-push `main`. (User decision, Dec 2026: parallel branches from different sessions drifted apart and changed the same files.) A push to `main` publishes the site.
