# SELN LT60-LM stage — manufacturer research & real CAD (ground truth)

Research collected while checking whether the LT60-LM micrometer ("knob") positions
can be relocated. **No project manufacturing files were changed.**

> **Update (Rev. D implementation):** the team confirmed on the real stage that the
> three layers can be re-bolted in any 90° orientation (R on top). The implementation
> in `manufacturing/` (Rev. D) leaves the XY stage as delivered (X knob right, Y knob
> front), flips the **LZ60 Z stage 180°** (Z knob left) and puts **RS60-L back in its
> original front orientation** (R knob front). All motors use standard 31.6 mm couplers.

## Identity

- Your AliExpress link `aliexpress.com/item/32848793970.html` = **"XYZR60-LM / LT60-LM"**
  (store brand ZYSHTNC; OEM is **SELN — 东莞市盛菱精密机械有限公司 / Dongguan Shengling
  Precision Machinery**, `www.dg-sl.com`).
- Manufacturer page: `www.dg-sl.com/site/web_view/item.html?aid=1045&model=LT60-LM`
  (LY60 XY stage: `aid=781`; LZ60 Z stage: `aid=1012`; LZ60-2: `aid=837`).
- SELN 3D CAD catalog (CADENAS PARTcommunity):
  `seln.partcommunity.com/3d-cad-models/` → Manual stage → Cross roller stages → LT/LTP/LTK series
  (embedded viewer: `seln-embedded.partcommunity.com/3d-cad-models/...`).

## What the LT60-LM is made of (SELN catalog 2016)

| Layer | Sub-stage | Spec | Micrometer |
|---|---|---|---|
| XY (bottom) | **LY60-LM** (XY, "M" = thin type, 30 mm) | ±6.5 mm each, 49 N, 0.48 kg | 2× Ø13 (13 mm stroke), Left position |
| Z (middle) | **LZ60** (horizontal-lift wedge Z) | 10 mm travel, 35–45 mm thick, 29.4 N | 1× Ø13 |
| R (top) | **RS60-L** (rotation) | 360° coarse + ±5° fine (10′) | 1× Ø9.3 (6.5 mm stroke) |

Combined LT60-LM: Ø60 table, XY ±6.5 mm, Z 10 mm, R 360°+±5°, 29.4 N, 0.01 mm,
θ 10′, height **80–90 mm** (80 at modeled mid position), weight 0.91 kg.

## Micrometer ("knob") positions — what is and isn't relocatable

- Each micrometer is a standard SELN MT-series **clamp-in** head: it slides into a split
  clamp collar (pinch screw) machined into the sub-stage body. Loosen screw → slide out;
  replace/retighten. (Catalog lists lock-nut / clamp / set-screw fixing styles; this stage
  uses clamp collars.)
- **Position is a factory model variant, not spare holes on the same part.**
  - Configurator variables for LT60: `XLM` = XY Axis Micrometer Position `L`/`R`
    (images `ly-l.png` / `ly-r.png`); `XCM` = XY thickness `N`/`M` (thin)/`B` (ultra-thin);
    `ZCM` = Z guide `N`/`2`; `SCM` = θ accuracy.
  - LT60-L + `XLM=L` + `XCM=M` = **LT60-LM**; `XLM=R` + `XCM=M` = **LT60-RM**.
  - XY sub-stage models: **LY60-LM / LY60-RM / LY60-CM** (left / right / center).
  - Rotation sub-stage models: **RS60-L / RS60-R** (mirror-symmetric micrometer side).
  - **LZ60 Z stage has no micrometer-position option.** No left/right variant.
  - 4-axis combo only offered as **LT60-LM** and **LT60-RM** (no CM).
- Manufacturer CAD comparison L vs R:
  - R variant uses mirrored XY parts (`L60-RM_XG/ZG/SG`) and mirrored rotation stage
    (`RS60-R`), and rotates the XY sub-assembly 90°.
  - **Z micrometer: identical and same place in both** (always protrudes CAD +X).
  - **R fine micrometer flips side** between LM (+Z) and RM (−Z).
  - Each guide body has exactly one clamp bore; extra CAD "connection points"
    (`XG-4_QFC_1`, `XG_P3_QFC2`) lie on the same bore axis/depth, not alternate positions.
