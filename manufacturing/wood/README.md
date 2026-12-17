# MDF 5 mm stage platform — laser-cutting package (Rev. D)

Laser-cut wood package for the motorised **LT60-LM** stage under the **XSP-36 /
XSP-36TV** family microscope. The stage sits **directly on the deck**; an open-backed
U-frame stands on the bench around the front of the microscope base.

**Rev. D = layer-rotation layout (confirmed on the real stage).** The LT60-LM is three
SELN sub-stages bolted through centred 50 × 50 mm 4-hole patterns:
- **XY stage LY60-LM** — untouched: **X knob RIGHT (h 11), Y knob FRONT (h 23)**.
- **LZ60 Z stage** — flipped **180° about the vertical axis** on the XY top:
  **Z knob LEFT (axis y = +12, h 41.5)**, pointing −X.
- **RS60-L rotary stage** — back on top in its original (front) orientation:
  **R fine knob FRONT (x = −36, h 70.05)**.
All 4 motors are **axis-aligned (0°, unrolled)** with **standard 31.6 mm couplers**
(`StageCoupler.stl` ×3 for X/Y/Z + `StageCoupler_R.stl` ×1 for R). No long coupler,
no RM parts, no rolled motors.

## Send these to the workshop

- **`drawings/MDF5_Manufacturer_Package.pdf`** — 4 pages: cover/build notes, cut list +
  sheet layout, top/front/right views, isometric schematic.
- **`dxf/MDF5_CutSheet_ALL.dxf`** — all 8 pieces packed on **one 600 × 400 mm** 5 mm
  MDF sheet (layer `CUT` = cut geometry, `NOTES` = labels/border only).
- **`dxf/*.dxf`** — individual parts, normalised to origin, mm, `CUT` layer.
- Previews: `drawings/Assembly_Views.png`, `drawings/CutSheet_Layout.png`, and
  `../preview/` (`plan_top.png`, `front_view.png`, `right_view.png`, `sheet_layout.png`,
  `assembly_iso.png`; Fusion screenshots `fusion_revD_iso.png`, `fusion_revD_overview.png`,
  `fusion_revD_left.png`, `fusion_revD_front.png`, `fusion_revD_top.png`).

## Cut list (all 5.0 mm MDF — 8 pieces)

| DXF | Part | Qty | Size (mm) | Notes |
|---|---|---|---|---|
| `top_deck.dxf` | Top deck | 1 | 245 × 154 | x −128..117, y −112..42. Ø52 light hole at (0,0); 4× Ø4.6 stage holes at (±25,±25); 8 wall-tab slots/notches; 6 plate-tab slots (Y, R, Z); open notch x 92..117, y −70.5..−13.5 at the right edge for plate X + low X motor |
| `side_wall_left.dxf` | Side wall, LEFT | 1 | 154 × 55 | 154 × 50 body + two 10 × 5 tabs (y −95..−85, 12..22). x −128..−123 |
| `side_wall_right.dxf` | Side wall, RIGHT (notched) | 1 | 154 × 55 | same + top relief notch y −64..−20, z −13..−5 for the low X motor. x 112..117 |
| `front_wall.dxf` | Front wall | 1 | 235 × 55 | 235 × 50 body + two 12 × 5 tabs (x −100..−88, 84..96). y −112..−107 |
| `motor_plate_X.dxf` | Motor plate X (right-low) | 1 | 56 × 48 | y −70..−14, z −9..39; axis (y −42, z 11): Ø24 boss + 4× Ø3.4 NEMA holes; no tabs — sits through the deck notch |
| `motor_plate_Y.dxf` | Motor plate Y (front-low) | 1 | 56 × 49 | x −70..−14, z 0..44 + two 10 × 5 tabs; axis (x −42, z 23): Ø24 + 4× Ø3.4 |
| `motor_plate_R.dxf` | Motor plate R (front-high) | 1 | 56 × 102 | x −64..−8, z 0..97 + two 10 × 5 tabs; axis (x −36, z 70.05): Ø24 + 4× Ø3.4 |
| `motor_plate_Z.dxf` | Motor plate Z (LEFT) | 1 | 56 × 75 | y −16..40, z 0..70 + two 10 × 5 tabs; axis (y 12, z 41.5): Ø24 + 4× Ø3.4 |

