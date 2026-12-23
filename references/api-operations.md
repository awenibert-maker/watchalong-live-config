# API-first room operations

Use a separate, authorized session for each platform through [authentication.md](authentication.md) and `scripts/credentials.py`. Read the current platform documentation and, for a web-only flow, inspect the current page's requests before using an internal endpoint. Endpoint names and payloads can change. Keep passwords, keys, tokens, and cookies in the OS keychain, process memory, or an untracked secret store; never add them to this repository or room snapshots.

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

The endpoint references below can be used from any computer. Validate current request bodies and version fields against the current official interface before writing. Never copy account details or live IDs into the skill.


## Additional verified paths for the four-platform workflow

All paths are relative to the respective session bases in [authentication.md](authentication.md).

- FaceMarket editor: POST `/vih/asset/avatar/v2/list`, `/vih/asset/avatar/v2/saveDraft`, `/vih/asset/avatar/v2/detailDraftByAvatarId`, `/vih/asset/avatar/v2/publish`; voice catalogue GET `/vih/asset/avatar/v2/ttsConfig/list` and POST `/vih/asset/avatar/v2/voiceTemplate/listByTtsUid`. Upload video with multipart `/vih/asset/video/v1/upload_and_get_cover` (`file`, `avatarId`), process with `/vih/asset/video/v1/process_uploaded_video_async`, poll the returned task and set the default resource with `/vih/asset/video/v1/set_default_figure_resource`. Knowledge routes include `/vih/asset/rag/v1/files/upload`, `/vih/dispatcher/api/rag/v1/knowledge-bases/create`, `/vih/asset/rag/v1/avatar-kb/bind`, and readback GET `/vih/asset/rag/v1/avatar-kb/{avatarId}`. Verify current import payload and readiness before binding. Publish only after readback.
- FastDH: GET/POST `/api/fastdh/bot-profiles`, PATCH `/api/fastdh/bot-profiles/{agentId}` with current `expected_updated_at`; GET/POST `/api/fastdh/bot-profiles/{agentId}/scenario-profiles`; POST `/api/fastdh/scenario-profiles/{scenarioId}/config-save` with category, status, name, config and expected_updated_at. Re-read the scenario list (not a guessed single-scenario detail path). Knowledge inventory GET `/api/fastdh/knowledge/inventory?profile_id={agentId}`; use current library and file upload routes under `/api/fastdh/bot-profiles/{agentId}/knowledge/`, then poll jobs until succeeded. Default watch-along does not import a show schedule.
- Manager: GET `/live-rooms`, GET `/live-rooms/{roomId}`, POST `/live-rooms` (creation route from frontend; confirm before use), PUT `/live-rooms/{roomId}` with current version and full required editable room configuration. Current LOCAL payload comprises name, hostName, accessSlug, covers, avatarId, agentId, roomType, brainRoute, backgroundVideos, backgroundVideoResolution and version. Inspect current interface for any additional required fields or uploads.
- VivaLive: POST `/live-category/v1/list`, `/live-room/v1/list`, `/live-room/v1/detail`, `/live-room/v1/create`, `/live-room/v1/update`, and multipart `/public-assets/v1/upload` (`file`). Create with verified unique userId and room ID; use latest detail for full update payload (roomId, userId, name, cover, userName, userAvatarUrl, broadcastMode, category, featured, sortNum, enabled, vivaliveRoomId, avatarId, intro, introLinks, quickComments, songRequest, socialLinks, tags and expectedUpdateTime from updateTime). Re-read and compare saved values. Business success code is `10000`; other platforms may use different conventions.
