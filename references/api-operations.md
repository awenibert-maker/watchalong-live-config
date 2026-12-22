# API-first room operations

Use a separate, authorized session for each platform. Read the current platform documentation and, for a web-only flow, inspect the current page's requests before using an internal endpoint. Endpoint names and payloads can change. Keep passwords, keys, tokens, and cookies in the OS keychain, process memory, or an untracked secret store; never add them to this repository or room snapshots.

## Resume safely

1. Look up a room by its known ID and by host/title before creating a new record. Use the current platform response, not an old local snapshot, to determine whether a step is complete.
2. Read detail and compare every field to be changed. Skip a write when it is already correct.
3. For an update, send the platform's full required editable payload while changing only intended fields. Carry its version or update timestamp and a fresh idempotency key when required. A conflict means read again and re-evaluate; do not blindly retry.
4. Read the record again after saving. Check target fields and unrelated editable fields. Record the returned ID and current state in the room's local platform folder.
5. Limit retries to transient failures. Stop after a validation, authorization, or version conflict that cannot be resolved by a fresh read.

## Platform specifics

- **FaceMarket:** the public API can create an avatar when a hosted video URL or template ID is available. The known public API does not cover every local video upload, knowledge binding, or existing-avatar edit. Check the current interface for those steps. Main and 1v1 avatars are separate records. Load voice options separately in Advanced and Basic, then choose the same available voice for both.
- **FastDH:** create or reuse one Agent and scenario. Use an authenticated console API where verified; read back status, persona, knowledge and scenario association. The default watch-along does not require show scheduling.
- **VivaLive Manager:** read detail before editing. For an existing LOCAL room, a verified `PUT /vih/manager/v1/admin/live-rooms/{roomId}` update carries the full editable room configuration, current `version`, and a new `Idempotency-Key`. Its `avatarId` is the main live avatar; `agentId` is the FastDH scenario ID. Upload endpoints must be verified for the current environment. Confirm uploaded media is attached to the room, not merely present in an asset library.
- **VivaLive operations:** read categories and the existing room list first. The verified room detail and list operations are `POST /live-room/v1/detail` and `POST /live-room/v1/list` under the authenticated admin API. Create or update only after checking uniqueness of `userId` and Manager room ID. An update is a full editable payload and uses `expectedUpdateTime`; a version conflict requires a new read. Its `avatarId` is the **1v1** avatar. Read back `category`, `cover`, `userAvatarUrl`, `vivaliveRoomId`, `avatarId`, and `enabled`.

For this project, the current local API documents are in `项目记忆库/平台与工具.md` and `公共参考资料/VivaLive平台3_激活后台接口文档.md` outside this public skill. Check them when available; never copy account details or live IDs into the skill.
