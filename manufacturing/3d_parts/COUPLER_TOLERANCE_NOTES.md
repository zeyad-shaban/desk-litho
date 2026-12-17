# Stage couplers - FDM tolerance-adjusted exports (Rev. D)

Exported from the Fusion designs `StageCoupler` and `StageCoupler_R`. Files are binary
STLs, watertight, containing only the coupler body. Design unchanged from Rev. B/C;
only the quantities / assignments are updated for the Rev. D layer-rotation layout.

## What was changed / verified

Assumed FDM dimensional tolerance: **200 um (0.2 mm)**. Holes on FDM printers tend to
print undersized, so mating bores were opened while keeping the outer geometry and the
two O2.8 mm radial set-screw holes unchanged.

| Feature | Original | Adjusted | Result |
|---|---|---|---|
| Outer body | O18.0 mm | unchanged | - |
| Length (both couplers) | 31.6 mm | unchanged | - |
| Set-screw holes (both) | 2 x O2.8 mm | unchanged | 5.6 and 9.6 mm from knob mouth |
| NEMA 17 D-shaft bore (both) | O5.10; flat 1.991 from axis; chord 3.1854 | **O5.30; flat 2.150 from axis; chord 3.0984** | 0.15 mm nominal radial clearance on a O5.0 D-shaft (0.5 mm D-cut) |
| Knob bore - `StageCoupler` | O13.0 mm | **O13.3 mm** | +0.3 mm diameter, set-screw clamped |
| Knob bore - `StageCoupler_R` | O9.3 mm | **O9.6 mm** | +0.3 mm diameter, set-screw clamped |

A vertical constraint was added to the D-bore sketch in `StageCoupler` and
`StageCoupler_R` so the flat stays perpendicular to the shaft axis when parameters are
edited; both designs recalculate with all timeline features healthy.

## Exported parts

| File | Qty | Outer (mm) | Shaft bore | Knob bore | Volume (STL) |
|---|---|---|---|---|---|
| `StageCoupler.stl` | **3** (X, Y, Z) | O18.0 x 31.6 | O5.3 D-bore, flat 2.15 | O13.3 x 16.6 deep | 5.3905 cm3 |
| `StageCoupler_R.stl` | **1** (R) | O18.0 x 31.6 | O5.3 D-bore, flat 2.15 | O9.6 x 16.6 deep | 6.4722 cm3 |

STL settings: binary, 5 um surface deviation, ~2.9 deg normal deviation, 0.5 mm max edge.

## Assembly data for the couplers (Rev. D; z=0 deck top, x right, y back)

- Standard couplers slide onto their knob until the knob tip reaches the internal step
  16.6 mm inside the mouth.
- Motor shafts (24 mm long) enter the D-bore end **9 mm**:
  - X (right-low): axis y=-42, z=11; knob tip x=58.0 -> coupler x 58.0..89.6, motor face x=104.6 (shaft x 80.6..104.6).
  - Y (front-low): axis x=-42, z=23; knob tip y=-58.0 -> coupler y -89.6..-58.0, motor face y=-104.6 (shaft y -80.6..-104.6).
  - Z (LEFT, LZ60 flipped 180 deg): axis y=+12, z=41.5; knob tip x=-71.5 -> coupler x -103.1..-71.5, motor face x=-118.1 (shaft x -94.1..-118.1).
  - R fine (front-high): axis x=-36, z=70.05; knob tip y=-39.7 -> coupler y -71.3..-39.7, motor face y=-86.3 (shaft y -62.3..-86.3).
- Coupler lowest points above deck top: X 2.0 mm, Y 14.0 mm, Z 32.5 mm, R 61.05 mm.
- No motor is rolled in Rev. D. Coupler clocking about its own axis is free (round
  knob); align the D-bore flat to the motor shaft flat before tightening the knob set
  screws.
