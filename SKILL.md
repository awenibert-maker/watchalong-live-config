---
name: watchalong-live-config
description: Build and verify a watch-along digital-human livestream room across FaceMarket, FastDH, VivaLive Manager and VivaLive operations. Use for new room setup, continuation, or cross-platform configuration checks.
---

# Watch-along livestream configuration

Use this skill for a digital host watching a prerecorded video with viewers. Keep the prerecorded video as picture-in-picture beside the live avatar. The default format has no show/program scheduling. Treat room setup as a resumable chain: inspect existing records before creating anything, record each new ID locally, and verify every saved stage before advancing.

## Load the user's own platform credentials

Use [authentication.md](references/authentication.md) and the setup instructions in [README.md](README.md). Install and initialize the template on the current computer with `python3 scripts/credentials.py init` from the skill directory. Never overwrite an existing file. Read credentials through `load_credentials()` and authenticate using `PlatformSession` from `scripts/credentials.py`; never display or copy the actual values into conversation, tool commands, room files, or logs. The default file is `~/.config/watchalong-live-config/credentials.json`, and `WATCHALONG_CREDENTIALS_FILE` overrides it.

Before network configuration use `python3 scripts/credentials.py check` and, when authorized, `python3 scripts/credentials.py probe`. The probe authenticates and reads one business endpoint per platform. Continue on platforms whose access is verified. If a platform needs interactive authentication or its independent API is unavailable, use the authorized official portal through Ego Lite as described below. The optional FaceMarket public API Key is distinct from its web account and must only be used for the official public API.

## Use Ego Lite for browser operations

Use verified independent API sessions when available. Whenever a platform needs browser automation or Computer Use (including interactive login, form editing, uploads, and interface inspection), default to the `ego-browser` skill and Ego Lite browser. Before each browser task run `ego-browser skill` and read its current usage guide. If Ego is not installed on the current computer, follow [browser-operations.md](references/browser-operations.md) to install and connect it. Use its independent task space, page snapshots and element actions, with `page.fetch()` for verified same-origin authenticated API requests as needed. Keep the user's desktop free during configuration and avoid foreground-dependent browser automation. If Ego cannot carry out a required operation after appropriate recovery, explain the blocker and use a suitable fallback. Follow the Ego guide for handoff, consent prompts and finishing the task space.

## Start with a clean room folder

Before creating assets or entering any platform, create a room folder named `MMDD_陪看_主播名` with these five subfolders:

- `配置前`
- `平台1_FM`
- `平台2_FastDH`
- `平台3_Manager`
- `平台4_VivaLive`

Use `scripts/create_room.py` to create the folder skeleton. `配置前` holds the source background MP4 and avatar image/video bases. The main avatar video base and the 1v1 video base can instead live in `平台1_FM`. Keep only the selected final assets and current config files in the room folder; do not leave rejected cover versions or working drafts there. Reuse an existing room folder when resuming.

## Prepare the room

1. Read the user's room description and confirm details only when an ambiguity affects what will be generated. Treat user descriptions as facts about the video; do not claim the avatar can see the current playback position.
2. Create separate material for the main avatar and 1v1 avatar. Give the character a useful, detailed profile, but keep invented biography clearly fictional and avoid stating it as a fact about the footage.
3. Select a voice that matches the host's gender presentation and personality. Keep the same host's voice consistent across Basic and Advanced unless the user asks otherwise. The user may review the selected voice later.
4. Bind FaceMarket knowledge only to 1v1 unless the user gives a new rule. Do not add show scheduling to the default watch-along.
5. Prepare a Manager background in MPEG-TS with H.264 video and AAC audio. For horizontal knowledge videos intended for a vertical room, preserve the full frame and original audio while centering it in a 720×1280 black canvas. See [media-preparation.md](references/media-preparation.md). Run `scripts/check_room.py` against the final background and cover before upload.
6. Generate a vertical cover at 1125 × 2250, JPG/JPEG/PNG, under 2 MB. Use the actual video action, a distinct host expression with a clear outline, a readable title, and a magnified detail connected to the main action. Store the final cover in the Manager folder and make it available to VivaLive.

## Configure the four platforms

Follow [platform-mapping.md](references/platform-mapping.md) to keep identifiers and fields from crossing platforms. When the account and platform allow it, use an independent authenticated API session so setup does not occupy the user's browser; [api-operations.md](references/api-operations.md) defines the read–compare–save–readback pattern. Use the documented official API or the Ego Lite browser when an internal endpoint or upload flow has not been verified.

- **FaceMarket:** create/configure a main avatar and a 1v1 avatar. The usual model setup is Advanced + Hithink for main and Basic + GPT-5.5 for 1v1. Confirm the actual available voice options before saving. Put prompts, profile text, and the 1v1 knowledge file in the FM folder.
- **FastDH:** prepare the Agent, scenario, Soul/persona, and relevant knowledge. Use the relevant FastDH field and API references for this default watch-along format. The separate FastDH package-generation and console-upload skills belong to the show-scheduling workflow. Save, read back, and compare the actual scenario configuration. Do not apply a program/schedule package to a default watch-along room.
- **Manager:** connect the main FaceMarket avatar and FastDH scenario. Upload the prepared TS/H.264/AAC background and cover using a verified interface where available; otherwise complete the upload in the Ego Lite browser. Read the room detail back, including background media and cover URLs.
- **VivaLive:** connect the Manager room and the corresponding 1v1 avatar ID (this differs from Manager's main-avatar field). Set the room category, title, host image, and cover. Choose a unique user ID from the team's authoritative roster.

If an ID mapping conflicts with a newer user instruction or current platform behavior, stop and confirm before saving. Never assume that two similarly named ID fields mean the same thing.

## Finish and report

Read back saved values from all platforms where possible. Check these links as one chain: main avatar → FastDH Agent/scenario → Manager room; 1v1 avatar → VivaLive avatar field. Compare the main and 1v1 voice by actual provider and selected voice after each mode's available catalog is loaded. Confirm the unique user ID, category, cover, background, and enabled state. Record each stage as prepared, saved, read back, or playback verified; do not treat one stage as proof of another. Report the exact remaining blockers. Do not claim playback, voice quality, or live behavior was verified unless it was actually tested.

Keep actual credentials, API keys and cookies in the user-local credential file and in-memory sessions. Never put them in this reusable skill, room files or examples. Keep user-specific room IDs and private rosters outside the reusable skill.
