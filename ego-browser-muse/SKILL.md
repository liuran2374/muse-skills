---
name: ego-browser-muse
description: Drive ego lite browser on the user's Windows PC from Muse (via SSH + scheduled task). Use when user asks to use ego lite / ego browser, or a task needs the PC browser with its logins in an isolated Space.
---

# ego lite from Muse

ego lite 0.6.6.32 is installed on the user's Windows PC. Muse drives it remotely;
there is no direct MCP link to this VM.

## How to run a script

Write a complete JS script per round to a local .mjs file, then:

```bash
~/workspace/custom-skills/ego-browser-muse/scripts/ego-run.sh /path/to/round.mjs [timeout_s]
```

The wrapper uploads the script to `C:\Users\liuran\ego-muse\` over SSH and runs
`ego-browser.exe nodejs` through a one-shot non-elevated scheduled task.
Direct SSH execution fails: ego rejects elevated sessions
("ego lite closed the connection because ego-browser is running as administrator").
SSH to the PC is flaky (banner timeouts); the wrapper retries.

## API

Full guide: `references/ego-browser-guide-v2.3.1.txt` (from `ego-browser skill`).
Refresh it after ego upgrades. Core pattern:

```js
const task = await createTaskSpace("goal name");   // first round
const page = task.page("p1");
await page.goto("https://example.com");
console.log(await page.snapshot());
```

Later rounds: `useTaskSpace("goal name")`. When done, new round:
`await task.finish({ keep: [] })`.

Rules from the guide: one goal one space; do not close user's pages;
stop if user takes over; snapshot before screenshot; not Playwright —
only listed APIs, else `page.evaluate()` / `page.cdp()`.

## Boundaries

- ego lite is NOT the default browser (Edge stays default); do not set it.
- Ant/Shard fingerprint browsers hold the Douyin logins; do not move those
  accounts into ego unasked.
- Verified 2027-01-01: example.com snapshot round-trip works end to end.
