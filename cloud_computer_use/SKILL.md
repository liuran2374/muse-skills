# Use a cloud computer

## Verify the access route first

- Ask which machine the user means and how you are expected to reach it before you claim any access

- Read the user's machine list or dashboard file with `muse.read` and treat it as a description of the machines, not as proof of a connection

- Check the actual route for that machine, such as a browser console, a remote desktop link, or an SSH address, and name the route you verified when you report back

- Open the provider console with `browser.browse` and carry the machine name and the login account into that task

- Say plainly when no direct route exists and you can only work through the browser console, and do not describe a machine as directly connected until you have used that route

- Report a step as done only after you have seen it complete, and say which step is still waiting when login or restore has not finished

## Check what the user can see before you hand them control

- Treat a screenshot or a report from the user as the current state of a window you pushed to them, and do not call it old or already fixed until the user confirms the change on their own screen

- Ask the user to confirm what they see in a pushed window before you tell them it is a browser, a desktop, or a terminal, and name only what you have verified yourself

- Read a page yourself before you tell the user to tap, long press, or switch anything on it, and name only the controls you have seen on that page

- Check whether a page is a list on the web or an app with controls before you tell the user to use it as an app, and say which one it is

- Offer the agent run route first when the user must type into a remote desktop from a phone, and warn them that the phone keyboard and paste may not work there

## Separate the accounts and codes

- Keep the console login, the account you are registering, and any invite code as three separate facts, and confirm each one with the user before you start

- Ask how a verification code will reach you, and use only the address or device the user named for that code

- Read what the login page actually asks for before you use a code, and match the code to that method

- Use a time based authenticator code only when the page asks for the authenticator app, a code from a named page only when the page names that page, and a backup code only when the page offers a backup code option

- Send each code only for the method it belongs to

- Discard a code the page says is wrong or expired and do not send it again

- Stop using the protected code path for that site after it reports DomainMismatch and ask the user to read the digits in chat instead

- Enter a code key by key when you type it through a terminal or remote input, and check the echo matches the code exactly before you submit it

- Enter the same code cleanly again when a submission was rejected only because extra characters were added in transit, and ask for a new code only when the page says the code itself is wrong or expired

## Stop a failing login loop

- Try a verification method at most twice, and stop asking for another code of the same kind after the second rejection

- Offer a different method after the second rejection, such as approving the sign in on a trusted device, using the authenticator app, or using a backup code the page offers

- Pause the login and explain the lockout risk when every method you tried has been rejected, instead of asking for more codes

- Tell the user what is still blocked and what you need to resume, and keep the settled facts ready so the next attempt does not ask for them again

- Prepare the work that needs no login first, such as the script and the config template, so the logged in session stays short

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector

## Alternatives for better results

- Ask the user to sign in on a device they have used before when the browser login keeps rejecting codes

- Offer to do the setup and the checks that need no login, and resume the logged in steps later

- Suggest a pause and a fresh attempt later when repeated codes keep failing, rather than burning more codes in the same session
