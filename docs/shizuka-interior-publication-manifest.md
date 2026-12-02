# Shizuka's House — interior publication manifest
Updated 2026-11-18. Public website: `locations.html#shizuka-house`.

## CURRENT PUBLICATION — 2026-12-02 (supersedes the older missing-source block)

The 2026-11-18 missing-original-file audit above is retained as historical documentation of a *different earlier image set*. After re-creation and extensive creator review, a **new exact four-image interior set** was approved for the site. The 2026-12-02 instruction to proceed with publication applies to these exact new PNG sources, not to the old missing originals. Two exterior views remain unchanged.

| ID | Newly approved source (exact current byte-identical PNG) | Site asset | Git blob SHA |
|---|---|---|---|
| INT-01 | `a_cinematic_highly_detailed_pixar_style_3d_render.png` | `assets/locations/shizuka-house-interior-01.png` | `e18ef4e3f1432baa3a4d41712d80b219eb37ff03` |
| INT-02 | `RAIKA_Shizuka_INT02_corrected.png` | `assets/locations/shizuka-house-interior-02.png` | `719b06eb4eb4a1a5c039f095484bfd544fa7e069` |
| INT-03 | `מקדש_הזיכרון_של_קמינארי.png` | `assets/locations/shizuka-house-interior-03.png` | `4a13d084a9b8021f8b472caf0a177449d9322319` |
| INT-04 | `RAIKA_Shizuka_INT04_Kaminari_source_composite.png` | `assets/locations/shizuka-house-interior-04.png` | `60af17fc535cea2156ef237a83c0d52580e7882a` |

Source originals archived in Google Drive before GitHub publication. All four repository blobs were independently verified to match local source files using Git's blob hash. **No changes to either exterior image**. This publication confirms the creator-selected visuals; it does not prove pixel identity of the overall reconstructed scene with the older comic artwork. INT-04 contains the creator-approved composited source of Kaminari's portrait.


## Canonical authorizations
The creator approved INT-02 individually on 2026-11-16 and approved INT-01, INT-03, INT-04 conditionally upon positive source continuity QA on 2026-11-16; those conditions were recorded as satisfied. Creator said "הכל מאושר" on 2026-11-18 for the currently discussed artworks and the latest exterior closeup. Approval MUST remain associated with its exact original image; NEVER substitute another AI variant.

## Missing original files — DO NOT invent replacements
- **INT-01** — `shizuka_int01_kaminari_original_composite.png` — 1671 × 941, approved. Original Kaminari portrait from uploaded comic page, literal crop perspective-composited into memorial frame. Not found in current container, Drive search, current public GitHub repo, or currently available Library image inventory.
- **INT-02** — `a_highly_detailed_cinematic_warm_golden_hour_int.png`, image-gen id `f5215633-f0f3-4ddb-a781-37aa600c80fa`, 1672 × 941, individually approved as a reverse view through the shoji. Historic geometry caveat: steps appear ascending outward whereas approved house is above the village path. Do not swap in `shizuka_int02_shoji_closed_alt_v2_16x9.png` (in Library, but an unapproved alternate) or later failed variants. Original approved source bytes not located.
- **INT-03** — `shizuka_int03_memorial_corner_16x9.png` — 864 × 486, approved exact crop of INT-01, rectangle (799,115,1663,601). Can be reconstructed *losslessly* from verified exact INT-01 master, if recovered.
- **INT-04** — `shizuka_int04_tea_table_exact_crop_16x9.png` — 896 × 504, approved exact crop of INT-01, rectangle (420,397,1316,901). Can be reconstructed *losslessly* from verified exact INT-01 master, if recovered.

## Verified existing publication
On 2026-11-18, the site received two approved exterior views `assets/locations/shizuka-house-approach.webp` and `assets/locations/shizuka-house-shoji-entrance.webp`. Sakura Path also received two approved views. Verified from main-branch HTML and git tree. **Interior assets have NOT been uploaded**; avoid a public gallery that falsely implies otherwise.

