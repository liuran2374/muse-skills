---
name: svgdiagram
description: Generate publication-grade SVG diagrams locally from 1,073 templates (mind maps, flowcharts, timelines, matrices, architecture, comparisons, infographics) by writing JSON content. Use for Douyin tutoring 图文 diagrams and any chart/diagram request where exact text matters. Zero API cost, works offline, Simplified Chinese supported.
---

# svgdiagram 图表生成

Installed at `~/workspace/tools/svgdiagram/` (svgdiagram-ai v0.4.0, Node 24).
CLI: `~/workspace/tools/svgdiagram/node_modules/.bin/svgdiagram-ai`
Upstream: https://github.com/tonyzedginidze/svgdiagram (AGPL; generated outputs unrestricted)

## Workflow

1. Search templates by content shape, in Chinese:
   `svgdiagram-ai search "思维导图" --language zh-Hans`
   Categories: process/flowchart（步骤）, timeline/roadmap（时间）, cycle（循环）,
   funnel（漏斗）, org-chart/tree/pyramid/mind-map（层级）, comparison/table/matrix/swot（对比）,
   architecture/layers/hub-and-spoke（系统）, chart/stats（数字）, list/cards（要点）.
2. Inspect schema + example:
   `svgdiagram-ai design <template-id> --language zh-Hans --example`
3. Write content JSON matching the example structure. Keep labels short;
   Chinese text renders with embedded Noto Sans SC.
4. Render:
   `svgdiagram-ai render <template-id> --language zh-Hans --parameters content.json --style color --appearance light --out out.svg`
   Styles: clean / mono / color; appearance: light / dark.
5. Convert SVG to PNG for chat/Douyin delivery with headless Chromium
   (playwright cache), window size = SVG dimensions, scale factor 2:
   `~/.cache/ms-playwright/chromium-1248/chrome-linux64/chrome --headless --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --screenshot=out.png --window-size=<W>,<H> file://<abs path>.svg`
   Verify the PNG visually before delivering.

## Notes

- Verified 2026-12-31: mind-map template with Chinese tutoring content
  rendered cleanly (example in ~/workspace/tools/svgdiagram/example.png).
- For Douyin 图文 (vertical), prefer vertical templates or pad/crop the
  PNG to 3:4; most templates are landscape.
- Never hand-write raw SVG when a template fits.
- Reinstall if missing:
  `cd ~/workspace/tools/svgdiagram && npm install --allow-remote=root https://github.com/tonyzedginidze/svgdiagram/releases/download/v0.4.0/svgdiagram-ai-0.4.0.tgz`
