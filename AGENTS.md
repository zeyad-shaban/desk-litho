# Project notes for future agents — Sitty motorised LT60-LM stage

Read this before touching geometry or quoting numbers. The project is a motorised
**SELN LT60-LM** 4-axis manual stage (XYZR) mounted under an **XSP-36 / XSP-36TV**
compound microscope, on a **5 mm MDF** laser-cut platform with 4 NEMA 17 motors and
3D-printed couplers.

## 1. Ground truth (do NOT re-estimate the stage)

- Manufacturer / real CAD, catalog pages, part GLBs, assembly structure and notes:
  **`research/SELN_LT60-LM/`** (read `README.md` there first).
  - `cad_glb/` — real SELN GLBs (LT60-LM and LT60-RM parts).
  - `cad_config/preview3d_L.json` — manufacturer assembly transforms.
  - `catalog/`, `pages/` — SELN 2016 catalog pages (LT60 pp. 107–108 etc.).
- The LT60-LM is three stacked SELN sub-stages: **LY60-LM** (XY) + **LZ60** (Z,
  horizontal-lift) + **RS60-L** (rotary). Catalog options L/R/C are *different
  sub-stage models*, NOT relocatable holes. Knobs/micrometer heads are clamp-in but
  each axis body has one clamp bore — do not tell the user knobs can be re-inserted
  elsewhere on the same hardware.
- Real stage numbers (manufacturer CAD, mm; x right, y back/front = −y, z up):
  - table Ø60, base 60×60, 4× M4 bottom mounts on 50×50 (**±25, ±25**).
  - Overall 122.5 W × 100 D × 80 H mm at modeled Z; catalog thickness 80–90 (Z travel 10).
  - Knob axes in delivered LT60-LM: **X** y −42, h 11 → +X; **Y** x −42, h 23 → −Y;
    **Z** y −12 (right) h 41.5 → +X; **R fine** x −36, h 70.05 → −Y.
  - Interfaces between layers: **centred 50×50 mm 4-hole squares** (XY top M4 3×3
    grid, Z base 4×Ø4.5, Z top M4 3×3, RS base 4×Ø4.5) → each layer can be re-bolted
    in **0/90/180/270°** steps; 45° needs an adapter plate. Confirmed by the team on
    the real stage. **R must stay on top.**

## 2. Current design = Rev. D (layer-rotation layout) — CONFIRMED POSSIBLE

- **XY stage untouched**: X knob RIGHT (h 11), Y knob FRONT (h 23).
- **LZ60 Z stage flipped 180° about vertical** on the XY top: **Z knob LEFT**
  (axis y +12, h 41.5, pointing −X).
- **RS60-L back in its original front orientation** on top: **R fine knob FRONT**
  (x −36, h 70.05).
- All 4 motors **axis-aligned (0°, unrolled)**, **standard 31.6 mm couplers**:
  `StageCoupler.stl` ×3 (X, Y, Z; Ø13.3 knob bore) + `StageCoupler_R.stl` ×1 (R;
  Ø9.6 knob bore). **No long coupler, no RM sub-stage, no rolled/45° motors.**
- Stage frame: **z=0 = deck top = LT60 stage bottom; bench z = −55; optical axis /
  table centre = (0,0); x right, y back (arm side), front = −y.**
- Deck **245 × 154** (x −128..117, y −112..42), top **55 mm above bench**, 5 mm MDF.
  Walls 50 mm + 5 mm tabs (left x −128..−123, right x 112..117 with top relief notch
  y −64..−20 z −13..−5, front y −112..−107); open back.
  Deck features: Ø52 light hole at (0,0), 4× Ø4.6 stage holes at (±25,±25), wall-tab
  slots, plate-tab slots, and an open right-edge notch x 92..117, y −70.5..−13.5 for
  plate X + low X motor.
