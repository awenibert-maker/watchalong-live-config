#!/usr/bin/env python3
"""Check a room's local structure and final Manager media before upload."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

FOLDERS = ("配置前", "平台1_FM", "平台2_FastDH", "平台3_Manager", "平台4_VivaLive")


def probe(path: Path) -> dict:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=format_name,duration:stream=codec_type,codec_name,width,height", "-of", "json", str(path)],
        capture_output=True, text=True, check=False,
    )
    if result.returncode:
        raise ValueError(result.stderr.strip() or "ffprobe failed")
    return json.loads(result.stdout)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("room", type=Path, help="Room asset directory")
    parser.add_argument("--background", type=Path, help="Final Manager .ts; defaults to the sole .ts in 平台3_Manager")
    parser.add_argument("--cover", type=Path, help="Final cover; defaults to the sole image in 平台3_Manager")
    args = parser.parse_args()
    room = args.room.expanduser().resolve()
    errors = []
    for folder in FOLDERS:
        if not (room / folder).is_dir():
            errors.append(f"missing folder: {folder}")
    manager = room / "平台3_Manager"
    backgrounds = [args.background] if args.background else list(manager.glob("*.ts"))
    covers = [args.cover] if args.cover else [p for p in manager.iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png")] if manager.is_dir() else []
    if len(backgrounds) != 1:
        errors.append(f"expected one Manager .ts, found {len(backgrounds)}")
    if len(covers) != 1:
        errors.append(f"expected one Manager cover, found {len(covers)}")
    if len(backgrounds) == 1:
        path = backgrounds[0]
        try:
            data = probe(path)
            streams = data.get("streams", [])
            video = next((s for s in streams if s.get("codec_type") == "video"), {})
            audio = next((s for s in streams if s.get("codec_type") == "audio"), {})
            if path.suffix.lower() != ".ts" or "mpegts" not in data.get("format", {}).get("format_name", ""):
                errors.append("background is not MPEG-TS")
            if video.get("codec_name") != "h264":
                errors.append("background video is not H.264")
            if audio.get("codec_name") != "aac":
                errors.append("background audio is not AAC")
            print(f"background: {path.name}; {video.get('width')}x{video.get('height')}; {data.get('format', {}).get('duration', '?')} s")
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            errors.append(f"background probe failed: {exc}")
    if len(covers) == 1:
        path = covers[0]
        try:
            data = probe(path)
            image = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), {})
            if (image.get("width"), image.get("height")) != (1125, 2250):
                errors.append("cover is not 1125x2250")
            if path.stat().st_size >= 2_000_000:
                errors.append("cover is 2 MB or larger")
            print(f"cover: {path.name}; {image.get('width')}x{image.get('height')}; {path.stat().st_size} bytes")
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            errors.append(f"cover probe failed: {exc}")
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
