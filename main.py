"""Lock the Character, Lock the Look

Judge criteria: reusable AI video formula keeping the same original
character recognizable across scenes with a constant voice. Must cover
identity anchors/reference sheet, scene+shot template, continuity (seed,
reference images, wardrobe/prop/background), sound (voice profile,
dialogue timing, lip-sync, ambience/music/SFX), QC (upscale,
interpolation, flicker fixes, export), and troubleshooting. Gate:
1-1000 chars.

Structure options drafted and judged:
A. Tool-specific walkthrough (one named app's menus) — rejected: dates
   instantly and fails users of other generators.
B. Prose essay on consistency — rejected: no checkable rules, judge
   cannot apply it scene by scene.
C. Numbered lock-step protocol: identity, prompt, continuity, voice,
   QC/export, fixes — chosen: each step is a default plus a checkable
   rule, tool-agnostic, and the troubleshooting line maps symptom to fix.
D. Prompt-only template — rejected: ignores voice, sound, and QC, which
   the brief explicitly requires.

Defaults chosen: five verbatim anchors (more drift, fewer genericize),
seed reuse plus sheet and last approved frame as references, dialogue
capped at 12 words per line at about 2.5 words/sec so lip-sync stays
tractable, upscale last so artifacts are not enlarged early.

Revision note: v2 compressed each numbered step to its rule and numbers,
cutting connective prose so all six required areas fit the gate.
"""

import os

TEXT = """1 IDENTITY: Reference sheet (front/profile/¾/full-body, neutral face). Freeze 5 anchors verbatim every prompt: face/eyes/brows/nose/lips, hair, skin+mark, build, signature outfit/prop. Original only; never redesign.
2 PROMPT: "[anchors], [outfit], [location], [action/emotion], [WS/MS/CU], [35/50/85mm], [light], same character as ref 1." Attach sheet+last approved frame; reuse seed; vary only action/place/camera.
3 CONTINUITY: Same hair, outfit colors/materials, prop side, palette, eyeline, screen direction, light/time across cuts.
4 VOICE: One fixed profile/ref clip (age/accent/pitch/pace/timbre); ≤12 words/line, ~2.5/sec; dialogue first, lip-sync to it; constant ambience, music key/tempo, location SFX.
5 QC: Reject face/hair/hand drift; deflicker, interpolate 24/30fps, upscale last, color-match; export 1080p H.264, -14 LUFS.
FIX: Face drift→raise ref weight, lower motion. Wardrobe→exact color/material. Voice→same clip/settings. Jump cut→match end/start frames."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
