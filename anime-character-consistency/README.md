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

## Age-variant / duplicate-character lock
When the same character appears twice in one scene (young + older self, clone,
reflection), one shared description is not enough — the model merges the two
versions. Give **each version its own locked block** (age, hair, outfit) and
state screen position in the prompt:

```
Two distinct people with a clear age gap: YOUNG [name] on the left —
[age, hair, outfit, signature item]; OLDER [name] on the right —
[older age, greying hair, different outfit, no signature item].
Never dress the older version in the young version's outfit.
```

Frame-check the age gap and outfit difference before accepting the panel.
(Added 2026-12-29 after our older-self character drifted through three
ages/outfits in six panels.)

## Forbidden-outfit negative lock
A positive outfit description alone does not stop outfit swaps. Give every
locked block a **NEVER line** naming the forbidden outfits, pasted verbatim
at the end of the prompt, before the style block:

```
YOUNG [name] NEVER: no armour, no long coat, no grey hair.
OLDER [name] NEVER: no [young version's jacket/hoodie], no [young outfit
items], no [signature item].
```

Frame-check reject rule: if a panel shows a forbidden outfit, reject it
even when the face and scene look right — accepting a good-looking swap
teaches your reference library the wrong outfit.
(Added 2026-12-30 after the young hero appeared in armour in one episode
and the older self reappeared in the young hero's hoodie in the next,
despite the age-variant lock above.)

## Accessory / prop lock
Outfit locks hold the clothes, but props and small accessories still morph
between panels. Give every recurring prop **one spec line, pasted verbatim**,
plus a count and a declared state per panel:

```
[prop]: exactly ONE [item], [material], [handle/shape], [blade/head shape].
NEVER a [lookalike weapon/tool], never two in one panel, never on the
character's back unless the panel says so.
Hood: DOWN by default — up only when the panel prompt declares "hood up".
Gloves: NONE by default — never let the model add them for one panel.
```

Frame-check reject rule: count the prop (0 or 2+ = reject when 1 is spec'd),
check its shape against the spec line, and check hood/glove state matches
what the panel declared. A morphed prop is drift, same as a morphed face.
(Added 2026-12-31 after our hero's shovel turned axe-like in two panels
and a black glove appeared in two panels and vanished in the rest.)

## Age / proportion lock
Writing "late-teens" is not enough — close-ups and back views slide the
hero into a child. Add a proportion line to the locked block, pasted
verbatim in every prompt:

```
YOUNG [name]: late-teens proportions, about 7 heads tall, lean build,
sharp narrow eyes, defined jaw. NEVER a child, never chibi, never big
round eyes, never an oversized head — not in close-up, not from behind.
OLDER [name]: [older age], greying at the temples only, clean-shaven.
NEVER long ponytailed hair, never a beard, never fully white hair.
```

Frame-check reject rule: compare head size against the torso and eye
shape against the sheet. If the young version reads under about 15, or
the older version gains a beard/ponytail, reject the panel even when
outfit and prop are right — the age gap is the story.
(Added 2027-01-01 after our young hero read as a small child in two
panels of one episode, even after a style regeneration, and his older
self gained long tied hair and a beard in another.)

## Handedness / mirror lock
"Gauntlet on his right hand only" does not hold the side — models read
"right" as screen-right, so one-sided accessories flip when the character
turns. State anatomical side + screen side for that panel's orientation,
plus a bare-other-hand negative, pasted verbatim:

```
Exactly ONE [gauntlet/scar/accessory], on the character's own RIGHT.
The LEFT hand is bare skin, no glove, no armour.
Facing camera: it appears on the viewer's LEFT.
Back to camera: viewer's RIGHT.
Profile facing screen-right: it is on the near arm.
Profile facing screen-left: far arm — avoid close-ups, turn them instead.
Hand close-up: state palm direction too ("right hand, palm down,
thumb on the left of frame") — thumb position is the only tell.
```

Never mirror-flip a panel in editing to fix composition: flipping swaps
gauntlet side, scar side and hair parting at once. Frame-check: note the
orientation first, derive the expected screen side, then check; wrong
side or a glove on the bare hand = reject.
(Added 2027-01-02 after our hero's right-hand gauntlet landed on his left
in two panels whose prompts already said "right hand only", and both
hands darkened in two more.)

## Tips
- Short shots (3-5s) drift less than long dialogue shots.
- One unique mark (scar/accessory) anchors identity better than generic beauty.
- Generate keyframe images first, then animate from the keyframe.
- Code-animate panels (zoom/pan/parallax) when video credits are limited.

## License
MIT — use it for your own series. Credit appreciated.