Total = **8 pieces from one 600 × 400 mm sheet**. (z = 0 at deck top; plates/axes in mm.)

## Assembly (see PDF page 3)

1. **Rotate the stage layers:** unbolt the **LZ60 Z stage** from the XY top, turn it
   **180° about the vertical axis**, re-bolt the same 4 holes. Put **RS60-L** back on
   top in its **original front orientation** (R fine knob FRONT). Leave the XY stage
   untouched. Result: **X → RIGHT · Y → FRONT · Z → LEFT · R → FRONT**.
   *(50 × 50 mm 4-hole interfaces allow 0/90/180/270°; 45° does not line up.)*
2. **U-frame:** glue left wall (x −128..−123), right wall (x 112..117) and front wall
   (y −112..−107) into the deck slots/notches, standing on the bench. Wall body 50 mm
   + 5 mm tabs; **deck top = 55 mm above bench**. Back (+Y) stays open.
3. **On the microscope:** remove the original stage/carrier assembly; lower the frame
   over the microscope base until the deck sits over it (estimated base 220 × 140:
   wall gaps 13 mm left, 2 mm right, 47 mm front; deck underside 50 mm above bench =
   15 mm above estimated 35 mm base top). Optical axis / LT60 table centre = deck
   coordinates **(0, 0)**. *(Optional: add scrap MDF packers on the base top if you
   want the deck to rest there as well.)*
4. **Stage:** bolt the LT60-LM to the deck through the 4× Ø4.6 holes (50 × 50 mm,
   ±25, ±25; M4 from below). **Countersink/counterbore the deck underside** (Ø8.4 × 2.2
   or Ø9 × 2.5 mm deep) so the heads sit flush.
5. **Plates X, Y, R, Z:** insert tabs into deck slots and glue. Plate X drops through
   the open right-edge notch (x 92..117, y −70.5..−13.5): its lower NEMA screws at
   z −4.5 are reached through the notch. Plate Y (y −104.6..−99.6) and plate R
   (y −86.3..−81.3) are both at the front (13.3 mm apart); plate Z (x −118.1..−113.1)
   on the left, 4.9 mm from the left wall inner face.
6. **Motors:** bolt 4× NEMA 17 (17HS4401, 42.3 × 42.3 × 40.5, 31 × 31 M3 holes) to
   the plates, all unrolled (0°): **X face x = 104.6; Y face y = −104.6; R face
   y = −86.3; Z face x = −118.1**. Use M3 × 12 socket-head screws (16, +spares).
7. **Couplers** (`../3d_parts/`): `StageCoupler.stl` ×3 (X, Y, Z; Ø13.3 knob bore) +
   `StageCoupler_R.stl` ×1 (R; Ø9.6 knob bore), all standard 31.6 mm. Slide each onto
   its knob until the knob tip seats 16.6 mm inside the mouth; shaft enters 9 mm of
   the D-bore: X coupler x 58..89.6 / motor face x 104.6; Y coupler y −89.6..−58 /
   face y −104.6; Z coupler x −103.1..−71.5 / face x −118.1; R coupler y −71.3..−39.7
   / face y −86.3.

## Geometry / key data (stage frame: x right, y back/front = −y, z = 0 deck top, mm)

- **Deck**: x −128..+117, y −112..+42 (245 × 154), z −5..0; deck top **55 mm above
  bench** (bench z = −55).
- **Walls**: left x −128..−123, right x 112..117 (relief notch y −64..−20, z −13..−5),
  front y −112..−107; z −55..−5 body + 5 mm tabs to z 0.
