#!/usr/bin/env python3
"""Duskline AI Video Formula — make.fun bounty u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.

Writes one compact, repeatable formula for AI animation video — a prompt
template, workflow, tool chain and exact settings that lock one character,
one sound and one look across every scene — to $MAKEFUN_OUTPUT_DIR/entry.txt.
The gate is 1 to 1000 characters of UTF-8 text; the formula is 996.
No libraries beyond the standard library, no network, fully deterministic.

Safety rules:
- Never writes into the repository directory: if the resolved output
  directory is the repo dir or inside it, refuse and exit 0.
- If MAKEFUN_OUTPUT_DIR is unset or empty, fall back to a fresh temporary
  directory outside the repo.
- Never raises: any failure exits 0 without writing anything.
"""

import os
import sys
import tempfile

ENTRY = """LOCK-3 ANIMATION FORMULA
1. CHARACTER SHEET (paste verbatim every scene): Milo, small orange tabby, big green eyes, blue knitted scarf; Pixar 3D, soft warm light. Seed 42 + ref image milo-sheet.png in every prompt.
2. PROMPT: [CHARACTER SHEET] + [action] + [setting] + camera: slow dolly-in, eye level + style: 9:16, 24fps, Pixar 3D + NEG: no extra limbs, no face drift, no text.
3. WORKFLOW: text-to-image keyframe (seed 42) -> image-to-video, motion 4/10 -> upscale 1080p -> edit.
4. SOUND: one voice per character (Milo: warm soft meow, same voice ID); SFX: soft rain loop; music: piano 72 BPM, same track all scenes; mix dialogue -6dB, SFX -18dB, music -24dB.
5. SCENES (Milo & the Rain Lantern): S1 rain walk, lantern unlit; S2 lantern glows gold, rain turns to sparkles; S3 Milo shares light with friends under one umbrella — same sheet, seed, voice, track.
6. CARRY-OVER: end each scene on its last frame as the next scene's first frame; re-check sheet, seed, voice ID before every render."""

MAX_CHARS = 1000

REPO_DIR = os.path.dirname(os.path.abspath(__file__))


def _validate_entry(text):
    """Clean the formula and check it against the bounty gate.

    Strips carriage returns and surrounding whitespace, then requires
    non-empty UTF-8 text of at most MAX_CHARS characters. Returns the
    cleaned text, or None when it fails the gate.
    """
    cleaned = text.replace("\r", "").strip()
    if not cleaned:
        return None
    if len(cleaned) > MAX_CHARS:
        return None
    try:
        cleaned.encode("utf-8")
    except Exception:
        return None
    return cleaned


def _is_in_repo(path):
    """True if path resolves to the repo dir or anywhere inside it."""
    try:
        resolved = os.path.realpath(path)
    except Exception:
        return True
    repo = os.path.realpath(REPO_DIR)
    return resolved == repo or resolved.startswith(repo + os.sep)


def main():
    try:
        entry = _validate_entry(ENTRY)
        if entry is None:
            return 0

        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ""
        if not out_dir:
            out_dir = tempfile.mkdtemp(prefix="duskline-ai-video-formula-")
        if _is_in_repo(out_dir):
            return 0

        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        if _is_in_repo(target):
            return 0
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(entry)
        with open(target, "r", encoding="utf-8") as handle:
            back = handle.read()
        if back != entry:
            try:
                os.remove(target)
            except Exception:
                pass
            return 0
    except Exception:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
