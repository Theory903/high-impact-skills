---
name: high-impact-3d-modeling
description: Blender-first 3D asset production end to end — brief and reference, blockout and topology, UVs, PBR materials, lighting, Cycles/Eevee render, and glTF/GLB web or realtime delivery with performance budgets, licence checks, and a render-inspect-fix loop. Use when modelling, texturing, lighting, rendering, optimising, exporting, or reviewing a 3D model, product visual, scene, or web 3D asset. Not for editing a video timeline, captions, or exports, use high-impact-video-editing; not for visual identity or whether the look is distinctive, use high-impact-design-taste; not for building the web page or app that embeds the asset, use high-impact-frontend; not for campaign, channel, or copy decisions, use high-impact-marketing, high-impact-distribution, or high-impact-writing.
---

# High-Impact 3D Modeling

Shared: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md) ·
[anti-rework](../../shared/anti-rework.md) (standing gate) · approval gates:
[fast-cheap-routing](../../shared/fast-cheap-routing.md). Neighbours:
[video-editing](../high-impact-video-editing/SKILL.md) ·
[design-taste](../high-impact-design-taste/SKILL.md) ·
[frontend](../high-impact-frontend/SKILL.md) ·
[marketing](../high-impact-marketing/SKILL.md) ·
[writing](../high-impact-writing/SKILL.md).

## First decision

Name the delivery before modelling: still render, turntable/video frame,
realtime scene, or web asset — plus viewer, device, viewing distance, and
the one thing the asset must prove (shape, material, scale, function, mood).
A hero render and a phone-loaded GLB are different products sharing a
silhouette. State format, budget, and acceptance view first; detail nobody
can see at delivery size is cost, and detail the budget cannot carry is
rework scheduled in advance.

## Working rules

### 1. Brief, reference, and toolchain

- Capture: subject and variants, real-world dimensions/scale, reference
  images with rights status, must-match features, camera angles, delivery
  format/resolution, deadline, and who approves. Unknown scale or angle
  means a blockout for approval before detail.
- Blender-first by default: modelling, UV, shader nodes, lighting, Cycles
  for path-traced stills, Eevee for fast realtime-style preview/final where
  its approximations pass inspection. Name the Blender version in the
  project record; add-ons and external generators are adopted only with
  licence, version, and export behaviour checked — a tool that cannot
  round-trip to the delivery format is a detour, not a pipeline.
- Keep one editable master (`.blend` plus linked textures) and derive every
  export from it. Never edit the exported GLB/render as the source.

### 2. Model for the silhouette, then the surface

- Block out primary forms and proportions first; approve silhouette from
  the delivery cameras before bevels, bolts, or sculpt detail. Most
  "needs more detail" notes are proportion errors wearing detail.
- Topology follows deformation and shading: quad-dominant, clean edge flow
  where it bends or subdivides; triangles/ngons only where they shade and
  export cleanly. Hard-surface: bevels and weighted/split normals carry the
  highlight — razor CG edges read fake. Organic: sculpt, then retopologise
  to the budget; the sculpt is reference, not delivery mesh, unless the
  budget says otherwise.
- Non-destructive until export: modifiers, instances, and collections stay
  live in the master; apply/bake only into the export copy. Name objects,
  materials, and collections as the next person (or viewer developer) must
  find them.
- Check as you go: normals direction, non-manifold/loose geometry,
  duplicated vertices, unapplied scale/rotation, origin/pivot placement,
  and real-world units. These five cause most "looks wrong in the viewer"
  bugs and none of them is a rendering problem.

### 3. UVs and PBR materials

- UV is a budget decision: seams where the eye or a natural break hides
  them, texel density matched across parts seen together, islands packed
  with margin for mip bleeding. Verify with a checker texture at delivery
  distance — stretching and density jumps are visible there, not in the
  UV editor.
- Materials in Principled BSDF / metallic-roughness terms even when the
  final is a still: base colour, metallic (0 or 1 for almost everything;
  in-between is usually dirt/transition, not a material), roughness as the
  main realism dial, normal map for detail below geometry budget, AO baked
  or multiplied with care. Colour maps are sRGB; data maps (roughness,
  metallic, normal, AO) are Non-Color — swapping them is the classic
  washed-out/plastic look.
