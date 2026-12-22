# Four-platform mapping

## FaceMarket

- Keep the main avatar and 1v1 avatar as separate records.
- Normal setup: main = Advanced + Hithink; 1v1 = Basic + GPT-5.5.
- Select an available voice based on host presentation and character. Verify current UI/API values rather than inferring them from a temporarily selected tab.
- Bind the room knowledge file to 1v1 only, unless the user changes this rule.

## FastDH

- Create one Agent and one scenario per live room.
- Store Agent/Soul and knowledge assets in `平台2_FastDH`.
- Default watch-along does not use show scheduling. Do not import program scripts or rule sets from a show-format room without the user's direction.
- Use batch package tooling only if its package requirements support this room type. Save, re-read, and compare the final configuration.

## VivaLive Manager

- Connect the main FaceMarket avatar and the FastDH scenario.
- Prepare the picture-in-picture background video as TS/H.264.
- Upload the TS file through a verified API or Manager form, then read the saved room to confirm it is attached. Media preparation alone does not complete Manager setup.

## VivaLive operations

- Connect the Manager room ID.
- The current project rule uses the 1v1 FaceMarket avatar ID in VivaLive's avatar field. Manager uses the main avatar ID. Keep these fields distinct and follow a newer explicit user correction if provided.
- Assign a unique user ID from the team's authoritative roster. Never include that roster in a public skill repository.
- Set title, host image, cover, category, and enabled/launch settings as requested. Read back saved values.

## Identifier checklist

| Field | Expected source |
|---|---|
| Manager avatar | FaceMarket main avatar |
| Manager Agent/scenario | FastDH scenario |
| VivaLive room | Manager room ID |
| VivaLive avatar | FaceMarket 1v1 avatar |

Confirm IDs at the time of setup; never reuse example IDs.
