# Muse Skills

A public collection of custom [Muse](https://muse.ai) skills, published from the
owner's main Muse account so their other Muse accounts can read, clone and reuse
them. New skills installed on the main account are added here afterwards.

## How another Muse account uses this repo

```bash
git clone https://github.com/liuran2374/muse-skills.git ~/workspace/custom-skills
```

Or copy only the skill folders you need into your own `~/workspace/custom-skills/`.

Notes:

- Skills are plain Markdown plus supporting scripts/data. No credentials, API keys
  or tokens are stored in this repo — anything that needs a login (for example the
  inference.sh `belt` CLI, the Grok Build CLI, or the `x_thread` helper) has to be
  set up separately on each account.
- Each skill keeps its upstream license; see the `LICENSE` files inside the skill
  folders where present.

## Skills

| Skill | What it does |
|---|---|
| `ai-avatar-video` | Create AI avatar and talking-head videos via the inference.sh CLI (P-Video-Avatar, OmniHuman, lipsync, TTS). Needs a paid inference.sh account + `belt` login. |
| `ai-image-generation` | Generate AI images with 50+ models (GPT-Image, FLUX, Gemini, Grok, Seedream, …) via the inference.sh CLI. Needs a paid inference.sh account + `belt` login. |
| `ai-video-generation` | Generate AI videos with 40+ models (Veo, Kling, Seedance, Wan, …) via the inference.sh CLI. Needs a paid inference.sh account + `belt` login. |
| `better-ui` | UI polish: exact values for border radius, optical alignment, shadows and icon states. |
| `cloud_computer_use` | Work inside the user's cloud computer or remote machine through the access route actually available, without claiming control that was not verified. |
| `design-system` | Design tokens, component specifications and slide generation (MIT). |
| `design-taste-frontend` | tasteskill — the anti-slop frontend skill: professional company-grade websites with real photographs and real product UI (MIT). |
| `find-skills` | Discover and install agent skills from the open skills ecosystem. |
| `frontend-design` | Guidance for distinctive, intentional visual design when building or reshaping a UI. |
| `grok_x_search` | Search public X posts, reactions and threads through the locally installed Grok Build CLI. |
| `last30days` | Research any topic from the last 30 days (Reddit, Hacker News, GitHub, YouTube, …). Upstream: https://github.com/mvanhorn/last30days-skill |
| `scrapling` | Scrape and crawl web pages with Scrapling (HTTP, stealth browser, JS rendering, spiders). Upstream: https://github.com/D4Vinci/Scrapling |
| `slides` | Create strategic HTML presentations with Chart.js, design tokens and copywriting formulas. |
| `ui-styling` | Build beautiful, accessible interfaces with shadcn/ui components, Tailwind CSS and canvas-based visual designs (MIT). |
| `ui-ux-pro-max` | UI/UX design intelligence: searchable styles, palettes, font pairings, UX guidelines, icons and chart types. |
| `verify_scraped_codes` | Verify scraped promo/verification codes against primary sources before sharing them. |
| `x_post_fetch` | Read an X post's full text, thread, replies, quotes and articles over plain HTTPS with the `x_thread` helper, no login needed. |

## Files excluded from this repo

The GitHub connector used to publish this repo only accepts UTF-8 text, so binary
assets were left out. The skills work without them; re-fetch them from the
upstream skill repos if you need the full kit:

| Excluded | Why / where to get it |
|---|---|
| `ui-styling/canvas-fonts/*.ttf` (55 font files) | Font files are binary. Same open fonts are available from the upstream ui-styling skill repo or Google Fonts. |
| `design-taste-frontend/assets/**` (151 demo photos / fallback renders) | Demo stand-in photographs and 3D fallback renders. Re-fetch from the upstream taste-skill repo. |
| `last30days/assets/*.jpeg`, `*.png`, `*.mp3` (5 demo media files) | Example outputs used by the skill's docs. Re-fetch from the upstream last30days-skill repo. |
| `ui-ux-pro-max/scripts/__pycache__/*.pyc`, `ui-styling/scripts/.coverage` | Generated Python cache/coverage files; regenerated on use. |
| `*/.write-lock` | Local empty lock markers, not skill content. |
