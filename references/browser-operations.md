# Ego Lite browser operations

When browser interaction or Computer Use is required for any of the four platforms, the default browser is Ego Lite via `ego-browser`. Prefer verified independent API calls for routine configuration. Use browser automation for interactive authorization, inspecting the current interface or unverified endpoints, editing forms, and upload workflows that require the portal.

## Connect on the current computer

- Install Ego Lite from https://lite.ego.app/ and complete its first-run onboarding. The `ego-browser` companion Skill can be installed via `npx skills add citrolabs/ego-lite`; follow its installed system-specific instructions when needed.
- On macOS, if the CLI is installed but missing from PATH, use `export PATH="$HOME/.local/bin:$PATH"`. On Windows PowerShell, run `Get-Command ego-browser`; reopen the terminal after onboarding or use the CLI's installed full path if it is not yet visible.
- Before starting each browser task, run `ego-browser skill`. Read the output through the end-of-guide marker and follow the installed version's actual API. Do not assume Playwright-compatible APIs. If macOS sandbox restrictions prevent connecting to the local app, request the needed execution permission using the host's normal approval mechanism.
- If interactive Windows installation prompts or browser sign-in are required, let the user complete them. Do not print credentials, cookies, one-time login codes or tokens.

## Work in an independent task space

Use `ego-browser nodejs` with the current guide and one named task space per goal. Navigate its own page to the appropriate official platform entry:

| Platform | Portal |
| --- | --- |
| FaceMarket | `https://facemarket.ai/dashboard/settings/avatar` |
| FastDH | `https://www.vivalive.ai/fastdh-front/ops/fastdh` |
| Manager | `https://manager.vivalive.ai/rooms` |
| VivaLive operations | `https://www.vivalive.ai/vivalive-management/#/categories` |

Read `page.snapshot()` before interacting with elements. Use observed refs or stable selectors, and wait for specific results after each action. Use `page.setInputFiles()` or the Ego file chooser API when the official portal requires an upload; use absolute paths on the current machine. Follow the current guide for screenshot-based input if necessary. When a web API is verified and requires the active portal session, use `page.fetch()` with the appropriate same-origin relative URL and validate its business result. Keep credentials and session data out of output.

Example, on Windows PowerShell after installation and onboarding:

```powershell
ego-browser skill
ego-browser nodejs -e "const task = await createTaskSpace('watchalong room setup'); const page = task.page('p1'); await page.goto('https://facemarket.ai/dashboard/settings/avatar'); console.log(await page.snapshot());"
```

The example opens the actual portal. Continue in the same task space in later rounds with `useTaskSpace()`. Follow the current guide for authentication handoff, popups, uploads, observing errors and reclaiming control. When the goal is complete, finish the task space in a separate round using `task.finish({keep: []})`, unless the user explicitly needs to keep a result page. Never close pages owned by the user.

If a login, permission prompt, or CAPTCHA requires the user's involvement, hand off the task space using the documented Ego method and resume when the user confirms. If a browser operation fails, observe and recover in the same space; only use another browser when Ego cannot complete the required step and the user has been informed. Always read back and verify actual platform state after a save or upload.

## Verification status

On macOS, Ego Lite v2.3.1 successfully opened all four real portals in parallel. The test covered FaceMarket avatar/knowledge navigation, FastDH agent and knowledge settings, Manager room search/detail/editor, and VivaLive login, search and editor. No connection or operation timed out; the user concurrently used the computer and reported no impact. The test did not submit configuration changes or verify long uploads, publishing or playback. On another computer, verify the installed browser, account and portal access before making changes.
