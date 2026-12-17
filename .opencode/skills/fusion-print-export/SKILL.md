---
name: fusion-print-export
description: Prepare and export Fusion parts for FDM 3D printing - inspect mating bores, apply printer-tolerance compensation to holes and D-shaft profiles, verify the final clearances from the B-rep, and export clean single-body STL/STEP files with sensible mesh settings. Use alongside fusion-core for any coupler, bushing, bracket or print-ready CAD export.
license: MIT
compatibility: Autodesk Fusion 2707+ via the built-in Fusion MCP server.
metadata:
  version: "1.0.0"
---

# Fusion print prep and export

Use after `fusion-core`. The goal is a printable part that drops onto its real mating hardware, not just a pretty export.

## 1. Measure the mating geometry first

Before changing anything, record the current B-rep facts:

- Each inner cylindrical face: radius, axis, origin, axial span (`face.geometry.radius`, `.axis`, `.origin`).
- Each planar face that truncates a bore (D-shaft flat): plane origin/normal -> perpendicular distance from the shaft axis.
- Part outer bbox, total length, wall thickness between bores.
- Mating hardware: nominal shaft diameter and D-flat from the reference model / datasheet (e.g. NEMA 17 17HS4401 = 5 mm shaft, D-cut 0.5 mm -> flat is 2.0 mm from axis, chord 3.0 mm).

Convert API values to mm (`cm * 10`). A bore that looks "close" in cm is often only 10–20 microns of clearance.

## 2. Compensation rule for FDM (200 microns typical)

The printer tolerance (e.g. **200 µm = 0.2 mm**) is a dimensional error, so design clearance must absorb it rather than sitting at nominal size.

- **Round clamping/sliding bores**: add the printer tolerance on diameter on top of the original designed clearance, and give line-to-line bores a little extra. Rule used on the Sitty couplers: +0.2 mm diameter over original; for a bore that was line-to-line with the reference (Ø13.0 vs measured Ø12.982), open to Ø13.4 so a worst-case 0.2 mm undersized print still clears. Set-screw bores tolerate slightly loose better than tight.
- **D-shaft bores**: do not offset only the circle. A D-shaft fit needs a **uniform clearance `c`** around the nominal shaft profile:
  - `R_hole = R_shaft + c`
  - `flat_distance_hole = flat_distance_shaft + c`
  - `chord = 2 * sqrt(R_hole^2 - flat_distance_hole^2)`
  - Example used for a 5 mm NEMA 17 D-shaft with original Ø5.1 bore: target Ø5.3 -> `c = 0.15 mm`, `R = 2.65`, flat at `2.0 + 0.15 = 2.15 mm`, chord `3.09839 mm`. With a 0.2 mm-small print the bore becomes Ø5.1 and still fits; nominal print leaves 0.15 mm radial clearance and keeps backlash small.
- Never make the flat deeper than nominal + clearance; enlarging only the circle while leaving the flat at the old distance can still pinch the flat.
- Keep set-screw hole diameters and positions as designed unless the user asks to change hardware; opening a main bore does not require touching them.
- Verify after editing: recompute/read back each inner cylinder radius, flat distance, wall thickness and timeline health. Check `volume` dropped/increased as expected.

## 3. Parametric edit vs rebuild

Prefer editing the driving sketch/model parameter (`design.allParameters.itemByName("d5").expression = "5.3 mm"`) so downstream features stay parametric. For a D-bore, both the circle diameter and the flat chord dimension usually need updating together. Re-query the final body after Fusion recomputes; do not trust the expression alone. Undo/revert if timeline health degrades.

## 4. Export checklist

- Export only the part body (`design.rootComponent.bRepBodies.item(0)`), never the root component/assembly with reference meshes (NEMA/LT60 models make huge dirty STLs). Use `exportManager.createSTLExportOptions(body, path)`.
- Binary STL, custom refinement ~0.01 mm surface deviation, ~0.1 rad normal deviation, <=1 mm max edge for small parts. Verify triangle count and bbox on disk.
- Keep the original orientation/scale; report dimensions in mm. Don't randomize origin if the printer workflow expects the CAD layout.
- Print-ready STL is the default deliverable; STEP is optional for CAD reuse (needs a single-body component, see `fusion-core`).
- Put files in a clearly named folder (`couplers/`), keep original filenames (`StageCoupler.stl`, `StageCoupler_R.stl`), and add a short README stating: nominal vs modified bore sizes, clearance assumption, printer tolerance, and reference hardware.
- Save the modified Fusion design only when the user wants the change persisted (cloud versions are recoverable).