- **Optical axis / light hole**: (0, 0), Ø52; LT60 stage holes (±25, ±25) Ø4.6.
- **Knob axes** (manufacturer LT60-LM CAD, config #1):
  X (y −42, z 11) → +X; Y (x −42, z 23) → −Y; **Z (y +12, z 41.5) → −X**;
  R (x −36, z 70.05) → −Y.
- **Motor bodies** (x/y/z bounds, mm; z above deck top):
  - **X (right-low)** x 104.6..145.1, y −63.15..−20.85, z −10.15..32.15 →
    lowest **44.85 mm above bench = 9.85 mm above the 35 mm base-top estimate**.
    Crosses deck/wall plane only through the deck notch and the right-wall notch
    (notch covers motor y −63.15..−20.85 with 0.85 mm margin; notch bottom z −13 vs
    motor bottom −10.15 → 2.85 mm clear).
  - **Y (front-low)** y −145.1..−104.6, x −63.15..−20.85, z 1.85..44.15 →
    56.85..99.15 above bench; entirely in front of base (y < −60).
  - **R (front-high)** y −126.8..−86.3, x −57.15..−14.85, z 48.9..91.2 →
    103.9..146.2 above bench; 4.75 mm above Y motor; entirely in front of base.
  - **Z (LEFT)** x −158.6..−118.1, y −9.15..33.15, z 20.35..62.65 →
    75.35..117.65 above bench; 8.1 mm outside base left edge (−110); 4.9 mm clear of
    left wall (wall only exists below deck).
- **Couplers (Ø18)**: lowest z above deck top: X 2.0, Y 14.0, Z 32.5, R 61.05 mm.
- **Plate Y top z 44** clears R motor bottom z 48.9 by 4.9 mm.
- **Heights**: deck top 55 mm above bench; LT60-LM table top = **135..145 mm above
  bench** (modeled stack 80 mm at the CAD Z position + 10 mm Z travel) = matches the
  photo-estimated focused slide plane ≈140 mm above bench.
- **Stage overall** (manufacturer CAD): 122.5 W × 100 D × 80 H mm at modeled Z;
  table Ø60; base 60 × 60; 4× M4 bottom mounts on 50 × 50.

## Assumptions / notes

- **Microscope estimates** (photo-scaled from published `220 × 140 × 360 mm` overall;
  no official base drawing): base top ≈35 mm, base y −60..+80, arm front ≈y +45
  (keep-out x −30..35), original stage top at photo pose ≈127 mm, focused slide plane
  ≈140 mm above bench (±8 mm). **Verify on the real microscope**: with the 40×
  objective and a slide in focus, measure **base top → slide** (estimate ≈105 mm; deck
  top is 55 mm, LT60 table 135..145 → base top should be ≈30..40 mm for a match). If
  your base top is higher, the deck sits on it / clearance decreases; if lower, add
  packers or shim walls.
- **Layer rotation** (50 × 50 mm centred 4-hole patterns on LZ60 and RS60-L) was
  confirmed by the team on the real stage. Only 0/90/180/270° relative rotations line
  up; 45° would need an adapter plate.
- Slot width = nominal 5.0 mm MDF thickness — test one tab on scrap; do not scale the
  DXFs (INSUNITS = mm).
- LT60-LM table top is solid in CAD except a small centre hole → add a bored sample
  plate or verify the transmitted-light path.

## Files generated from

- `source/generate_wood.py` — parametric geometry, validation, DXFs, `source/build.json`.
- `source/render_drawings.py` — PDF + preview PNGs.
- Run: `python source/generate_wood.py` then `python source/render_drawings.py`.

## Related parts

- 3D-printed couplers only: `../3d_parts/` (`StageCoupler.stl` ×3, `StageCoupler_R.stl` ×1).
- Hardware to buy: `../../buy_list.html`.
- Fusion: **`SOFS_2`** updated & saved for Rev. D (own clean stage model + wood set +
  approximate microscope reference); screenshots `../preview/fusion_revD_*.png`.
- Manufacturer reference research (real SELN CAD, catalog, knob positions):
  `../../research/SELN_LT60-LM/`.
