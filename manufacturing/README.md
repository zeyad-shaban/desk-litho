# Sitty stage platform — manufacturing outputs (Rev. D)

Two hand-off folders, ready to send:

| Folder | Contents |
|---|---|
| `wood/` | **5 mm MDF laser-cut package**: 245 × 154 deck, open-backed U-frame walls (left, right with X-motor relief notch, front), 4 motor plates for the layer-rotation layout. Send `wood/drawings/MDF5_Manufacturer_Package.pdf` + `wood/dxf/MDF5_CutSheet_ALL.dxf` (8 pieces on one 600 × 400 mm sheet); individual `wood/dxf/*.dxf` and `wood/README.md` included. |
| `3d_parts/` | **3D-printed couplers only**: `StageCoupler.stl` ×3 (X, Y, Z), `StageCoupler_R.stl` ×1 (R), with `PRINT_README.md` + `COUPLER_TOLERANCE_NOTES.md`. All standard 31.6 mm long. |

Also:
- `preview/` — `plan_top.png`, `front_view.png`, `right_view.png`, `sheet_layout.png`,
  `assembly_iso.png` (2D drawings); Fusion screenshots `fusion_revD_overview.png`,
  `fusion_revD_iso.png`, `fusion_revD_left.png`, `fusion_revD_front.png`,
  `fusion_revD_top.png`; `SOFS_2_original_backup.f3d` (pre-change backup).
- Fusion `SOFS_2` is saved with Rev. D: rebuilt clean model in world frame
  (x right, y back, z up; bench z = 0, optical axis at x = y = 0, deck top z = 55 mm):
  own stage model with the **real LT60-LM knob axes** (X right-low, Y front-low,
  Z left-high, R front-high; LZ60 layer flipped 180°, RS60-L back in original
  orientation), the 4 NEMA 17 motors and 4 standard couplers, the 8 wood pieces, and an
  approximate microscope reference (base 220 × 140 × 35, arm, head, objectives).

## What changed in Rev. D (vs Rev. C) and why

Earlier Rev. C assumed the Z micrometer could be mirrored to the left on the same
hardware (later disproved: the knob positions are fixed per part; the catalog L/R/C
options are different sub-stage models). The team then confirmed on the real stage
that the **layers themselves can be re-bolted in any 90° orientation** as long as the
R stage stays on top. Rev. D uses that:

- **XY stage LY60-LM untouched** → **X knob RIGHT (h 11), Y knob FRONT (h 23)**.
- **LZ60 Z stage flipped 180°** on the XY top → **Z knob LEFT (axis y +12, h 41.5)**.
- **RS60-L back in its original front orientation** on top → **R knob FRONT (h 70.05)**.
- **No RM sub-stage, no long coupler, no rolled/45° motors.** X motor on the right,
  Z motor on the left, Y + R motors at the front (4.75 mm vertical gap as before).
- Deck raised to **55 mm above bench** (was 40) so the low X motor (lowest 44.85 mm
  above bench) clears the 35 mm base-top estimate by ~9.85 mm, and the LT60 table top
  lands at **135–145 mm** above bench (focused-slide estimate ≈140 mm).
- New deck 245 × 154 with right-edge notch for plate X + low X motor; right wall has an
  8 mm deep top relief notch for the X motor; plate Y/R on the front, plate Z on left.
- Couplers: `StageCoupler` ×3 (X, Y, Z) + `StageCoupler_R` ×1 (R); the 67 mm long
  coupler is no longer used (removed).

## Before cutting — verify on your microscope

- **Base top height & focused slide height** are still photo-scaled estimates: base
  footprint 220 × 140 (published overall 220 × 140 × 360), base top ≈35 mm, base depth
  position y −60..+80, arm front ≈y +45. Deck height 55 assumes base top ≈30–40 mm.
  Measure **base top → slide with 40× in focus** (estimate ≈105 mm; if yours is
  different, tell me and I will adjust the wall height/deck height). If your base top
  is higher than 46 mm the deck could rest on it but clearance for the X motor would
  shrink; add a note/measure.
- Layer rotation (50 × 50 mm 4-hole squares, 0/90/180/270°) confirmed on the real
  stage by the team.
- Countersink/counterbore the 4 stage holes from the deck underside; LT60 table is
  solid in CAD (transmitted-light heads-up).
- `../buy_list.html` — interactive checklist of new items to buy.