- Reference real material values and photographs before inventing sliders;
  pure black/white base colours and roughness 0 are claims that need a
  reason. Procedural node graphs that must export get baked to textures —
  the exporter carries recognised Principled inputs, not your node art.
- Wear, dust, and imperfection are placed where use would put them (edges,
  contact points, gravity), not noise sprinkled evenly. Even noise reads
  as a filter; placed wear reads as history.

### 4. Lighting and render

- Light in order: key (direction/shadow), fill (shadow density), rim/kicker
  (separation), environment/HDRI (reflections and base ambience). One
  motivated source beats five decorative ones. Check the clay/grey render
  first — if form does not read untextured, materials will not save it.
- Cycles for final stills where indirect light, glass, and soft shadow
  quality decide; Eevee where speed/iteration or realtime-matching decides.
  State which, with samples/denoising and colour management (view transform)
  recorded — an unrecorded look cannot be reproduced or matched later.
- Camera is part of the asset: focal length, height, and framing change
  perceived proportions more than most modelling edits. Lock approved
  cameras; render test frames at final aspect before a long render.
- Compositing fixes exposure, background, and cleanup; it does not fix
  topology, UV, or lighting-direction errors. Fix at the earliest stage
  that owns the fault.

### 5. glTF/web and realtime delivery

- Deliver glTF 2.0 / GLB for web and realtime unless the target demands
  otherwise; it is a runtime delivery format, not an archive — the master
  stays in Blender. Export only what the viewer supports: confirm
  extension support (compression, transmission, clearcoat, lights,
  animation) against the actual viewer/engine, live, before relying on it.
  Blender area lights and world lighting do not become glTF lights; the
  web scene needs its own environment/lighting plan, agreed with frontend.
- Agree a performance budget before optimising, as starting points tuned
  per device/network/audience, never as universal law: e.g. web hero asset
  total download, triangle count, draw calls/material count, texture
  memory and largest texture, and load/interaction time on a mid-range
  phone. Optimise in order of measured cost: texture size/format and
  compression, geometry decimation/LOD where silhouette survives, material
  and object merging for draw calls, then geometry compression.
- Optimisation is verified in the target viewer, not in Blender: scale,
  pivot, normals, transparency sorting, animation clips, and material
  response under the viewer's environment. A model that only looks right
  in the authoring tool is not delivered.
- Provide fallbacks the page can use: poster image, reduced/LOD variant,
  and a no-WebGL/static state agreed with high-impact-frontend. The asset
  must not block the page's main action.

### 6. Render-inspect-fix loop

- Loop at every stage gate: blockout render → inspect vs reference →
  fix proportions; clay render → form/light; checker render → UV;
  material render under neutral HDRI → PBR values; delivery-viewer
  screenshot → budget/export. Change one class of thing per pass so the
  fix that worked is identifiable.
- Inspect the rendered/exported artefact at delivery size, on a second
  screen/phone where relevant, from every approved angle plus one
  unflattering angle. Timeline/viewport approval is not evidence.
- Keep a short defect list with stage owner (model/UV/material/light/
  export) and close it by re-render, not by opinion.

### 7. Asset licence and provenance checks

- Every non-original input is recorded before use: model, texture, HDRI,
  font, reference, add-on, AI-generated element — source, licence name and
  version, commercial use, modification, redistribution of the asset
  itself, attribution/share-alike/non-commercial/no-derivatives terms.
  "Free download" and "found online" are not licences; unclear means do
  not ship it.
- Copyright licence does not clear trademark, likeness, design rights, or
  client confidentiality. A CC0 chair can still carry a protected logo; a
  licensed model can still depict a real person without a release.
- Client/unreleased geometry, scans, and references are not uploaded to
  external generators, viewers, or render services without approval of
  the exact service and data.

### Failure modes

- Detailing before silhouette/scale/camera approval; every later proportion
  fix destroys finished work.
- Sculpt-density mesh and 4K-everything textures shipped to a phone;
  budget discovered at integration, by frontend, in public.
- Node-graph materials, area lights, and world lighting assumed to export;
  GLB arrives grey, unlit, or missing the effect the client approved.
- Data maps left in sRGB, metallic mid-values, pure-black albedo — the
  plastic/CG look blamed on the renderer.
- Unlicensed marketplace/HDRI/AI asset inside a commercial deliverable;
  provenance reconstructed after the takedown, not before.

