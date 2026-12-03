# Verify scraped codes before you share them

## Tell an aggregator from a primary source

- Treat a site that collects codes from many posts as an aggregator, not as proof that a code exists or works.

- Treat a keyword match as a weak signal, because a post can mention a code without publishing one.

- Treat a reply count or a freshness label on an aggregator as a guess, not as evidence that a code is still usable.

- Check how old the aggregator feed is before you trust it, and stop using a feed that has not updated for days.

## Verify each code before you report it

- Read the original post for each code, and confirm the post itself publishes that exact code.

- Use the official invite page of the service as a second check when you cannot open the original post, and confirm the code appears there in the official invite link.

- Treat a code as unverified when you cannot open the original post and cannot open the official invite page.

- Do not report an unverified code as usable, and do not mix verified and unverified codes in one list.

- Check a code against your record of codes already tried, already used, or already shown to be false, and do not report it again.

## Report only what you verified

- Report a code only after you have verified it, and name the source you verified it against for that code.

- Say plainly when you could not verify a code, and say which source you tried and why it did not open.

- Keep the verified list short, and leave out any code you could not verify.

- Update your record after the user tries a code, so a failed code is not sent again in a later run.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to try a verified code first when several codes look similar, and report the result before you send more.

- Search the official channels of the service for a fresh code when every aggregator feed is stale.

- Wait for a fresh verified code instead of sending an old unverified one.