## Recovery audit 2026-11-18
Inspected actual current container filesystem, Google Drive searches, GitHub site assets, Library file-name searches and Library image metadata listings for 2026-11-15 and 2026-11-16. Found a discarded/unapproved shoji-closed alternate and a distinct earlier generated tatami-room image with noncanonical cushions and unapproved portrait, but not the exact INT-01 or INT-02 sources. The source comic page image `image(20261115-084131).png` is in Library; it is NOT a substitute for the already approved full-room composite. Do NOT claim the source has been recovered or the interior set published.

## Next exact actions
1. Recover precise INT-01 and INT-02 source bytes from original image-generation conversation artifact / owner download / other verified storage (no AI redraw). Match expected dimensions and content.
2. Generate INT-03 and INT-04 by exact pixel crop if needed and verify full array equality against recovered INT-01.
3. Maintain owner-approved INT-02 as-is, disclosing the standing stair-grade QA caveat; do not silently change or replace it.
4. Publish the four verified exact-image files as webp assets, append **INTERIOR** views to existing `#shizuka-house` gallery, preserve the two exterior entries, and verify the repository and website.

## Extended recovery audit — 2026-11-18
- Re-examined the current active filesystem, including /mnt/data and accessible workspace/temp locations. **None** of the four exact original PNG files is present by filename.
- Searched current Google Drive by 'shizuka', 'shizuka_int', and 'kaminari_original_composite': no matching original image asset.
- Queried Library and conversation file inventories, including date-filtered 2026-11-15 and 2026-11-16 images. Found `shizuka_interior_review_board.jpg` (1600x1040), which embeds DOWN-SAMPLED previews of the full room, memorial and tea-table views, and `חדר טטאמי יפני באור שקיעה.png`, a DIFFERENT earlier generated candidate with noncanonical cushions/portrait. These files cannot be substituted for original creator-approved high-resolution full-room and crop images.
- Found `shizuka_int02_shoji_closed_alt_v2_16x9.png` (1672x941), a **separately unapproved alteration**. Do not upload it as approved INT-02. Also found a separate earlier reverse-view generated still `שקיעה בבית שיזוקה: אל שביל הכפר.png` which is not the exact approved INT-02 and cannot substitute.
- Attempted authorized Library raw file materialization for the review board and old tatami candidate, but no raw-byte path was authorized. Visual preview read only. No exact image bytes recovered from Library.
- Searched GitHub site main, branches `artlist-medoshi-costume-transfer-20261114` and `artlist-sairan-reference-20261114`, plus repository commit search. No matching original image assets; prior commits contain descriptive canon logs, not the four missing PNGs.
- Recovered prior-conversation context of approvals and file names, but no source asset bytes or durable image-file IDs. This investigation is **BLOCKED on exact originals**. Preserve approval status, do not regenerate, and do not publish inaccurate substitutes.
- Website's four previously published Sakura Path / Shizuka exterior assets remain intact. Interior section has not been uploaded; no website changes made during this audit.

## Search continuation — approved source bytes (2026-11-18 afternoon)
- Attempted history recovery and personal-context lookup of both exact approved originals, no durable source path or byte-backed media ID found.
- Rechecked mounted current conversation directory and nested paths by filename, no source INT-01/02/03/04 file.
- Searched additional GitHub branches and historical commits. No exact interior image stored in main/history or checked side branches.
- Queried Artlist history: one earlier **unapproved** trial render `01a1de88-6b8a-7953-bc85-135e2c846022` (2026-11-15) was found; it is distinct from creator-approved **ChatGPT imagegen** reverse-view `f5215633-f0f3-4ddb-a781-37aa600c80fa`. Do not publish the Artlist image as INT-02.
- No approved original bytes recovered. Last verified publication remains two approved exterior views only. Preserve original approvals and leave INT-01 through INT-04 unpublished pending exact source recovery.

