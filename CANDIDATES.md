# Candidates — One Image: The Cat Who Definitely Didn't Touch the Sofa

Slug: `u-zbgdsb-one-image-the-cat-who-definitely-didn-t-0fe2977a`
($2, paid 10, deadline 2026-12-30 15:05 WIB). Fee re-verified from the
kit: `makefun fee show` → no entry fee, free to enter.

## Why this skill

A single pairwise-judged image whose whole score is the contrast
between an innocent face and cushion evidence, readable in under two
seconds at thumbnail size. Skills read in full before building:
**ai-image-prompting** (brief first, 5-layer prompt, generate several
variations, negative constraints: no text/watermark/collage),
**illustrator** (concept before rendering, focal point readable in
<2 s, limited palette, check at thumbnail size), **eval-frameworks**
(head-to-head rubric comparison sliced by the judge's criteria, not
aggregate vibes).

## Analysis pass 1 — criteria / judge scoring

From RULES.txt, in the judge's order: (1) cat sitting beside a sofa,
completely innocent, cushion scratched/dented/fur-covered as plain
evidence — off-subject loses to anything on-subject; (2) comic
contrast between the innocent expression and the wreckage right beside
it; (3) instant reading at thumbnail size, simple staging, clear
silhouette, one strong gag; (4) specific everyday detail — individual
claw tears, cat-shaped dent, drifting fur tufts, toppled cushion,
lived-in room; (5) single frame, no captions/panels; generic cute cat
with no evidence ranks at the bottom. Gate: `/output/entry.png`, whole
PNG/JPEG, ≤1 MiB, ≤1024×1024. `main.py` must take its final content
from ≥2 agent write/edit messages (thinking_revised).

## Analysis pass 2 — winning pattern / differentiation

Every serious entry will show a cute cat + damaged sofa. Differentiation
levers that survive thumbnail size: (a) complementary color blocking so
cat and sofa separate instantly (orange vs teal, black vs cream, white
vs emerald, grey vs mustard); (b) evidence at maximum scale — three
giant parallel claw tears with stuffing bursting out, not tasteful
scratches; (c) one betraying detail ON the cat (stuffing puff on the
head / on a whisker / fabric scrap in the paws) so the "innocent" face
is contradicted inside the same focal point; (d) a paw-print trail in
spilled stuffing connecting sofa to cat — a story in one glance;
(e) paws pressed together, tail curled neat: body language performing
innocence. Plain wall, one rug, no clutter competing with the gag.

## Analysis pass 3 — build weaknesses / risks

- Fur tufts can render as insects/spiders at small size (kills the gag).
- Cat-shaped dent can render as an ambiguous spiral/blob.
- Tears cropped by the frame edge read as damage to the image, not sofa.
- White cat on a pale rug loses silhouette at thumbnail size.
- Full-color 1024×1024 PNG is ~1.41 MB — over the 1 MiB gate; needs
  palette quantization (checked visually for banding) rather than a
  JPEG renamed `.png`.
- Any text/watermark/collage = brief violation.

## Candidates rendered (4, same 5-layer prompt skeleton, palette varied)

- **A — orange tabby / deep-teal sofa** (winner): huge innocent eyes,
  paws together, stuffing puff on head; three giant claw tears across
  the seat cushion with stuffing bursting out; orange fur drifting;
  toppled cushion; orange paw print in spilled stuffing. No cat-shaped
  dent, but tears + fur + toppled cushion + paw print cover criterion 4.
- **B — black cat / cream sofa**: strong contrast, stuffing on whisker,
  paw prints — REJECTED: black fur tufts render as spider/insect shapes
  all over the cushions and air; at thumbnail size the sofa looks
  infested, not scratched.
- **C — white cat / emerald sofa**: pleading paws holding a scrap of
  green fabric is a real second gag, dent visible — runner-up, but the
  claw tears are cropped by the left frame edge and the white cat
  blends into the pale rug at 128 px.
- **D — chubby grey tabby / mustard sofa**: largest, funniest face,
  stuffing hat, folded paws — runner-up, but the seat "dent" renders as
  an ambiguous spiral and the claw tears sit small on the backrest, so
  the evidence reads weakest at thumbnail size.

## Head-to-head (judge criteria, in order)

1. On-subject: all four pass.
2. Comic contrast: A ≈ D > C > B (B's insect-tufts break the joke).
3. Thumbnail reading (checked at 128×128): A clearest — orange cat,
   teal sofa, three white tear-stripes all separate instantly; D's cat
   is big but its tears shrink; C's cat washes into the rug.
4. Specific detail: A (giant tears, drifting fur, toppled cushion, paw
   print, stuffing on head) > C > D > B.
5. Single frame, no text: all pass; verified visually, no text or
   watermark anywhere.

Winner: **A**. First differing criterion vs each rival is thumbnail
evidence scale (vs D, C) and the insect-tuft flaw (vs B).

## File review pass 1 — compliance vs criteria/rules

One image, cat beside (not on) sofa, innocent face, scratched/fur-
covered cushion, toppled cushion, no text/caption/collage/panels.
`main.py` writes exactly `/output/entry.png`. Fee free (kit-verified).

## File review pass 2 — entry-file contents

`entry.png`: 1024×1024 PNG, 472,933 bytes (≤1,048,576), palette-
quantized from the 1024×1024 render; full-size visual check after
quantization shows no visible banding, tears/fur/face unchanged.
`main.py`: hand-written, then genuinely revised in a second pass to
self-check the gate (PNG signature/IHDR, dimensions, size) before
copying — satisfies thinking_revised.

## File review pass 3 — package README / LICENSE / badges

README carries the three make.fun badges (bounty, rank, reward) plus a
link to the bounty page, shows the entry image, and explains the joke
and the run contract. LICENSE is MIT. No credentials, no candidate
renders, no extra files in the repo.
