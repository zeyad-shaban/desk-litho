---
name: fusion-core
description: Foundation for any Autodesk Fusion (formerly Fusion 360) task driven through Fusion's built-in local MCP server at http://127.0.0.1:27182/mcp (Streamable HTTP). Covers enabling the server in Preferences > General > API, the fusion_mcp_* tool surface, running Python scripts against adsk.core / adsk.fusion, opening cloud documents by lineage id, exporting STL/STEP, and reading back geometry to verify. Use first for any Fusion, Fusion 360, F3D, parametric CAD, STL/STEP export or tolerance-change request.
license: MIT
compatibility: Autodesk Fusion 2707.1.23 or newer with the built-in MCP Server enabled. Verified on Windows against Fusion 2707.1.23.
metadata:
  version: "1.0.0"
  source: hand-written for Autodesk's built-in Fusion MCP server
---

# Fusion Core (Autodesk Fusion 2707+)

Fusion is driven through **one** MCP server: Autodesk's built-in local MCP server, shipped in recent Fusion builds. The project's `opencode.json` registers it as the remote server `fusion` at `http://127.0.0.1:27182/mcp` (ships dormant in `skill-archive/`).

No add-in install is needed. The server exists inside Fusion and only listens while Fusion is open with the preference enabled.

## Session start

1. Check that Fusion is running and the port is listening: `netstat -ano | findstr :27182`.
2. If the port is not listening, enable it in Fusion: **Preferences > General > API > Fusion MCP Server (runs locally on this device)**, default port `27182`. It starts immediately; no add-in is installed.
   - If the dialog is not reachable and Fusion is closed, the same flag is stored machine-locally in `%APPDATA%\Autodesk\Neutron Platform\Options\NMachineSpecificOptions.xml` inside `<GeneralOptionGroup>` as `<MCPServerEnabled Value="1"/>` and `<MCPServerPort Value="27182"/>`. Edit only while Fusion is closed (Fusion rewrites the file on exit), back the file up first, then relaunch Fusion.
   - Do not put these keys in `NGlobalOptions.xml`; that file is cloud-synced and Fusion overwrites local edits.
3. Read the active document before changing anything. There may be no document open (`activeDocument` can be `None`).

## Tool surface

The tool list is dynamic; on 2707 it contains:

| Tool | Use for |
|---|---|
| `fusion_mcp_read` | `queryType`: `document` (search/open/recent), `projects`, `screenshot`, `apiDocumentation`, plus geometry queries (`bodies`, `faces`, `edges`, `modelParameters`, `feature`, `timeline`, ...). |
| `fusion_mcp_execute` | `featureType: "script"` runs Python/TypeScript in the live design. `featureType: "document"` does `open`, `close`, `save`. Other feature types are purchase / PowerPoint / image helpers, not CAD work. |
| `fusion_mcp_create` / `fusion_mcp_update` / `fusion_mcp_delete` | Structured feature edits. `update` supports `undo` / `redo`; prefer scripts for anything non-trivial. |
| `fusion_mcp_electronics_read` | Only for Electronics (PCB) documents. |

Tool results carry `message`, structured fields when present, and `success`. Check `success`; script failures come back as `success: false` with the traceback in `message`/`error` — read it before retrying.

## Documents

- Search cloud documents: `fusion_mcp_read` with `{"queryType":"document","operation":"search","name":"StageCoupler"}` returns `id` (a `urn:adsk.wipprod:dm.lineage:...`), project and folder.
- Open: `fusion_mcp_execute` with `{"featureType":"document","object":{"operation":"open","fileId":"<id>"}}`. It can take several seconds; set a long client timeout.
- Save: `{"featureType":"document","object":{"operation":"save"}}` — only save when the user asked for the design to be changed.
- Close only when asked; pass `userConfirmedSaveAndClose` / `userConfirmedCloseWithoutSave` only after confirming with the user.
- A cloud document may show a `Read-Only` banner briefly or if another copy is open. Trust the MCP `document.isReadOnly` value and script checks over the banner.

## Script contract (`featureType: "script"`)

```json
{
  "featureType": "script",
  "object": {
    "language": "python",
    "readOnly": true,
    "script": "import adsk.core, adsk.fusion\n\ndef run(_context: str):\n    app = adsk.core.Application.get()\n    print(app.activeDocument.name)\n"
  }
}
```

- Python entry point is `def run(_context: str):`. Use `print()` for output; stdout returned in `message`.
- For read-only inspection set `object.readOnly = true`. Fusion enforces it: any edit from a read-only script fails. Omit `readOnly` (or false) to modify.
- **Do not catch exceptions inside `run`** unless the catch is genuinely needed for optional introspection. An uncaught traceback return is how you see the failing line and API message.
- The script source is sent as a string. If you load a `.py` file on Windows PowerShell, read it as `utf-8-sig` — a BOM in the embedded string causes `invalid non-printable character U+FEFF`.
- Fusion API works in **centimetres** and radians internally. A sketch/parameter expression uses `"5.3 mm"`. Convert when printing: `value_cm * 10` = mm.
- Keep scripts small and single-purpose; one script to inspect, one to change, one to verify.
- `app.activeProduct` is the `Design` (cast with `adsk.fusion.Design.cast(app.activeProduct)`) when a Fusion design document is active. `Document` has no `.isReadOnly`; check `doc.isModified`.

