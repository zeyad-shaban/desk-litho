# XSP-36 / XSP-36TV microscope — reference material & estimates

Saved copies of the product material used for the stage platform design.

## Files

- `vevor_manual_0.pdf`, `vevor_manual_1.pdf` — VEVOR XSP-36 / XSP-36TV user manual
  (technical parameters + parts list; **no dimensioned base drawing**).
- `micro_img_0..5.jpg` — AliExpress listing photos of the XSP-36TV microscope
  (used to photo-scale the base/arm heights).
- `stage_img_0..5.jpg` — AliExpress listing photos/drawing of the LT60-LM stage
  (supplied reference; the exact manufacturer CAD is in `../SELN_LT60-LM/`).

## Published / from manual (trusted)

- Overall dimensions: **220 W × 140 D × 360 H mm**; weight 3.28 kg (XSP-36TV).
- Built-in mechanical stage: 115 × 125 mm, travel 72 × 30 mm.
- Focusing: coarse 14 mm, fine 1.3 mm (moves the stage carrier).
- Objectives 4× / 10× / 40×(S) / 100×(S) oil; condenser Abbe NA 1.25;
  mechanical tube length 160 mm; objective conjugate distance 185 mm; parfocal 10 mm.
- LED illumination (3 V), Abbe condenser with iris.

## Photo-scaled ESTIMATES (NOT from any drawing — verify on the real scope)

- Base footprint 220 × 140 mm centred on the optical axis: x −110..+110, y −60..+80
  (published overall 220 × 140; depth position is assumed).
- **Base top height ≈ 35 mm above bench** (range 33–40; scaled from listing photos,
  ~±3–5 mm).  Frame wall cavity is sized for this.
- Original mechanical stage top at photo pose ≈ 127 mm above bench;
  **focused slide plane ≈ 140 mm above bench (± ~8 mm)** = **≈ 105 mm above base top**.
- Arm/column keep-out: front face ≈ **y = +45 mm** behind optical axis, width ≈ 65 mm
  (x −30..+35), from base top up to head.
- Objective lowest tip in photo ≈ 142 mm above bench.

## Measurements that would settle the open items

1. **Base top height above bench** (design assumes 35 mm; low X motor bottom is
   44.85 mm above bench → base top must stay below ~44 mm for clearance).
2. **Focused slide plane above bench** with the 40× objective (assumes ≈140 mm;
   LT60 table top sits at 135–145 mm above bench with the Rev. D deck at 55 mm).
   Equivalent: distance base top → slide top (assumed ≈105 mm).
3. Base outline relative to the optical axis (front/back/left/right edges) and the
   arm front-face distance behind the axis (frame fit; deck back edge is at y=+42).

If these differ from the estimates, update the constants in
`manufacturing/wood/source/generate_wood.py` (BENCH_Z / DECK height / footprint) and
regenerate the wood package + Fusion model.
