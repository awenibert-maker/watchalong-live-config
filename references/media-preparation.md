# Media preparation

## Source inventory

For each room, record which original MP4 is the watch-along background, which image/video is the main avatar base, and which video is the 1v1 base. Keep an untouched source copy. Use clear filenames such as:

- `素材_<主题>_原始视频.mp4`
- `底板_<主题>_数字人图片底板.png`
- `底板_<主题>_数字人视频底板.mp4`
- `底板_<主题>_1v1视频底板.mp4`

## Manager background TS/H.264

Inspect streams before conversion:

```bash
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height -of json input.mp4
```

If video is H.264 and audio is accepted by Manager, stream-copy into MPEG-TS:

```bash
ffmpeg -i input.mp4 -map 0:v:0 -map '0:a?' -c copy -f mpegts output.ts
```

If video is not H.264, transcode video and keep/copy audio when compatible:

```bash
ffmpeg -i input.mp4 -map 0:v:0 -map '0:a?' -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 192k -f mpegts output.ts
```

Confirm output with `ffprobe` and record the result. Do not call the file ready just because its extension is `.ts`.

## Cover

Export the current final cover at 1125 × 2250 and keep the file under 2 MB. Use the platform's accepted JPG/JPEG/PNG format. Preserve the original video subject; avoid implying a different action or unverified scene. Keep one final version in the room's platform folders and remove superseded drafts when the user asks for final-only assets.
