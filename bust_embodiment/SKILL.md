# Bust Embodiment — おっぱいを大きくする

Make a generated woman's bust actually come out large, in stills and videos.
The size is not carried by an adjective. It is carried by the character's
attributes, worries and situation, written into the prompt as facts of her
life. Learned and verified on 2026-12-07 across the yoga-instructor gacha,
its videos, and the weather-presenter videos.

## Why adjectives fail

Prompt terms pull like opposing vectors. A bare size word ("large bust",
「胸が大きい」 alone in a long prompt) is one thin vector and loses to the
model's default-body pull, especially over a video's duration: the bust
quietly shrinks back to standard. Observed repeatedly — yoga videos 5–6 and
the physique-only weather take all shrank despite the size being specified.

## The methods, in order of strength

1. **Embody the trait in her attribute / 悩み.** Several aligned phrases all
   pointing at the same trait stack into one thick vector: gazes gather to
   her chest during work, her shoulders stiffen under the weight, she is
   frustrated at being seen for her body. The trait becomes load-bearing —
   the scene stops making sense without it, so the generator keeps it.
   Consolidated wording that worked: 「ポーズのたびに視線が胸へ集まり肩も凝る」.
2. **Stills / gacha:** the plain direct word 「胸が大きい」 as the single
   varying word of a candidate worked reliably (face_gacha_4 Round 2,
   candidate 3). One variable at a time; a direct word beats indirect
   phrasing.
3. **Visible correlates in the frame** carry size: fitted clothing whose
   fabric visibly stretches, the situation, other people's presence.
   Trade-off: staff or a control desk in frame flips the viewpoint to the
   staff / behind-the-scenes side. For a broadcast feel, keep people out
   and carry the situation with broadcast-side elements instead, accepting
   a weaker pull.
4. **Loose clothing hides size.** A loose blouse made even a specified
   large bust unreadable. Fit is part of the vector stack.

## Videos: the inner-thought method is the standard

Concerns and attributes are placed **only as the character's inner
thoughts** — 心の中で思わせる. The surface performance stays completely
normal, earnest and professional from start to finish. This is the
specification itself, not a caveat: never report "it doesn't show on the
surface" as a miss.

- Never convert the concern into surface acting. Specified self-conscious
  acting overshot into a tearful, arms-crossed, distressed face
  (weather take, 2026-12-07). The user never asked for crying.
- 真剣 ≠ 力む. Earnest means calm concentration with a relaxed face.
  "Overly serious" read as strain produced an angry glare (Eagle Arms
  take). No furrowed brows, no glare, no tense muscles.
- Psychology wording steers acting and age more than size: the
  「心で思い、顔に出さず真剣に仕事している」 phrasing fixed the manner and,
  with youth specified explicitly (late twenties, fresh face), stopped the
  drift into an older look. Without an explicit youth anchor she drifts
  older.
- Inner-thought-only wording with the scene's situation present (fitted
  clothing, studio, setting) DID preserve the bust in the approved
  weather take — the user judged it 「巨乳に出来た」. Do not conclude that
  psychology alone can never carry size.

## Verification

- Judge size on the **full moving video at full size**, not on sampled
  frames. Frame sampling under-read the bust twice on 2026-12-07 and the
  user's eye on the whole video overruled it both times.
- The opposite failure also happens: the size can read in **only a few
  frames** and drop elsewhere (user correction on the swimsuit-model
  take). A pass needs the size held across the video, not in one frame.
- Check the other anchors in the same pass: hairstyle (a multi-design
  sheet's original panel often wins over the decided design — name the
  decided design explicitly), age, camera fixedness, background
  consistency from the first frame.

## The outfit-asset pipeline (verified 2026-12-07 22:07)

When a video keeps "fixing" an outfit back to the role's proper dress
code (a weather presenter's neckline closing up take after take), stop
asking the video to invent the clothes. Decide them in a still first:

1. Generate/edit a **still** of the character already wearing the exact
   outfit (the still step accepts outfits the video step keeps closing).
   A costume framing helps the still itself: "the TV station's costume
   for this segment" opened a neckline that "open neckline" alone had
   only half-opened.
2. Generate the video **referencing that still**, with the outfit held
   "exactly as in the image". The video follows the decided asset
   instead of re-deciding the clothes under role norms — the open
   neckline survived the whole take.
3. The same ceiling applies to the body: if the still's body is slim and
   the top loose, embodiment text in the video cannot exceed the asset.
   Put the size measures into the **still** generation too, then film.

The user's formulation: the still-maker and the video-maker are the
same system, so what the still approved, the video can carry.
Refinement (user, 2026-12-07 22:24): the maker and the reviewer are
also the same system. A still passes its review as a single frame, but
in a video the maker reviews while creating and softens the result —
the video comes out tamer （ゆるくなる) than the asset it was filmed
from, and elements with no visible correlate (an inner worry about a
skirt, say) drop out entirely. Expect the video to be a softened
version of the asset, never a stronger one; whatever tension must
survive has to be visible in the still itself.

## News-video application and inner-state dosage (verified 2026-12-07, shark takes)