- ⇒ You cannot unscrew a micrometer and reinsert it on another side of the same hardware.
  To get another position you'd need the mirrored sub-stage variant (LY60-RM/CM, RS60-R,
  or an LT60-RM) or rotate a whole sub-stage (undocumented; bolt-pattern dependent).

## Real CAD (downloaded from SELN PARTcommunity)

Parts of LT60-LM (`cad_glb/L_*.glb`) and LT60-RM (`cad_glb/R_*.glb`), mm, Y-up in part files:
`LT60-xM_D` (dummy), `L60-LM_XG/ZG/SG` (XY stage), `LZ60_XG/SG` (Z stage),
`RS60-L_XG/SG` (rotation stage), `MT_WT_13_P_13` ×3 (Ø13 micrometer, 58.5 mm),
`MT_WT_6.5_Q_9.3` ×1 (Ø9.3 R fine micrometer, 36.7 mm), `LZ40_ZJ` (Z link).
Assembly structure + placement matrices: `cad_config/preview3d_L.json` / `preview3d_R.json`.

Knob layout in assembly CAD coords (table centre (0,0), Y up, mm):

| Micrometer | LT60-LM clamp | Points | Height | LT60-RM |
|---|---|---|---|---|
| XY #1 (on L60-LM_XG) | x −0.5, z +42 | +X (to x=58) | 11 | z −42, height 23, +X |
| XY #2 (on L60-LM_SG) | x −42, z −0.5 | +Z (to z=58) | 23 | x −42, z +0.5, height 11, +Z |
| Z (on LZ60_XG) | x +13, z +12 | +X (to x=71.5) | 41.5 | unchanged |
| R fine (on RS60-L_XG) | x −36, z +3 | +Z (to z=39.7) | 70.05 | z −3, points −Z |

Overall: LT60-LM x −51…+71.5, z −42…+58 (122.5 × 100 × 80 mm); LT60-RM z −58…+42.

> Note: differs slightly from the old supplied STL (height 86, etc.); this is the
> manufacturer's 2022 geometry (matches 2016 catalog: overall 122.5/123 × 100 × 80–90).

## Folder map

- `catalog/` — SELN 2016 catalog PDF pages: LZ (pp. 40–42), LV (43–44), RS (45–48),
  LD60-LM (51), LS/LSP (53–54), LT60-LM (55–56 = printed pp. 107–108), micrometer heads (97–98).
- `pages/` — PNG renders of the above pages, zoomed crops, contact sheets, 5kparts LT60 images.
- `ifeng_ly60/` — reseller (i-feng / Wideray) LY60-series page images: C/L/R micrometer
  position diagrams, variant table (LM/RM/CM 30 mm; LB/RB/CB 22 mm), install notes.
- `cad_glb/` — manufacturer's part GLBs (11 parts × L & R variants).
- `cad_config/` — preview3d JSON (L/R assembly structure + transforms), ly-l/ly-r images.
- `renders/` — z-buffered renders of the true LT60-LM / LT60-RM assemblies (iso/top/bottom/
  front/back/left/right), individual part renders, micrometer heads, marked QFC point renders.

## Key source URLs

- `https://www.dg-sl.com/site/web_view/item.html?aid=1045&model=LT60-LM`
- `https://image.5kparts.com/PDF/pdffile/10484/Split/Binder_SELN_2016（新）55~56.pdf` (LT60, pp. 107–108)
- `https://image.5kparts.com/PDF/pdffile/10484/Split/Binder_SELN_2016（新）45~48.pdf` (RS, pp. 87–88)
- `https://image.5kparts.com/PDF/pdffile/10484/Split/Binder_SELN_2016（新）40~42.pdf` (LZ, pp. 77–78)
- `https://image.5kparts.com/PDF/pdffile/10484/Split/Binder_SELN_2016（新）97~98.pdf` (micrometer heads, pp. 191–192)
- `https://seln.partcommunity.com/3d-cad-models/` (SELN CAD catalog)
- `https://i-feng.com.tw/product/showproduct.php?id=287` (LY60 series C/L/R & M/B)
- `https://aliexpress.ru/item/32848793970.html` (your listing: "XYZR60-LM / LT60-LM")
