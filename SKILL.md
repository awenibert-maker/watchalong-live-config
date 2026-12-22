---
name: watchalong-live-config
description: Prepare and configure default watch-along digital-human livestream rooms across FaceMarket, FastDH, Manager, and VivaLive. Use when building reusable room assets or onboarding a room; default watch-along has no show scheduling.
---

# Watch-along livestream configuration

Use this skill for a digital host watching a prerecorded video with viewers. Keep the prerecorded video as picture-in-picture beside the live avatar. The default format has no show/program scheduling.

## Start with a clean room folder

Before creating assets or entering any platform, create a room folder named `MMDD_陪看_主播名` with these five subfolders:

- `配置前`
- `平台1_FM`
- `平台2_FastDH`
- `平台3_Manager`
- `平台4_VivaLive`

Use `scripts/create_room.py` to create the folder skeleton. `配置前` holds the source background MP4 and avatar image/video bases. The main avatar video base and the 1v1 video base can instead live in `平台1_FM`. Keep only the selected final assets and current config files in the room folder; do not leave rejected cover versions or working drafts there.

## Prepare the room

1. Read the user's room description and confirm details only when an ambiguity affects what will be generated. Treat user descriptions as facts about the video; do not claim the avatar can see the current playback position.
2. Create separate material for the main avatar and 1v1 avatar. Give the character a useful, detailed profile, but keep invented biography clearly fictional and avoid stating it as a fact about the footage.
3. Select a voice that matches the host's gender presentation and personality. Keep the same host's voice consistent across Basic and Advanced unless the user asks otherwise. The user may review the selected voice later.
4. Bind FaceMarket knowledge only to 1v1 unless the user gives a new rule. Do not add show scheduling to the default watch-along.
5. Prepare a Manager background in MPEG-TS with H.264 video. Inspect the input streams first. If it is already H.264 with compatible audio, stream-copy it; otherwise transcode video to H.264. A sample command is in [media-preparation.md](references/media-preparation.md).
6. Generate a vertical cover at 1125 × 2250, JPG/JPEG/PNG, under 2 MB. Use the actual video action, a distinct host expression with a clear outline, a readable title, and a magnified detail connected to the main action. Store the final cover in the Manager folder and make it available to VivaLive.

## Configure the four platforms

Follow [platform-mapping.md](references/platform-mapping.md) to keep identifiers and fields from crossing platforms.

- **FaceMarket:** create/configure a main avatar and a 1v1 avatar. The usual model setup is Advanced + Hithink for main and Basic + GPT-5.5 for 1v1. Confirm the actual available voice options before saving. Put prompts, profile text, and the 1v1 knowledge file in the FM folder.
- **FastDH:** prepare the Agent, scenario, Soul/persona, and relevant knowledge. Use the relevant FastDH field and API references for this default watch-along format. The separate FastDH package-generation and console-upload skills belong to the show-scheduling workflow. Save, read back, and compare the actual scenario configuration. Do not apply a program/schedule package to a default watch-along room.
- **Manager:** connect the main FaceMarket avatar and FastDH scenario. The user currently handles the background-video file upload when required; prepare the TS/H.264 file first, then continue with the remaining fields.
- **VivaLive:** connect the Manager room and the corresponding 1v1 avatar ID (this differs from Manager's main-avatar field). Set the room category, title, host image, and cover. Choose a unique user ID from the team's authoritative roster.

If an ID mapping conflicts with a newer user instruction or current platform behavior, stop and confirm before saving. Never assume that two similarly named ID fields mean the same thing.

## Finish and report

Read back saved values from all platforms where possible. Check these links as one chain: main avatar → FastDH Agent/scenario → Manager room; 1v1 avatar → VivaLive avatar field. Report saved values separately from items only prepared locally. Do not claim playback, voice quality, or live behavior was verified unless it was actually tested.

Do not put credentials, API keys, cookies, private room rosters, or real platform identifiers in this reusable skill or its examples. Keep user-specific values in the room's local files.