## Comic-grounded INT-01 re-creation — 2026-11-18
- Creator explicitly authorized re-creating Shizuka's interior scenes if original approved image files cannot be found, using the original comic as visual source. Accessed and visually inspected actual creator-supplied comic panel images in Library: `image(20261115-084052).png`, `image(20261115-084110).png`, `image(20261115-084131).png`. Comic establishes tatami interior, shoji entrance camera-left, gridded window rear-left, modest wooden tea table with teapot/two cups at center, memorial shelf rear-right containing exactly two candles and Kaminari portrait, warm sunset. No living characters in location-only outputs.
- Newly GENERATED IMAGE: `a_highly_detailed_cinematic_warm_lit_japanese_st.png`, image-gen `caa7cf39-3b19-4f52-923d-cfd1134e7491`. **New reconstruction candidate, not pixel-identical to prior approved lost original; NOT YET CREATOR APPROVED or published to the website.** Keeps framed portrait blank to avoid re-designing the canonical Kaminari character. Image source derived from comic staging but includes newly created set dressing and lighting; no claim of exact geometry.
- **DURABLE BACKUP:** uploaded new candidate PNG to Google Drive as `RAIKA_Shizuka_INT01_recreated_candidate_2026-11-18.png` (file id `1G2S6r7-TC73ysxX_NShCZtvL2LcFkhO_`; URL `https://drive.google.com/file/d/1G2S6r7-TC73ysxX_NShCZtvL2LcFkhO_/view`). This is a DRAFT archive, not website publication.
- Next: creator reviews INT-01 image. After approval, lock its geometry and produce INT-02 reverse-view from SAME room; INT-03/04 as exact detail crops. Do not reuse the prior lost-image approval as approval of this new reconstruction.

## Direct source-panel comparison and unapproved portrait recreation (2026-11-21)
- User asked to take the exact reference from the comic panel, noting that the prior new INT-01 recreation omitted Kaminari's portrait. The prior assistant mistakenly interpreted this as meaning the *comic* lacks the portrait. **CORRECTION:** creator-supplied comic screenshots `image(20261115-084052).png`, `image(20261115-084110).png`, and `image(20261115-084131).png` were reopened and visually inspected. All clearly depict **Kaminari's framed sepia portrait** on the memorial shelf BACK-RIGHT, next to **TWO** candles. The portrait is canon, not an optional empty frame. The latest user is requesting the actual reference be used, not the picture removed.
- Generated a new location-only INT-01 *candidate* `a_highly_detailed_cinematic_warm_golden_hour_jap.png`, image-gen id `d4a4bebe-1255-4808-9883-7d61bcc9bd0a`, based on the prior room with memorial portrait filled. **QA: FAIL on exact portrait continuity**: image generation synthesized a superficially similar rabbit warrior, but DID NOT mechanically reproduce the original sepia portrait, so it must NOT be called canonical or creator-approved. Layout aligns broadly (left doorway, rear-left lattice window, central low tea table/teapot and cups, right shelf/two candles); all other source accuracy details remain preliminary.
- The portrait in the original comic is an already-approved character depiction. Do not redraw or replace this source with a plausible variant. Correct operation is literal **crop/compositing of the original portrait**, with geometrical transform into the framed area of the candidate only; preserve the rest of the room pixels. Should use original source at the highest available resolution. Do not claim literal crop happened unless pixel-level verified.
- Canva comic original `DAHURd4JOcg` and 20-page later `DAHZ4hNWKnw` are catalogued; file-tool read provides inspectable images but no raw-byte materialization for the historical comic screenshots in current environment; container filesystem also lacks those images. Do not publish a false 'exact' artwork or ask for redundant research; the source is located, but byte-accurate compositing has not yet been completed.
- **Status:** the original interior INT-01 historically approved is preserved as approval in records. This new regenerated candidate is NOT approved, NOT uploaded to the site; exact source-portrait correction remains open. If the user separately approves the new approximation, record that explicitly instead of silently substituting.

## HARD QUALITY GATE — NO DISPLAY OF INACCURATE RECONSTRUCTIONS (creator decision 2026-11-21)
Creator's unambiguous instruction: **"תהיה יותר קפדן יש לך בדיוק את הפאנלים אל תציג אף תוצאה שהיא לא מדוייקת"** — Be considerably stricter; source comic panels are available; DO NOT DISPLAY ANY RESULT THAT IS NOT ACCURATE.

