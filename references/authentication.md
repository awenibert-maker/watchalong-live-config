# Four-platform authentication

This skill loads a single user-local JSON file using `scripts/credentials.py`. Each computer has its own file. Follow the README to initialize and fill it. Never print the credential dictionary, request headers, login responses, session cookies, or tokens. Do not read the file into agent conversation context. Use the Python loader and session directly.

Credential lookup order is an explicit path, then `WATCHALONG_CREDENTIALS_FILE`, then `~/.config/watchalong-live-config/credentials.json`. The `facemarket.api_key` field is optional for the independently documented official public API. It is deliberately not attached to the website session requests. A FaceMarket or Manager web account email/password is required for the currently verified full editor workflow.

The helper logs into fixed HTTPS endpoints using each platform's own authorized account and unshared in-memory cookie jar. `PlatformSession.request` handles JSON or byte payloads, supports multipart uploads constructed according to verified interface contracts, and keeps authentication with the session. It returns parsed business data for the agent to validate. The call does not automatically retry failed writes. Supply version and idempotency fields when required. Never assume HTTP 200 implies business success.

Example from a project root (use only non-sensitive result summaries):

```python
from pathlib import Path
import sys

sys.path.insert(0, str(Path('.agents/skills/watchalong-live-config/scripts').resolve()))
from credentials import load_credentials, PlatformSession

credentials = load_credentials()
manager = PlatformSession('manager', credentials)
manager.probe()
# Manager relative path excludes the fixed /vih/manager/v1/admin prefix.
rooms = manager.request('/live-rooms?page=1&pageSize=1')
if str(rooms.get('code')) != '0':
    raise RuntimeError('Manager room list failed')
```

Keep one session per platform for a run. Use the following relative paths with the matching session:

| Session | Fixed base | Example read |
| --- | --- | --- |
| `facemarket` | `https://facemarket.ai` | `/vih/asset/avatar/v2/ttsConfig/list` |
| `fastdh` | `https://www.vivalive.ai/viva-live-fastdh` | `/api/fastdh/bot-profiles` |
| `manager` | `https://manager.vivalive.ai/vih/manager/v1/admin` | `/live-rooms?page=1&pageSize=1` |
| `vivalive` | `https://www.vivalive.ai/viva-live-business-admin` | POST `/live-room/v1/list` with `pageNo` and `pageSize` |

For web sessions, login and credential handling are implemented in the helper. If interactive authentication, account restrictions, or an interface change prevents independent authentication, use the official portal in Ego Lite with the user's authorized session; follow [browser-operations.md](browser-operations.md). See [api-operations.md](api-operations.md) for configuration and readback.
