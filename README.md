# Watch-along livestream configuration skill

A reusable Codex skill for preparing, configuring, and checking watch-along digital-human livestream rooms across FaceMarket, FastDH, VivaLive Manager, and VivaLive operations. It favors independent authenticated API sessions and readback where supported, with a UI fallback for unverified upload or edit flows.

## Install

Copy this directory into a Codex project's `.agents/skills/` directory. The skill is self-contained for the room workflow. The separate `fastdh-live-package` and `fastdh-console-upload` skills belong to the show-scheduling workflow. For default watch-along, use the relevant FastDH field and API references.

## Create a room folder

```bash
python3 scripts/create_room.py 1223 HostName --root "/path/to/数字人直播间/陪看类直播间/配置资产"
```

This creates `1222_陪看_HostName/` with the five platform/preparation folders. It does not copy media, contact services, or configure any account.

Run `python3 scripts/check_room.py /path/to/room` before uploading Manager assets. See `references/platform-mapping.md` for ID relationships, `references/media-preparation.md` for media specifications, and `references/api-operations.md` for resumable API operations.

## Scope and privacy

The skill contains reusable process rules and no room assets or credentials. Its local checker makes no network requests. Configuring, publishing, and uploading still require an authorized platform session; successful local media checks are not evidence of an online room or a working livestream.
