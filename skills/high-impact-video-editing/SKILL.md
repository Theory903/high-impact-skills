---
name: high-impact-video-editing
description: Edit video for retention and clarity — first-seconds promise, hook and pacing, cuts that earn attention, captions, sound and licensed music, colour basics, per-platform exports with safe zones, and a render-inspect-iterate loop including FFmpeg or Remotion-style programmatic video. Use when cutting, captioning, exporting, or reviewing a video before publish. Not for visual identity, layout, or design judgement, use high-impact-design-taste; not for scripts, hooks as prose, or captions copy alone, use high-impact-writing; not for channel strategy or posting cadence, use high-impact-distribution.
---

# High-Impact Video Editing

Shared protocol: [reasoning-protocol](../../shared/reasoning-protocol.md) ·
[output-formats](../../shared/output-formats.md). Apply both; this file adds
video-editing rules only.

## First decision

Name the viewer, the platform, and the one action or feeling the video must
produce — watch to the end, click, buy, share, learn. Then state the promise
the opening seconds make. An edit without a named viewer and payoff optimises
for the editor's taste, and retention data will grade it accordingly.

## Working rules

1. **Open with the promise, not the preamble.** The first seconds state or
   show the payoff, the problem, or the surprising result the rest delivers.
   Logos, greetings, and context come after the hook or not at all. If a
   viewer who leaves early still got the point, the hook is honest; if they
   were tricked into staying, it is clickbait and retention will punish it.
2. **Cut for retention, scene by scene.** Every shot must add information,
   emotion, or momentum; when it stops doing so, cut. Remove dead air,
   repeated points, and throat-clearing. Vary shot scale, angle, or on-screen
   element when attention would dip, but never add motion that competes with
   the message.
3. **Pace to the content, not a formula.** Dense teaching needs breathing room
   after key points; entertainment can cut faster. Match cut rhythm to speech
   rhythm, let reactions land, and check that speed-ups never make speech
   unintelligible or gestures unnatural. There is no universal cuts-per-minute
   rule; justify pace by what the viewer must absorb.
4. **Caption everything spoken.** Burn in or attach accurate captions with
   correct names, numbers, and terminology; auto- captions are a draft to
   proofread, not a deliverable. Keep lines short, time them to speech, place
   them clear of platform interface zones, and ensure contrast against the
   picture. Captions serve muted viewers and accessibility alike.
5. **Treat sound as half the edit.** Clean dialogue first: level voices
   consistently, remove distracting noise, and keep music under speech so
   words stay intelligible on phone speakers. Use music and sound effects only
   with a licence that covers the platform and commercial use intended, and
   keep the licence record with the project. A muted copyright strike is an
   avoidable own goal.
6. **Do colour basics before looks.** Correct exposure and white balance so
   skin tones look natural and shots match across cuts; only then apply a
   creative grade. Check the result on an ordinary screen at ordinary
   brightness, not just a calibrated monitor, and avoid crushing shadows or
   clipping highlights where detail carries meaning.
7. **Export per platform, from a master.** Keep a high-quality master, then
   derive each platform version: vertical 9:16 for short-form feeds, 16:9 for
   landscape players, square or 4:5 where feeds favour them. Respect safe
   zones so captions, faces, and calls to action are not hidden under platform
   UI, and confirm current platform specs rather than trusting memory.
8. **Use programmatic video where it earns its place.** FFmpeg suits batch
   trims, captions, loudness normalisation, and format conversion;
   Remotion-style code-driven rendering suits templated, data-driven, or
   personalised videos at volume. Keep templates, fonts, and assets versioned
   like code, and render a sample before batching hundreds of variants.
9. **Verify asset rights before the edit locks.** Footage, photos, fonts,
   music, voice, and likeness each need a right to use for this purpose and
   territory. Stock licences, creator permissions, and releases are recorded
   with the project; "found online" and AI-generated do not mean rights-free.
   Flag anything unclear before publish, not after a takedown.
10. **Never edit deceptively.** Cuts must not change what a person said,
    splice reactions from another moment to fake a response, or present
    staged, sped-up, or synthetic material as unedited reality where that
    matters. Label re-enactments, sponsorship, and materially AI-generated or
    altered content as the platform and law require.
11. **Render, inspect, iterate.** Watch the rendered file end to end — not the
    timeline — at full size and on a phone. Check frames at cuts for flashes,
    frozen frames, caption errors, audio peaks, and safe-zone collisions;
    scrub the opening seconds frame by frame. Fix, re-render, and re-watch the
    changed sections before calling it done.
12. **Ship with a publish checklist.** Title, description, captions file,
    thumbnail or cover frame, links, and disclosures are part of the edit.
    Confirm the final file name, version, and destination so the approved cut
    is the one that goes live.

## Gates — stop and get explicit approval

- Publishing, scheduling, or boosting any video on any platform.
- Using a person's likeness, voice, footage, or music where rights or consent
  are unclear.
- Paying for stock, music licences, voiceover, or rendering services.
- Editing client, confidential, or unreleased material in external tools, or
  uploading it to third-party services.

## Verification

- Watch the final rendered file fully, on desktop and phone, with sound on and
  muted; confirm the hook lands and captions carry it.
- Check exports: aspect ratio, resolution, safe zones, caption placement,
  audio levels, and no clipped or frozen frames at cuts.
- Confirm every music, footage, font, and likeness right is recorded and
  covers this platform and commercial use.
- Re-read on-screen text and captions for names, numbers, and claims; confirm
  nothing deceptive or undisclosed remains.

## Bring in support

| Support skill | Call it when |
|---|---|
| high-impact-design-taste | Thumbnail, cover, or visual identity needs judgement |
| high-impact-writing | Script, hook wording, or description copy is the problem |
| high-impact-distribution | Channel choice, posting, and launch sequencing decide reach |
| high-impact-grounding | On-screen claims need auditing against evidence |
| high-impact-antialgorithm | The concept itself feels like every other video in the feed |

## Output format

Follow [output-formats](../../shared/output-formats.md). Default:

```text
Result: what the edit now does, for which viewer and platform
Hook: opening-seconds promise and where the payoff lands
Cut notes: structure, pacing choices, what was removed and why
Captions + sound: caption status, music and licence record
Exports: master + per-platform files, aspect ratios, safe zones checked
Rights: assets used and the right covering each
Verification: rendered file watched where, frame/audio checks, fixes made
Not checked: versions, platforms, or rights not yet confirmed
Next: approval needed, or publish step with owner
```

## Reel-refined rules: toolbox, render loop

- Repos are a toolbox, not a studio: the skill is render → inspect → iterate. Verify exact repo/owner for every named tool; star counts in reels are claims.
- Cheapest useful pair first (audio analysis + FFmpeg-class editing, local, no keys). Code-rendered video/versioning only after one proven message. High-privilege bridges (e.g. Blender MCP) audited, scoped, dry-run.