**Enforced production gate for Shizuka's House and all comic-derived location design:**
1. Reopen and directly inspect the exact original comic pages, not only a narrative summary, search result, asset name, old notes, or generated reconstruction. Three confirmed page sources: `image(20261115-084052).png`, `image(20261115-084110).png`, `image(20261115-084131).png` (plus other user-provided pages when needed).
2. Build source-first **continuity sheet** before any display: fixed door and window layout, the dimensions/orientation of low tea table and teaware, memorial position, candle count/height, Kaminari portrait/armor/headband/ears/face, floral vase, lighting, tatami, and the camera axis. No additions unless visibly grounded in the comic and already explicitly approved. Exterior/interior building elements must reconcile with approved environment.
3. **Exact characters/portrait:** reuse the original image pixels from the comic by crop/compositing; NEVER regenerate the portrait or fill in new imagined details. If the literal source asset pixels cannot be obtained with available tools, STOP that step and truthfully report the blocker; do not propose a synthetic lookalike as an approved substitute.
4. The scene is an **environment-only** artifact: no added living character. A canonically sourced memorial photo is allowed as an unchanged PROP when its original pixels can be obtained.
5. Require a programmatic pixel/geometry check for composited areas and side-by-side visual QA against exact comic panels for the rest. Where pixel identity cannot be established, explicitly state the comparison is limited and do not assert it passes canon.
6. **NO DISPLAY OF A FAILED / UNVERIFIED ARTWORK AS A COMPLETED RESULT**. Do not send it to the website, Drive as "approved", or exhibit it to solicit acceptance as final. The prior DALL-E-generated fake Kaminari portrait is explicitly QA-failed and must not be reused. If the image generator automatically renders a result before QA, do not initiate unsupported generator-first attempts for an artwork requiring exact-pixel source fidelity; prefer literal source compositing/editing with source bytes and local verification before presentation.
7. **Approval and publishing:** after passing quality gates, present the vetted image for explicit user approval. Only then upload EXACT approved asset to website. User approval does not constitute evidence of exact source fidelity; both are separate fields.
8. Source access blocker: the original page is visually readable in Library tools but raw byte export/materialization was previously unavailable. No claim of pixel-exact portrait correction until that problem is solved; never silently substitute a generated portrait.

**CURRENT STATUS:** INT-01 regenerated candidate with invented portrait (`a_highly_detailed_cinematic_warm_golden_hour_jap.png`, id `d4a4bebe-1255-4808-9883-7d61bcc9bd0a`) is QA-FAILED, barred from display as final and publication. Do not spend further generations on inaccurate guesses. Next action is source-pixel recovery and exact composite verification, or leave that frame unpresented with a clearly stated access blocker.

## Verified original comic source copy — November 22, 2026
- Creator requested strict source-accurate reconstruction; **do NOT generate a new guessed portrait** or show inexact INT-01.
- Duplicated EXACT **page 20** from Canva 20-page comic source `DAHZ4hNWKnw` into standalone Canva design **`DAHboEXGR8Q`** (1 page), URL `https://www.canva.com/d/bZa_yoV52aqMfAd` (edit) / `https://www.canva.com/d/yAOKItOigfCc1A-` (view). This is an **unmodified copy of the existing original comic page**, NOT a new location render.
- Verified source `DAHZ4hNWKnw` page 20 and copy `DAHboEXGR8Q` page 1 via `read_design(open_transaction=true)`: both link to EXACT SAME Canva image media asset `MAHaJfC4rWc` with original dimensions 1448x2048; both document pages 2480x3508, image element `LBP66x7MTj1jQb8F`, top approx 0, left approx 0, width `2505.0555408113105`, height `3543.84515057303`, no flip. Geometry and content reference identical (new page ID only). A durable single-page exact source is now available without re-creating art.
- Source contains the canon framed Kaminari portrait on a right-side memorial shelf with two candles. It includes comic characters and speech balloons, so **do not publish the page itself as a character-free location view**. Source is for reference and exact crop/compositing only.
- Pixel recovery remains technically blocked: Canva connector can duplicate exact image assets and show thumbnails but offers no authenticated raw full-resolution image download/export in this session; signed Canva media URLs were unavailable to the container; Files raw materialization of original historical PNG also failed. Thus do not claim pixel-identical composite already exists.
- Latest INT-01 AI portrait approximation remains QA failed. Website's existing exterior and path galleries remain intact. No interior was published.
- Next action: secure authorized full image bytes of asset `MAHaJfC4rWc` or the original copy, then crop the original sepia portrait mechanically and embed it into the INT-01 room frame, verify all other room pixels remain unchanged, perform a scene QA, and present only a verified match for user approval.