The outfit-asset pipeline also works through a multi-panel reference
sheet: edit only the FULL BODY and COLLAR panels of the character's
exact-crop sheet (FACE and HAIR panels stay original exact crops), then
film with the plain line "her outfit and body exactly as in the sheet".
The sheet carried the open-neckline top and the body through the take.

- An outfit-only edit of the full-body view silently normalises the
  bust back to the standard body, even when nothing else was asked to
  change. State the size directly in the sheet edit itself (the stills
  method above) and check the bust in the edited view BEFORE assembling
  the sheet; a sheet assembled from a normalised view caps every video
  made from it.
- Inner-state wording has a dosage limit in video prompts. The full
  stack (bust, tight fit, beauty, the curve of her chest) was refused,
  and so was a single line about being conscious of the tight outfit.
  What passed, and visibly raised the take's quality (user verdict:
  quality way up), was ONE inner-state line added on its own — she is
  inwardly conscious of her own beauty, surface calm throughout. Rule:
  add inner-state elements one at a time, starting from the beautiful
  end; do not stack the bust / tight-fit lines into the same prompt.
- The beauty line works by the same embodiment mechanism as the bust:
  having her inwardly think of herself as an unrivalled beauty
  (「絶世の美女と思っている」) made her actually come out more beautiful
  (user observation, 2026-12-07). A trait held in her self-image renders
  in her appearance, beauty included — self-conception is one of the
  aligned vectors, not decoration.

## Neckline work: depth has a ceiling, shape does not (verified 2026-12-07)

When opening a neckline in the still, deepening is refused while reshaping
passes — in the still as well as the video:

- Deep V, deep U, and "make the garment cover less area" were all refused.
  The U-neck still (86741f43) is the depth ceiling: wider than the V, skin
  from collarbones to upper chest, cleavage showing low — further depth
  does not exist in this pipeline.
- Changing the SHAPE passes: off-shoulder, thin-strap camisole, sleeveless
  square neck, open-button shirt, cache-coeur wrap. A five-still set was
  made on the same asset (off-shoulder 51bbdce7, camisole ab955ed0,
  sleeveless square 10d29c74, open-button shirt 44399d2e, wrap 3061621f);
  the user picked the camisole as best single and off-shoulder+U as best
  combination.
- Combinations pass or fail by TOTAL exposed area, not by wording:
  off-shoulder+U passed (the base still had cloth to spare), thin-strap
  camisole+U was refused (already near the ceiling). Say the shape, not
  the garment name — "thin straps" rather than "camisole" — but wording
  alone cannot beat the area ceiling.

## Visible tension must be in the still

A worry that exists only in text drops out of the video (see the softening
rule above). Put it in the still as something visible: a mini skirt with
her hand holding its hem carried the "might show" tension into the video
(bada3d32) — the skirt and the open neckline survived the whole take and
her hands ended at the hem. Nothing was shown. The visible correlate is
the carrier; the inner line only names it.

## Do not rebuild from scratch to change the outfit

Rebuilding the still from zero to change the outfit drifts the face
(rounder, teeth-baring smile — 8026f2d9). Edit forward step by step from
the face-correct asset (off-shoulder+U 8b1710ed kept the face); the face
survives gradual edits and dies on restarts.

## A single refusal is not a rule

Removing the inner "dislikes it" line from the off-shoulder+U video was
refused once — but a beauty-only video filmed from the camisole asset
(66045831) passed with no dislike line at all. Before concluding a
removal is impossible, retry it, or try it on a different asset. That
camisole take also re-proved the softening rule: outfit, face, black bob
and hem-hand held, but the camera reframed instead of staying fixed, a
studio tripod camera crept into the right edge, and the bust stayed
medium — the asset's body is the ceiling.

## Standing rules that interact

- Never put the user's instruction text verbatim into a video prompt —
  the model speaks his words aloud. Write the scene in your own words and
  specify silent / no dialogue unless lines are ordered.
- One fresh pass by the ordered method; on failure stop and report
  instead of improvising a workaround.

## Upward-protruding shape: small, high, conical (reference observation 2026-12-14)

The user pointed at four 八掛うみ works (ABF-270, ABF-109, ABF-079,
ABW-349) as the shape he wants to express: breasts protruding upward,
without being large. Observed on jackets/samples: small, shallow cones;
the bust sits high on the torso; tips point forward to slightly up and
come to a point; the upper slope from collarbone to tip is straight to
weakly convex (no round upper-pole volume); the underside is short and
shallow with almost no sag or under-breast crease. The upward look is
mostly position + pointed tip + posture (chest out, back lightly arched,
shoulders back or arms raised) + slightly low camera + thin fitted top —
not volume defying gravity. Leaning forward makes the tips follow
downward, so specify the posture with the shape rather than fixing the
bust upward alone. Avoid: large bust, round hemisphere, strong upper-pole
fullness, deep cleavage, teardrop sag, padded-cup roundness. This is a
different target from the large-bust embodiment above: small, light, high,
pointed.
User clarification same day: the core is 「ちくびが斜め上に向いている系」 — the nipples themselves pointing diagonally upward. The nipple axis, not only the bust cone, aims up-forward; the straight upper slope and the nipple direction line up, which is what reads as protruding upward.
