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

## Retention-curve diagnosis

When analytics exist, diagnose from the curve before re-cutting on taste:

1. **Get the right curve, segmented.** Audience-retention (% still watching
   by timestamp) for this video, split by traffic source and new vs
   returning viewers where the platform allows; note views per segment. A
   dip is only real if it exceeds sampling noise — as a starting point,
   treat shape-reading on under ~1,000 views in a segment as anecdote, and
   compare drops against roughly √(p(1−p)/n) noise before acting.
2. **Align curve to cut.** Lay timestamps over the script/shots/captions:
   what is on screen and being said at each drop, plateau and bump.
3. **Read the shape:**
   - Steep cliff in the first seconds → hook/promise or thumbnail/title
     mismatch: viewers arrived expecting something else, or the payoff was
     not stated. Fix the opening promise and packaging match, not pacing.
   - Steady gradual slope → pacing/density: information rate too low or
     too dense to absorb. Tighten dead air or add breathing room after key
     points, per content.
   - Sharp step down at one timestamp → that segment: jargon, repeated
     point, dead air, delayed payoff, or an ad-like call to action. Cut,
     move or re-shoot that segment specifically.
   - Bump (retention rises / rewatch spike) → payoff viewers replay, or
     confusion they rewind to re-hear; check captions/clarity at that
     second before celebrating.
   - Cliff then flat → a core audience is satisfied and the rest were
     never the audience: audience/targeting mismatch, not an edit defect.
     Judge against the intended viewer's curve, not the blended one.
   - Drop just before the end/call to action → payoff already delivered;
     move the ask earlier or shorten the tail.
4. **Change one thing, re-measure like-for-like.** Same traffic source and
   comparable window; completion and the target action, not views alone.
   Do not chase noise between uploads with different audiences.

## Numeric starting specs (starting points — verify live per platform)

Labelled starting points to verify against current official platform
specs before export (specs are volatile; the platform help page at export
time wins):

| Spec | Starting point |
|---|---|
| Loudness | ~−14 LUFS integrated, true peak ≤ −1 dBTP (common online-normalisation target; platforms do not all publish theirs — verify live) |
| Captions | ≤42 characters/line landscape, ≤2 lines, ≤20 characters/second adult content (≤17 for children/complex material), each caption ≥~0.83 s; vertical lines shorter (~25 characters starting point) |
| Export (landscape) | 1920×1080 MP4, H.264, AAC 48 kHz; ~8 Mb/s at 24–30 fps, ~12 Mb/s at 48–60 fps (YouTube recommended upload bitrates — verify live) |
| Export (vertical) | 1080×1920 (9:16) from the master, captions/faces/CTA inside current safe zones (verify live) |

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

## Worked example (hypothetical)

Input: ninety-second product demo, viewers drop in the first ten seconds. Decision: read the retention curve segmented by traffic source first — a first-seconds cliff says hook/packaging mismatch, so open with the payoff promise instead of logo preamble; then cut scenes that add no information, caption everything, clean dialogue first, and export per platform from one master with safe zones checked. Re-measure the same segment like-for-like after the re-cut. Bad: add transitions and louder music. Output shape: result for viewer and platform, hook and payoff placement, cut notes, captions and sound, exports, rights record, verification, not-checked list.

## Source map (verify live, cite in output)

Follow [source-of-truth](../../shared/source-of-truth.md): this channel's own
retention/completion data > craft sources below > creator benchmarks. Official:
platform help for current upload/safe-zone specs (YouTube Help, Meta Business
Help — volatile, re-verify per export), FFmpeg and Remotion documentation for
programmatic rendering, W3C WCAG caption guidance and the WebVTT specification
for timed text. Books: Walter Murch, *In the Blink of an Eye* (2nd ed., 2001)
— emotion/story outrank continuity in a cut; Karen Pearlman, *Cutting Rhythms*
(2009; 3rd ed. 2025) — rhythm/timing as teachable craft, not gut feel; Ken
Dancyger, *The Technique of Film and Video Editing* (first published 1993,
editioned) — picture/sound editing principles. No canonical retention paper is
claimed: retention numbers come from the account's own analytics or are
labelled unproven.

## Top 1% vs average

Average adds transitions, music and captions last and exports one file
everywhere; top 1% cuts to the opening promise, fixes dialogue/captions/safe
zones before looks, and ships a versioned master plus per-platform derivatives
with a rights ledger. Average judges the timeline; top 1% judges the rendered
file on a phone, muted, and reads the retention curve by timestamp to find the
exact second the promise broke.

## Staff-level review — failure modes

- [ ] Hook promises what the payoff never delivers (clickbait dip), or payoff
  arrives after the measured drop-off point.
- [ ] Caption errors in names/numbers/claims; captions hidden under platform
  UI; dialogue unintelligible on phone speakers under music.
- [ ] Stale export spec from memory; wrong aspect/safe zone; frozen/flash
  frames at cuts; loudness inconsistent across versions.
- [ ] Rights gap: music/footage/font/likeness licence does not cover this
  platform, territory or commercial use; AI/synthetic material undisclosed.
- [ ] Deceptive splice: reaction or quote moved to fake meaning. Any hit =
  fix and re-render before publish approval, not a note for next time.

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
- **Data-story explainer format (reel 43).** Counterintuitive number first, incumbent-substitute contrast (the habit already doing the job), adaptation arc, reversal punchline. Every on-screen number verified against primary reporting before render, stating whose number it is; a wrong headline stat kills the format's credibility.
- **Reference-frame continuity for AI extension (reel 44).** To extend or bookend an existing clip with image-to-video generation, feed the clip's actual first/last frames as references for the generated opening/closing scenes; continuity comes from shared frames, not from prompt adjectives. Credit/licence-check the source clip before commercial use.
- **Bidirectional-playback constraints.** If the film will be scrubbed forward and reverse (scroll sites, interactive players), prompt and shoot for it: one continuous shot, no cuts, no camera shake, no flicker — every cut or shake reads twice as broken in reverse. Check the render scrubbed both ways before lock.