- Motor/plate/coupler coordinates (exact from CAD + NEMA 17 17HS4401 42.3×42.3×40.5,
  31×31 holes, 24 mm shaft, 9 mm shaft engagement → tip-to-face 46.6 mm):
  - X (right-low): axis y −42 z 11; coupler x 58..89.6; plate x 99.6..104.6; face
    x 104.6; body x 104.6..145.1, y −63.15..−20.85, z −10.15..32.15 (lowest 44.85 mm
    above bench).
  - Y (front-low): axis x −42 z 23; tip y −58; coupler y −89.6..−58; plate y
    −104.6..−99.6; face y −104.6; body y −145.1..−104.6, x −63.15..−20.85, z 1.85..44.15.
  - R (front-high): axis x −36 z 70.05; tip y −39.7; coupler y −71.3..−39.7; plate y
    −86.3..−81.3; face y −86.3; body y −126.8..−86.3, x −57.15..−14.85, z 48.9..91.2
    (4.75 mm above Y motor; plate Y top z 44 clears by 4.9 mm).
  - Z (left): axis y +12 z 41.5; tip x −71.5; coupler x −103.1..−71.5; plate x
    −118.1..−113.1; face x −118.1; body x −158.6..−118.1, y −9.15..33.15, z 20.35..62.65
    (8.1 mm outside base left edge −110).
- LT60 table top = deck 55 + stack 80..90 = **135–145 mm above bench**.

## 3. What is still ESTIMATED (always flag it)

Microscope reference is **photo-scaled, not a datasheet drawing** — see
`research/microscope_XSP-36/README.md`:
- base footprint 220×140 centred on axis (x ±110, y −60..+80), **base top ≈ 35 mm**
  above bench, **arm front ≈ y +45** (keep-out x −30..35), **focused slide plane
  ≈ 140 mm** above bench (≈105 mm above base top).
- Rev. D deck height 55 relies on base top ≈30–40 mm (low X motor clears a 35 mm base
  top by 9.85 mm; base top must be < ~44 mm) and places the LT60 table at 135–145 mm.
- Open items if the user supplies measurements: base top height, focused slide height
  (base top → slide), base outline relative to axis, arm front face.

Everything in `manufacturing/wood/source/generate_wood.py` is exact arithmetic from
the stage CAD + NEMA 17 standard dims + microscope estimates above. It validates the
package (`ALL CHECKS PASSED`) and writes the DXFs + `build.json`.

## 4. Files & how to regenerate

- **Send list:** `manufacturing/wood/drawings/MDF5_Manufacturer_Package.pdf`,
  `manufacturing/wood/dxf/MDF5_CutSheet_ALL.dxf` (8 pieces, one 600×400 sheet, 5 mm
  MDF); couplers in `manufacturing/3d_parts/` (`StageCoupler.stl` ×3 +
  `StageCoupler_R.stl` ×1, unchanged tolerance-adjusted 31.6 mm parts);
  `buy_list.html`; previews in `manufacturing/preview/` (incl. `fusion_revD_*.png`).
- Generators: `manufacturing/wood/source/generate_wood.py` then
  `render_drawings.py` (run from any cwd; they use paths relative to source file).
  Constants at top of `generate_wood.py` are the single source of truth.
- Fusion: cloud doc **`SOFS_2`** saved with Rev. D (own simplified stage model with
  real knob axes + 8 wood pieces + motors/couplers + approximate microscope ref; old
  Rev. C components removed; root legacy bodies/sketches hidden via folder lightbulbs,
  `root.isBodiesFolderLightBulbOn=False`). `SOFS_2_original_backup.f3d` is the old
  backup. Fusion was closed after saving.
- READMEs: `README.md` (project map), `manufacturing/README.md`,
  `manufacturing/wood/README.md`, `manufacturing/3d_parts/*.md`.
- `layer_rotation_check.png` in `research/SELN_LT60-LM/` is the diagram sent to the
  team confirming layer rotation.

## 5. Environment notes

- Windows, PowerShell; Fusion MCP at `http://127.0.0.1:27182/mcp` via
  `%TEMP%\opencode\fmcp.py script <file.py> [--readonly]` (only when Fusion open; long
  scripts can exceed the 180 s HTTP timeout — check Fusion title/asterisk before
  assuming failure). Creating components resets previous occurrence transforms —
  always re-apply pose table after creation.
- The user previously got burned by estimates presented as facts and by assumed knob
  relocation (Rev. C). Trust the saved research/catalog/CAD, label estimates loudly.