## Worked example (hypothetical)

Input: "3D model of our bottle for the landing page, users can rotate it."
Decision path: delivery is a web GLB, not a render — agree starting budget
with frontend (download size, triangles, texture cap, mid-range phone load),
block out true proportions from measured dimensions, approve silhouette at
page framing, UV with label area at highest texel density, Principled
materials baked for export, neutral-HDRI material check, export GLB,
inspect in the actual page viewer (scale, pivot, label legibility,
transparency), optimise textures first if over budget, ship poster
fallback. Bad version: sculpt a 2M-triangle Cycles hero, export whatever
comes out, discover the 40 MB file and grey plastic on launch day. Output
shape: delivery/budget table, stage renders, licence record, viewer
verification, not-checked list.

## Gates

- Approval before: detail pass after blockout, buying/licensing assets or
  render services, uploading client material to external tools, publishing
  or handing off an asset whose licence record has gaps.
- No delivery without stated format, budget, approved camera/view, and
  target-viewer (or final-render) inspection.
- No claim of photorealism, accuracy, or performance from viewport
  screenshots or unmeasured budgets.

## Verification

- Silhouette/proportions vs reference at approved cameras; clay, checker,
  and neutral-HDRI passes recorded; normals/manifold/scale/pivot checked.
- Final artefact inspected at delivery size/device/viewer; budget numbers
  measured (file size, triangles, draw calls, texture memory), not estimated.
- Licence record complete for every external input; export settings,
  Blender/tool versions, and master location recorded for reproduction.

## Bring in support

| Support skill | Call it when |
|---|---|
| [high-impact-design-taste](../high-impact-design-taste/SKILL.md) | Whether the look is distinctive/trustworthy is the open question |
| [high-impact-frontend](../high-impact-frontend/SKILL.md) | Page/app integration, viewer code, loading and fallback behaviour |
| [high-impact-video-editing](../high-impact-video-editing/SKILL.md) | The render becomes a cut, captioned, platform-exported video |
| [high-impact-marketing](../high-impact-marketing/SKILL.md) | The asset serves a campaign claim/offer that must be evidenced |
| [high-impact-writing](../high-impact-writing/SKILL.md) | Labels, annotations, or accompanying copy carry the meaning |

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md): the delivered
artefact measured in its target viewer/render > official docs below >
tutorials/creator claims; version-specific behaviour is re-verified live.
Official: Blender Manual (docs.blender.org) — modelling, UV, Principled
BSDF (OpenPBR-based), Cycles/Eevee, and the glTF 2.0 importer/exporter page
(supported features, metal/rough PBR channels, punctual lights only);
Khronos glTF 2.0 Specification — runtime delivery format, metallic-roughness
material model, extensions; Creative Commons licence deeds (CC0, CC BY,
BY-SA, NC, ND terms) for asset provenance. Papers/books: Brent Burley,
"Physically-Based Shading at Disney", SIGGRAPH 2012 course notes — the
principled model behind Principled BSDF parameters; Matt Pharr, Wenzel
Jakob & Greg Humphreys, *Physically Based Rendering: From Theory to
Implementation*, 4th ed. (MIT Press, 2023) — why light/materials behave as
they do; Tomas Akenine-Möller et al., *Real-Time Rendering*, 4th ed.
(CRC Press, 2018) — realtime pipeline, shading, and optimisation costs.
Cite the source actually used; budgets above are starting points to tune,
not findings from these sources.

## Top 1% vs average

Average models detail-first, lights by adding lamps until bright, and
exports whatever Blender produces; top 1% locks delivery, budget, and
camera first, proves silhouette in clay and UV in checker, and verifies in
the target viewer. Average chases photorealism with samples and texture
size; top 1% spends on proportion, roughness variation, placed wear, and
one motivated light. Average treats licences as paperwork after delivery;
top 1% records provenance before the asset enters the scene, because
replacing a hero asset post-launch costs more than checking it.

## Output format

Delivery, viewer/device, and budget first. Then stage evidence (blockout/
clay/checker/material/viewer), model/UV/material/light decisions, measured
budget table (file, triangles, draw calls, textures), licence record,
export settings and master location, defects fixed and remaining, gates
pending, not-checked list, next step with owner.