## Reliable script recipes

### Inspect the design

```python
import adsk.core, adsk.fusion

def run(_context: str):
    app = adsk.core.Application.get()
    doc = app.activeDocument
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent
    print("doc:", doc.name, "modified:", doc.isModified, "units:", design.unitsManager.defaultLengthUnits)
    print("root:", root.name, "bodies:", root.bRepBodies.count,
          "occurrences:", root.occurrences.count, "sketches:", root.sketches.count)
    for i in range(root.bRepBodies.count):
        b = root.bRepBodies.item(i)
        print("body", b.name, "volume_cm3", round(b.volume, 5), "faces", b.faces.count)
        for j in range(b.faces.count):
            f = b.faces.item(j)
            g = f.geometry
            # objectType ends in ::Cylinder, ::Plane, ::Arc, ::Circle, ::NurbsCurve ...
            print(" face", j, g.objectType, "radius:", getattr(g, "radius", None))
    for i in range(design.timeline.count):
        it = design.timeline.item(i)
        ent = it.entity
        print("TL", i, it.name, ent.objectType if ent else None)
```

Useful API facts verified on 2707:

- Component bodies are `component.bRepBodies` (not `.bodies`); sketches are `.sketches`; occurrences are `root.occurrences` / `root.allOccurrences`.
- `design.allComponents`, `design.userParameters`, `design.allParameters` exist; `design.allOccurrences` does not.
- Sketch constraints are `sketch.geometricConstraints`; dimensions are `sketchDimensions.item(k).parameter` (`name`, `expression`, `value`).
- `Profile` has no `.area`; use `profile.areaProperties.area` (call `areaProperties` once and read `.area`).
- Geometry object types end in `Cylinder`, `Plane`, `Arc3D`, `Circle3D`, `Line3D`, `NurbsCurve3D` (not `CylinderGeometry`).
- `BRepBody.boundingBox` is in root coordinates in cm. Occurrence transforms: `occurrence.transform.translation`.
- A timeline feature's `.entity` is a `Feature` wrapper for a few feature kinds; cast to `ExtrudeFeature`, `MoveFaceFeature`, etc. if you need the concrete class.

### Change a parametric dimension

Model parameters are in `design.allParameters` (e.g. `d5`, `d7`, `d14` created by sketch dimensions).

```python
import adsk.core, adsk.fusion

def run(_context: str):
    design = adsk.fusion.Design.cast(adsk.core.Application.get().activeProduct)
    p = design.allParameters.itemByName("d5")
    p.expression = "5.3 mm"
    design.doEvents()  # or wait for Fusion to compute; timeline recomputes
    print("d5 ->", p.expression, p.value * 10, "mm")
```

After changing, ask the model to recompute and verify the final B-rep (radii, bbox, volume, timeline health). If a timeline item is unhealthy or geometry unexpectedly changes, undo with `fusion_mcp_update {"featureType":"undo"}` or set the old expression back.

### Export a single body (no reference components)

`createSTLExportOptions` accepts a `BRepBody` directly, so the exported STL contains only the part and no assembly references or NEMA/LT60 meshes.

```python
import adsk.core, adsk.fusion

def run(_context: str):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    body = design.rootComponent.bRepBodies.item(0)
    out = r"C:\Users\zeyad\Desktop\2_Projects\1Active\sitty_project\couplers\StageCoupler.stl"
    em = design.exportManager
    opts = em.createSTLExportOptions(body, out)
    opts.isBinary = True
    opts.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementCustom
    opts.surfaceDeviation = 0.001     # cm (10 microns)
    opts.normalDeviation = 0.1        # radians (~5.7 deg)
    opts.maximumEdgeLength = 0.1      # cm (1 mm)
    opts.aspectRatio = 10
    ok = em.execute(opts)
    print("exported", out, ok)
```

- `meshRefinement = MeshRefinementHigh` is a simpler preset; custom with ~0.01 mm surface deviation gives clean curved walls.
- Verify the STL on disk afterwards (size, triangle count, bbox in mm) and/or re-query the B-rep.
- STEP: `createSTEPExportOptions(filename, geometry)` accepts a **Component**, not a body. `rootComponent` includes reference occurrences, so for a single-body STEP copy the body into a fresh component/document or save an F3D copy first. Do not export the assembly by accident.

### Save the design

Only when intended: `fusion_mcp_execute {"featureType":"document","object":{"operation":"save"}}`. Wait for success. Do not save just to inspect or export unless asked.

## Gotchas

- Don't drive the Fusion GUI with synthetic clicks/keys for this workflow; the built-in MCP is the supported channel. (If GUI automation is ever unavoidable, `TypeText` on a Fusion canvas triggers single-letter modeling commands; use clipboard paste and verify with screenshots.)
- `fusion_mcp_execute` script calls are synchronous from the client's point of view; opening a large cloud doc or scanning tens of thousands of mesh vertices can exceed a 60 s timeout — give the client 180 s+ and avoid per-vertex loops over mesh-converted references.
- Reference meshes converted to B-rep can have 10k–20k faces. Never edit or export them as part of the coupler; work on `rootComponent.bRepBodies` only.
- Mention mm in final answers even though all API values are cm.
