# Litho Stage Platform — Motorised XYZR Stage for the XSP-36 Microscope

A motorised **SELN LT60-LM** 4-axis stage (X, Y, Z, R) mounted under an **XSP-36 / XSP-36TV**
compound microscope, carried by a laser-cut **5 mm MDF** platform with **4× NEMA 17**
stepper motors and **3D-printed couplers**.

> **Status: Rev. D — layer-rotation layout** (confirmed possible on the real stage).
> Manufacturing files are generated and validated (`ALL CHECKS PASSED`); a few microscope
> dimensions are still photo-scaled estimates and should be measured on the real scope
> before cutting (see [Before you cut](#before-you-cut--verify-on-the-real-microscope)).

![Rev. D isometric view](manufacturing/preview/fusion_revD_iso.png)

## The design in one paragraph

The LT60-LM is **three stacked SELN sub-stages** bolted through centred 50 × 50 mm 4-hole
patterns: **LY60-LM** (XY) + **LZ60** (Z, horizontal lift) + **RS60-L** (R rotary). Because
each interface is a 4-hole square, the layers can be re-bolted in 90° steps as long as the
R stage stays on top. Rev. D keeps the **XY stage untouched** (X knob **right**, h 11;
Y knob **front**, h 23), flips the **LZ60 Z stage 180°** (Z knob **left**, h 41.5) and
returns **RS60-L** to its original front orientation (R knob **front**, h 70.05). All four
motors are axis-aligned (no rolled motors) and use the standard **31.6 mm** couplers.

| Axis | Knob side | Knob height above stage bottom | Motor | Coupler |
|---|---|---|---|---|
| X | right | 11.0 mm | NEMA 17 17HS4401, axis-aligned | `StageCoupler.stl` |
| Y | front | 23.0 mm | NEMA 17 17HS4401, axis-aligned | `StageCoupler.stl` |
| Z | left (LZ60 flipped 180°) | 41.5 mm | NEMA 17 17HS4401, axis-aligned | `StageCoupler.stl` |
| R | front | 70.05 mm | NEMA 17 17HS4401, axis-aligned | `StageCoupler_R.stl` |

**Wood platform (all 5 mm MDF):** deck **245 × 154 mm**, deck top **55 mm above the bench**,
carried by an open-backed U-frame (left, right and front walls; 50 mm body + 5 mm tabs).
The right wall has a relief notch for the low X motor, and the deck has an open right-edge
notch for the X motor plate. The LT60-LM bolts onto the deck through 4× M4 holes on a
50 × 50 mm square at the optical axis `(0, 0)`; the table top lands at **135–145 mm above
the bench**, matching the estimated focused-slide plane (~140 mm).

| Plan view | Assembly view |
|---|---|
| ![Plan view](manufacturing/preview/plan_top.png) | ![Assembly view](manufacturing/preview/assembly_iso.png) |

## Repository map

| Path | What's inside |
|---|---|
| [`manufacturing/`](manufacturing/) | Hand-off index for the wood and 3D-printed parts |
| [`manufacturing/wood/`](manufacturing/wood/) | **Laser-cutting package (Rev. D)**: 4-page PDF, combined and individual DXFs, cut list, assembly steps, clearances, assumptions |
| [`manufacturing/3d_parts/`](manufacturing/3d_parts/) | **3D-printed couplers only**: `StageCoupler.stl` ×3 + `StageCoupler_R.stl` ×1, with print and tolerance notes |
| [`manufacturing/preview/`](manufacturing/preview/) | 2D previews, Fusion screenshots (`fusion_revD_*.png`) and the pre-change backup `SOFS_2_original_backup.f3d` |
| [`research/SELN_LT60-LM/`](research/SELN_LT60-LM/) | Manufacturer ground truth: real SELN CAD (GLBs + assembly transforms), 2016 catalog pages, renders, knob-axis findings |
| [`research/microscope_XSP-36/`](research/microscope_XSP-36/) | Microscope reference: VEVOR manual, listing photos, and the separation of published facts vs. photo-scaled estimates |
| [`firmware/StageMotorizer/`](firmware/StageMotorizer/) | PlatformIO / ESP32 stage firmware |
| [`thesis/`](thesis/) | Thesis source, figures and output PDF |
| [`buy_list.html`](buy_list.html) | Interactive checklist of **new items only** to buy (MDF, fasteners, couplers) |
| [`AGENTS.md`](AGENTS.md) | Notes for AI agents (OpenCode) continuing this project: ground truth, exact numbers, what is still estimated, regeneration/Fusion notes |

## Files to send out (Rev. D)

### 1) 3D printing — couplers only (`manufacturing/3d_parts/`)

| File | Qty | Notes |
|---|---|---|
| `StageCoupler.stl` | **3** (X, Y, Z) | Ø13.3 knob bore, 31.6 mm long, Ø18 OD |
| `StageCoupler_R.stl` | **1** (R fine axis) | Ø9.6 knob bore, 31.6 mm long, Ø18 OD |

Print at 100 % infill, ≥ 4 walls. Both STLs are the unchanged tolerance-corrected versions
(Ø5.3 D-bore, flat 2.15). The 67 mm long coupler from Rev. C is obsolete and was removed —
if you already have the corrected batch (2× `StageCoupler` + 1× `StageCoupler_R` + long),
you only need **one more `StageCoupler.stl`** and simply don't use the long one.

### 2) Laser cutting — 5 mm MDF (`manufacturing/wood/`)

- **`manufacturing/wood/drawings/MDF5_Manufacturer_Package.pdf`** — 4 pages: build notes,
  cut list + sheet layout, top/front/right views, isometric schematic.
- **`manufacturing/wood/dxf/MDF5_CutSheet_ALL.dxf`** — all **8 pieces on one 600 × 400 mm**
  5 mm MDF sheet (layer `CUT` = cut geometry, `NOTES` = labels/border only).
- **`manufacturing/wood/dxf/*.dxf`** — individual parts, mm, normalised to origin.

| DXF | Part | Qty | Size (mm) | Notes |
|---|---|---|---|---|
| `top_deck.dxf` | Top deck | 1 | 245 × 154 | Ø52 light hole at (0, 0); 4× Ø4.6 stage holes at (±25, ±25); wall-tab slots and plate-tab slots; open right-edge notch for plate X + low X motor |
| `side_wall_left.dxf` | Side wall, LEFT | 1 | 154 × 55 | 154 × 50 body + two 10 × 5 tabs |
| `side_wall_right.dxf` | Side wall, RIGHT (notched) | 1 | 154 × 55 | same + top relief notch for the low X motor |
| `front_wall.dxf` | Front wall | 1 | 235 × 55 | 235 × 50 body + two 12 × 5 tabs |
| `motor_plate_X.dxf` | Motor plate X (right-low) | 1 | 56 × 48 | Axis (y −42, z 11): Ø24 boss + 4× Ø3.4 NEMA holes; no tabs — sits through the deck notch |
| `motor_plate_Y.dxf` | Motor plate Y (front-low) | 1 | 56 × 49 | Axis (x −42, z 23): Ø24 + 4× Ø3.4; two 10 × 5 tabs |
| `motor_plate_R.dxf` | Motor plate R (front-high) | 1 | 56 × 102 | Axis (x −36, z 70.05): Ø24 + 4× Ø3.4; two 10 × 5 tabs |
| `motor_plate_Z.dxf` | Motor plate Z (LEFT) | 1 | 56 × 75 | Axis (y +12, z 41.5): Ø24 + 4× Ø3.4; two 10 × 5 tabs |

Total = **8 pieces from one 600 × 400 mm sheet**. Do not scale the DXFs (INSUNITS = mm);
slot width is nominal 5.0 mm MDF thickness — test one tab on scrap first.

![Cut sheet layout](manufacturing/preview/sheet_layout.png)

## Assembly summary

1. **Rotate the stage layers:** unbolt the **LZ60 Z stage** from the XY top, turn it
   **180° about the vertical axis**, re-bolt the same 4 holes. Put **RS60-L** back on top
   in its original front orientation. Leave the XY stage untouched.
   Result: **X → RIGHT · Y → FRONT · Z → LEFT · R → FRONT**. (Only 0/90/180/270° line up;
   45° would need an adapter plate.)
2. **U-frame:** glue left wall, right wall and front wall into the deck slots/notches,
   standing on the bench. Deck top = 55 mm above the bench; back (+Y) stays open.
3. **On the microscope:** remove the original stage/carrier assembly; lower the frame over
   the microscope base. Optical axis / LT60 table centre = deck coordinates **(0, 0)**.
4. **Stage:** bolt the LT60-LM to the deck through the 4× Ø4.6 holes (M4 from below).
   Countersink/counterbore the deck underside (Ø8.4 × 2.2 or Ø9 × 2.5 mm deep) so the
   screw heads sit flush.
5. **Plates X, Y, R, Z:** insert tabs into deck slots and glue. Plate X drops through the
   open right-edge notch; its lower NEMA screws at z −4.5 are reached through the notch.
6. **Motors:** bolt 4× NEMA 17 (17HS4401, 42.3 × 42.3 × 40.5 mm, 31 × 31 M3 holes) to the
   plates with M3 × 12 socket-head screws (16 + spares). Motor faces: **X x = 104.6;
   Y y = −104.6; R y = −86.3; Z x = −118.1**.
7. **Couplers:** slide each onto its knob until the knob tip seats 16.6 mm inside the mouth;
   the motor shaft enters 9 mm of the D-bore.

Full coordinates, clearances and notes: [`manufacturing/wood/README.md`](manufacturing/wood/README.md)
and [`manufacturing/wood/drawings/MDF5_Manufacturer_Package.pdf`](manufacturing/wood/drawings/MDF5_Manufacturer_Package.pdf).

## Exact numbers vs. estimates

**Exact (from manufacturer CAD, catalog and standard part dimensions):**

- LT60-LM geometry and all 4 knob axes (SELN CAD): X (y −42, h 11), Y (x −42, h 23),
  Z (y +12 after the 180° flip, h 41.5), R (x −36, h 70.05). Stage is 122.5 × 100 × 80 mm
  at modeled Z (catalog thickness 80–90), Ø60 table, 60 × 60 base, 4× M4 bottom mounts on
  50 × 50 (±25, ±25).
- NEMA 17 17HS4401: 42.3 × 42.3 × 40.5 mm, 31 × 31 mm bolt pattern, Ø5 × 24 mm shaft.
- Every motor, plate, coupler and clearance coordinate in `generate_wood.py` is arithmetic
  from those dimensions, and validated: `ALL CHECKS PASSED`.
  - X motor lowest point **44.85 mm above the bench**; X–Y–R–Z motors do not collide
    (Y and R motors have a 4.75 mm vertical gap; plate Y top clears R motor by 4.9 mm).
  - Coupler lowest points above deck top: X 2.0, Y 14.0, Z 32.5, R 61.05 mm.

**Photo-scaled estimates (no official base drawing from the microscope maker — verify on
the real scope):**

- Base footprint 220 × 140 mm centred on the optical axis: x −110..+110, y −60..+80.
- **Base top height ≈ 35 mm above the bench** (≈ ±3–5 mm).
- **Focused slide plane ≈ 140 mm above the bench** with the 40× objective (≈ 105 mm above
  the base top).
- Arm/column front face ≈ y +45 mm behind the axis, keep-out x −30..+35.

See [`research/microscope_XSP-36/README.md`](research/microscope_XSP-36/README.md).

## Before you cut — verify on the real microscope

1. **Base top height above the bench.** The design assumes 35 mm; the low X motor's bottom
   is 44.85 mm above the bench, so the base top must stay below ~44 mm for clearance
   (current margin 9.85 mm at 35 mm).
2. **Base top → slide with the 40× objective in focus** (estimated ≈ 105 mm, i.e. slide
   ≈ 140 mm above the bench). The Rev. D deck puts the LT60 table top at 135–145 mm.
   If your measurement differs by more than ±3–5 mm, the wall/deck height needs adjusting.
3. **Base outline relative to the optical axis** and the **arm front-face distance** behind
   the axis (frame fit; the deck back edge is at y = +42).

If measurements differ, edit the constants at the top of
`manufacturing/wood/source/generate_wood.py` and regenerate.

## Regenerating the package

```powershell
python manufacturing/wood/source/generate_wood.py   # geometry, validation, DXFs, build.json
python manufacturing/wood/source/render_drawings.py # PDF + preview PNGs
```

`manufacturing/wood/source/generate_wood.py` is the single source of truth for the wood
geometry. The Fusion 360 cloud document **`SOFS_2`** holds the matching 3D assembly
(clean own stage model with real knob axes, 8 wood parts, 4 motors, 4 couplers and an
approximate microscope reference); screenshots are in `manufacturing/preview/fusion_revD_*.png`.
A local backup of the pre-Rev. D document is `manufacturing/preview/SOFS_2_original_backup.f3d`.

## Continuing with an AI agent (OpenCode)

Read [`AGENTS.md`](AGENTS.md) first. It records:

- the manufacturer ground truth and where the real CAD/catalog files live,
- the confirmed Rev. D layout and all exact motor/plate/coupler coordinates,
- **what is still estimated** and must be flagged as such,
- how to regenerate the wood package and update the Fusion model.

## Notes & credits

- **Stage:** SELN LT60-LM (Dongguan Shengling Precision Machinery / 东莞市盛菱精密机械有限公司).
  Manufacturer CAD, catalog and renders in `research/SELN_LT60-LM/` are the property of SELN
  and included for reference only.
- **Microscope:** XSP-36 / XSP-36TV; VEVOR manual and listing photos in
  `research/microscope_XSP-36/` remain the property of their respective owners.
- LT60-LM table top is solid in CAD except a small centre hole — add a bored sample plate
  or verify the transmitted-light path before relying on it.
- Financial/purchase documents (`purchases/`, `thesis/docs/Final_Purchases.xlsx`) and the
  separate `litho_ai` repository copy are intentionally excluded from this repository.
