# GlowOut partner website (web-welcome)

Static marketing site for partners at helloglowout.com, served by GitHub Pages (Jekyll, see `_config.yml`). Sibling repos: `a:\web-main` (Laravel API), `a:\app-partner`, `a:\app-glowout`. This file is in the `_config.yml` exclude list so it isn't published; keep any new notes files out of the site the same way.

**Before starting:** `git fetch` and `git status -sb`, then `git pull --ff-only`. The user also pushes to `main` from other devices and Cursor agents, so local is often behind.

**No branches:** work and commit on `main`. Never create feature, fix or worktree branches, and don't open pull requests from new branches. Pull before pushing and never force-push `main`. (User decision, Dec 2026: parallel branches from different sessions drifted apart and changed the same files.) A push to `main` publishes the site.

## Speed (keep it fast)
- **Icons:** the site loads a cut-down Font Awesome with only the icons it uses. After adding a new `fa-` icon, run `tools/build_icons.py` (steps are at the top of the file), or it shows as an empty box.
- **Fonts, store badges and icons are served from this repo.** Don't add links to Google Fonts, cdnjs or other sites back into the page head: they were the main cause of slow phone loads.
- **Images:** resize to about twice the size shown and save as WebP. Always set `width` and `height` so the page doesn't jump while loading.

## Pages
- `index.html` is edited by hand. **`features.html`, `pricing.html`, `freelancers.html` and `salons.html` are generated:** never edit them directly. Change `tools/build_pages.py`, or the menu, footer, features or pricing section in `index.html`, then run `python3 tools/build_pages.py`. It also writes `sitemap.xml`.
- Partners log in at `https://glowout.me/partners/`, not on this site.
- **No ratings in the search data** unless the reviews are real and shown on the page. A made-up 4.8 from 150 was removed in Dec 2026.
