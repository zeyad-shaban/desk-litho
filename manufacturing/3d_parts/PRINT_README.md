# 3D-printed parts - Sitty motorised LT60-LM stage (Rev. D)

Only the **four couplers** need 3D printing. Everything else (245 x 154 mm
deck, open-backed riser walls, four motor plates) is laser-cut **5 mm MDF** - see
`../wood/`.

## Files

| File | Qty | Fits | Material / print |
|---|---|---|---|
| `StageCoupler.stl` | **3** (+spares) | **X, Y and Z axes** (all O13 mm micrometer knobs) | PETG or PLA+, 0.2 mm layers |
| `StageCoupler_R.stl` | **1** (+1 spare) | **R fine-adjust knob** (O9.3 mm knob) | PETG or PLA+, 0.2 mm layers |

All couplers are the standard **31.6 mm long, O18.0 mm** design (no long coupler is
needed in Rev. D). They are tolerance-adjusted for FDM (+0.2/+0.3 mm on bores):
- **Motor side: O5.3 mm D-shaped bore** for the 17HS4401 5 mm D-shaft
  (flat 2.15 mm from axis, chord 3.098 mm -> 0.15 mm nominal radial clearance).
- **Knob side: round bore** - O13.3 mm (`StageCoupler`, used on X, Y, Z) or
  O9.6 mm (`StageCoupler_R`, used on R).
- **2 x O2.8 mm radial set-screw pilot holes** near the knob mouth (M3 grub screws),
  at 5.6 mm and 9.6 mm from the mouth.
- Outside diameter **O18.0 mm**, length **31.6 mm**.

## Positions on the Rev. D stage (stage frame: z=0 deck top, x right, y back/front=-y)

| Axis | Knob axis | Points | Knob tip / coupler span | Motor face | Shaft entry |
|---|---|---|---|---|---|
| X (right-low) | y = -42, z = 11 | +X | x 58.0 -> coupler x 58.0..89.6 | x = 104.6 | 9 mm |
| Y (front-low) | x = -42, z = 23 | -Y | y -58.0 -> coupler y -89.6..-58.0 | y = -104.6 | 9 mm |
| Z (LEFT, LZ60 flipped 180°) | y = +12, z = 41.5 | -X | x -71.5 -> coupler x -103.1..-71.5 | x = -118.1 | 9 mm |
| R fine (front-high) | x = -36, z = 70.05 | -Y | y -39.7 -> coupler y -71.3..-39.7 | y = -86.3 | 9 mm |

All heights z are above the deck top (55 mm above bench). Shafts are 24 mm long and
enter the D-bore end 9 mm in every case.

## Slicing / printing

- **Orientation:** stand every coupler on one end with the cylinder axis vertical so
  the round bores stay circular; no supports needed (internal step is a ring bridge,
  clean the O2.8 radial holes with a 2.8 mm drill).
- **Perimeters:** >= 4 walls. **Infill:** 100 % recommended (or >= 60 % gyroid).
- **Layer height:** 0.16-0.20 mm, 0.4 mm nozzle.
- **Clocking the D-bore:** slide the coupler onto the motor shaft and rotate it about
  its axis until the D-bore flat lines up with the motor shaft flat; then slide it
  onto the round knob and tighten the two M3 grub screws. Clocking is free because the
  knob is round (no motor is rolled in Rev. D).
- **Fit check:** coupler should slide onto its knob and motor shaft by hand. Do not
  over-tighten grub screws on the thin (about 2.35 mm) wall of the O13.3 bore.

## Metal fallback (optional)

If a printed coupler ever slips or is too compliant, replace it with a metal coupling
(two-piece clamp coupling or rigid 5->13 mm bush) - the printed couplers are the cheap,
working option and only drive micrometer knobs (very low torque).
