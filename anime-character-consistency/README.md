# Anime Character Consistency System

Keep the **same anime character** — same face, hair, outfit — in every AI-generated scene, without training a new model.

Built and used for the Max0p YouTube channel's original anime series.

## The problem
AI image/video models change your character's face in every scene. Episode 2 never looks like Episode 1.

## The system
1. **Character sheet first** — generate one reference sheet: front view, side view, expressions, fixed outfit, hair, eye color, and one unique mark (scar, accessory).
2. **Reference every scene** — pass the character sheet + your best approved keyframe as reference images in *every* generation.
3. **Fixed prompt block** — character description + style block never change between scenes. Only the scene/action line changes.
4. **Frame-check before use** — compare every output against the sheet. Reject and regenerate drifted faces; never publish them.
5. **Grow the library** — approved scenes become new references. Consistency improves over time.

## Fixed style block (copy-paste)
```
Cel-shaded 2D TV anime, flat colors, bold black line art, limited palette,
clean anime design, NOT 3D, NOT painterly, NOT photorealistic,
vertical 9:16, no text, no watermark.
Keep face, hair and outfit identical to the reference images.
```

## Scene prompt template
```
Vertical 9:16 anime scene using the exact same character from the reference
images: [hair], [eyes], [unique mark], [outfit], [signature item].
Scene: [location + action + emotion].
[fixed style block]
```

## Example
One character (indigo braid, amber eyes, cheek scar, teal cloak, golden lantern),
three different scenes — rooftop, forest, temple — same girl every time.
See `examples/`.

## Tips
- Short shots (3-5s) drift less than long dialogue shots.
- One unique mark (scar/accessory) anchors identity better than generic beauty.
- Generate keyframe images first, then animate from the keyframe.
- Code-animate panels (zoom/pan/parallax) when video credits are limited.

## License
MIT — use it for your own series. Credit appreciated.
