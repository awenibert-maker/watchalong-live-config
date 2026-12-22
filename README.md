# Watch-along livestream configuration skill

A reusable Codex skill for preparing default watch-along digital-human livestream rooms across FaceMarket, FastDH, VivaLive Manager, and VivaLive.

## Install

Copy this directory into a Codex project's `.agents/skills/` directory. The skill is self-contained for the room workflow. The separate `fastdh-live-package` and `fastdh-console-upload` skills belong to the show-scheduling workflow. For default watch-along, use the relevant FastDH field and API references.

## Create a room folder

```bash
python3 scripts/create_room.py 1222 HostName --root "/path/to/数字人直播间/1218_陪看类直播间/配置资产"
```

This creates `1222_陪看_HostName/` with the five platform/preparation folders. It does not copy media, contact services, or configure any account.

See `references/platform-mapping.md` for ID relationships and `references/media-preparation.md` for TS/H.264 preparation.

## Scope and privacy

The skill contains reusable process rules and no room assets or credentials. It does not publish, start a livestream, or store account secrets. A human currently handles Manager background-video upload.
