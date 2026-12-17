# Off-Shoulder Tight Tee Variant (one-shot from the base)

位置付け: キャラクターデザイン変更の正本は `character_sheet_recast`。本スキルはこの単一衣装バリアント専用の特化手順で、実証済みの一発プロンプトと失敗モード集を持つため分離して残す。この衣装以外は正本を使う。

Turn the base design's white T-shirt into a skin-tight off-shoulder cropped top — shoulders bare, navel showing, waist curved — in ONE edit per view, starting from the base state. Proven 2026-12-03 on shiro's full-body front view from the registered "shiro 通常服" sheet: the tight-tee edits pass generation readily (unlike T-shirt removal, which is refused often), and the corrected recipe below produced the approved front view in a single generation.

## The design (two lists)

What changes — only the white T-shirt:
- It becomes a skin-tight off-shoulder cropped white top: it clings to the body so the figure shows through.
- Shoulders and arms are completely bare skin; the top's upper edge runs across the upper chest below the collarbones, and white fabric shows only at the sides of the torso and below the bustier.
- The hem ends above the navel: bare midriff and the navel visible between the hem and the jeans.
- The waist is slimmer, with a defined curve.

What does NOT change:
- The neckline of the base design: skin stays bare from the neck and collarbones down through the bustier's deep V. The white top must never cover the neck, collarbones or chest, must never rise into a crew neck, and must never show inside the V.
- The black faux-leather bustier over the top, exactly as in the base: deep V, gathered centre, small brown tag, straps over the bare shoulders.
- Face, expression, hairstyle, collar and other accessories, jeans, belt, shoes, pose, background.
- No added elements: no jewellery, no navel piercing, no extra garment.

## Inputs (both from the base, exact pixels)

- Canvas: an exact crop of the view being edited (full-body front / side / back, face close-up, expression, angle), cut from the base sheet or base image with PIL. Never edit a regenerated image; chained edits drift.
- Reference: an exact-pixel detail crop of the base's neckline and bustier (the area from the neck through the deep V to below the bustier). This crop is what holds the V-bare rule and the bustier design; never regenerate the reference with AI.

## The one-shot prompt

Pass the canvas first, then the detail crop labelled as an exact-pixel detail crop of the same character's neckline and bustier, "showing how her neck, collarbones and the deep V are bare skin". Then one text entry:

"Edit the first image only, and output that same single <view name> at the same framing and aspect ratio. Change only the white T-shirt: it becomes a skin-tight off-shoulder cropped white top. Her shoulders and arms are completely bare skin; the top's upper edge runs across her upper chest below her collarbones, clinging closely so her figure shows through, and its hem ends above her navel, leaving her bare midriff and navel visible between the hem and her jeans; her waist is slimmer with a defined curve. Her skin stays bare from her neck and collarbones down through the bustier's deep V, exactly as in the first image and the detail crop; the white top must not cover her neck, collarbones or chest, must not rise into a crew neck, and must not show inside the V — white fabric appears only at the sides of her torso and below the bustier. The black faux-leather bustier stays over the top exactly as before, its straps over her bare shoulders: deep V neckline, gathered centre, small brown tag. Everything else is unchanged: <the view's face / expression / hair / collar / jeans / belt / shoes / pose / background, named for that view>. Add nothing: no jewellery, no navel piercing, no extra garment. Output only the edited version of the first image, not a sheet or collage."

Context block:
- "This is the <view name> of a character sheet being given an outfit variant: the T-shirt becomes a tight off-shoulder crop top so the shoulders and navel show, while the open neckline of the original design is preserved."
- "The bustier design in the detail crop is the design value: deep V with a gathered centre and a small brown tag; do not normalise it into a rounded bra top or a camisole."
- For expression panels add: "The expression must not drift: keep the exact expression of the first image." and name the expression (surprised = mouth open and eyes wide, shy = downcast eyes and a bashful smile, thinking = finger at the chin, etc.).

## Known failure modes (all seen 2026-12-03)

- Crew-neck creep: the first attempt came back as a tight cropped tee with a round crew neck covering the neck and collarbones. The user rejected it outright ("首元と鎖骨出て無い"). The explicit neckline clauses in the prompt above fixed it in one retry.
- White inside the V: an off-shoulder band can pass behind the bustier and fill the V with white fabric. Check the V at zoom; if it is filled, the white region was not restricted to the sides and below the bustier — regenerate from the base with the restriction stated harder, do not patch.
- Bustier normalisation: cups rounding off, the gather or the brown tag disappearing. Compare against the detail crop, part by part; a category check ("a black top exists") is not a check.
- Category checks in general are not verification: compare neckline, collarbones, V, shoulders, hem position, navel, waist, bustier design and tag against the base and the detail crop, at zoom.

## Use

- One generation per view, straight from the base. For a full sheet, edit each whole view once, cut the panels out with PIL and fit them into a copy of the base sheet (see `character_sheet_recast` for fitting and sheet QC).
- This variant is a design variant: save it as a new file, keep the base sheet as the source of truth, and never overwrite the base.
