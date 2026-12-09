# Verification and recovery

## What each check establishes

| Check | Evidence it can establish | Evidence it cannot establish |
| --- | --- | --- |
| EPUB checksum and extraction | Edition byte identity and recorded text extraction | Complete reading or correct image/SVG transcription |
| `check-script` | Ordered exact source spans, coverage, declared text changes, one narrator ID and book ownership | Correct speaker interpretation or a justified OCR correction |
| `attach-audio` | Nonempty PCM16 mono samples, checksum, duration and input identity | Natural Burmese, emotional delivery or the right sound source |
| `plan` | Complete measured audio, input fingerprints, contiguous panel groups and rounded frame timings | Good pacing, correct art or actual editor state |
| `check-exports` | Both downloaded H.264/AAC files, dimensions, fps, frame count, duration and checksums | Correct exported pictures, source-word presence, a good mix or human acceptance |
| Composed-viewer and exported-frame inspection | Actually observed framing, continuity and text at inspected frames | An uninspected frame or a performed listening review |
| Listening and user review | The pronunciation/acting/mix actually heard and judged by that reviewer | Acceptance of another revision or an entire book when only a sample was heard |

Keep each report attached to its revision and exact input/output hashes. Record the current stage, open issues and next step. Missing review remains `not_checked`. Distinguish the executing agent's review from `accepted_by_user`.

## Before final delivery

Check all agreed chapters and source spans, cast consistency, every display unit, page order and actual U Moe identity. Inspect the full comic contact sheet, then enlarged pages/details where needed. Verify reading order, ownership of balloons, clear actions, no clipped Myanmar marks and legibility on both video canvases.

Measure every WAV. Check source-line presence and timing in the final audio independently of the timeline view. A waveform match can demonstrate that a source take is present; it cannot establish pronunciation. Inspect background cue entrances/exits, silence outside cues and busy speech/SFX overlaps. Listen when the available tools support actual audio review, and state any limitation plainly.

After final metadata changes, rerun the frame plan and confirm it still agrees with the editor. Check both downloaded exports. Inspect the actual opening, all panel transitions, speaker changes and final frame. Confirm that both formats preserve the same whole-book performance/mix, with no truncated ending or surprise end card. Deliver files while retaining human acceptance as a separate state.

## Common failures

- **Incomplete paragraph or duplicate offset:** return to the source ledger. Split/merge spans accurately; do not silence the check or replace the missing narration with a summary.
- **Wrong narrator or voice age/gender:** correct the identity/reference record and regenerate that identity's affected lines. A new seed alone is insufficient.
- **Missing action sound:** add the actual action panel and permitted effect; keep the narrator attribution and original printed sound coverage.
- **Repeated rectangular pages:** re-thumbnail scene architecture and text budgets before regenerating final art. Rotating borders does not fix the narrative rhythm.
- **Unreadable Myanmar or a substitute font:** verify font resolution and the shaping engine. Preserve editable text and regenerate the affected lettered outputs.
- **Howard timeout/repetition/missing ending:** inspect the saved log and actual take, split at a complete sentence boundary, preserve prior takes and retry the affected unit. Never solve it by dropping source words.
- **Stale audio fingerprint:** speech, speaker, reference bytes or settings changed. Regenerate or explicitly re-establish provenance for that take; do not manually copy an old input hash.
- **Plan fingerprint changed after export metadata:** rerun the plan after adding IDs/paths, confirm the same frame timings as the edit, then rerun file checks. A changed performance still needs a new edit/export.
- **Music masks words or a significant effect:** adjust only those cue placements/levels/fades, preserve quiet elsewhere, then export and check both versions again.
- **Export job complete but no file:** follow the connector's delivery result and download/verify the actual file. Do not call a render ID a downloadable video.
- **Missing media service or upload permission:** report that specific missing capability. Do not fabricate a result or bypass the host's upload boundary.

## Regression scope of this package

Repository tests use an original tiny EPUB and synthetic WAV/media fixtures. They exercise extraction, omitted/duplicated text, narrator/book ownership, stale audio, timing, safe paths and export checks. A controlled fake CLI tests Howard helper invocation/reuse. These tests do not synthesize a whole public novel or prove cross-platform image/lettering quality. See the release validation notes for checks actually run. Real books still need their own source, media, listening and visual checks.
