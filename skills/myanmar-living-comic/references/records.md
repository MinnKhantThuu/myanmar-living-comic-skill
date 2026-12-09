# Private production records

The initializer creates `production.json`, an unchanged `source/book.epub`, and `source/paragraphs.json`. Extraction collapses XML whitespace but does not normalize Burmese code points or correct OCR. Stable chapter/paragraph IDs follow the EPUB spine. Nonlinear items stay recorded. Extraction warnings require inspection, especially image-only or SVG text. Read the source itself; extracted text is an aid, not a substitute for reviewing illustrations and reading order.

## Source and cast

`book.selectedParagraphIds` defines exact scope. `full-book` requires all extracted paragraphs. If a user explicitly excludes editorial material, record an accurate scope such as `full-story` with the exclusions and reason, rather than calling that source coverage complete without qualification. Preserve source checksum and edition. Complete the whole-book analysis before setting `analysis.wholeBookRead` to true. Acknowledge extraction warnings only after inspecting them.

Every character has an ID, `bookId`, `isNarrator`, speaking/silent/mentioned status, source evidence, aliases, relationships, source-backed age/gender, visual design, reference images and scene states. Exactly one character has `isNarrator: true`. Do not make every named person a speaking role. Each voiced character records:

```json
{
  "referenceWav": "media/characters/narrator-reference.wav",
  "referenceSha256": "actual SHA-256 of that WAV",
  "referenceMode": "x-vector",
  "transcriptFile": "media/characters/narrator-reference.txt",
  "transcriptSha256": "actual SHA-256 of that UTF-8 transcript",
  "provenance": "where this permitted recording came from",
  "permission": "the actual permission or synthetic-voice license basis"
}
```

The transcript is retained even when x-vector mode does not pass it to the runtime. `icl` mode does pass it. Reference recordings, transcripts and model files stay in the private project or user-configured local storage, never in the shared skill.

## Lines and exact coverage

A line can cover one or more adjacent source spans. Python Unicode offsets are used. The `text` field must equal their concatenation exactly; source coverage is checked for every selected character, including punctuation. Split long paragraphs into manageable units and preserve order.

```json
{
  "id": "L000001",
  "spans": [{"paragraphId": "P000001", "start": 0, "end": 18}],
  "text": "the exact substring at those source offsets",
  "displayText": "the same text with outer whitespace removed",
  "spokenText": "the same display text",
  "speakerId": "narrator",
  "kind": "narration",
  "panelId": "panel-0001",
  "textChanges": [],
  "pronunciationChanges": []
}
```

This is a field example; its prose and end offset are not a valid book line. Build actual offsets from `paragraphs.json`. Supported kinds are `narration`, `speech`, `thought`, `attribution` and `sfx`. Attribution remains performed and printed. The narration and attribution identity is the book narrator. A performed SFX unit preserves its printed source word while using a real sound file instead of Howard speech.

A display change, including removal of speech delimiters for a balloon, uses `textChanges` entries with `before`, `after`, `reviewed: true` and `evidence`. Apply them in order, once each. An OCR replacement needs evidence from the edition, not a guess. Speech-only changes use `pronunciationChanges` with `before`, `after`, `reviewed: true` and review notes. The helper checks declared transformations; it cannot decide whether an editorial correction is justified.

## Art, lettering and sound

Keep `pages` and `panels` with IDs, scene/line IDs, reading order, layout reason, character states, clean image paths/hashes, prompt/reference provenance and lettered output paths for both platforms. Each panel must have the full display text of its assigned lines in editable lettering records, with font identity, positions, bounds and review results. The timing helper only needs panel IDs; it does not prove these visual checks.

`events` connects a source action to its panel, printed sound, SFX asset/license, audio line or overlay and exact frame. `backgroundCues` records purpose, source/license, start/duration, source offset, gain, fades and ducking roles. An empty cue list is valid. Required attribution belongs to the actual asset license and cannot be silently dropped to simplify an ending.

## Audio, timing and delivery

`attach-audio` copies a PCM16 mono WAV into a content-addressed filename and records its checksum, samples, duration and an input fingerprint. Changes to speech, speaker, recorded voice configuration/reference bytes or TTS settings invalidate reuse. Record actual model/runtime hashes through the Howard helper. For manually produced audio, retain equivalent generation provenance before attaching it.

`plan` creates `timeline-plan.json` from measured WAV duration, adding the configured pause frames. It rounds the end upward; do not trim a syllable to fit. All lines assigned to one panel must be contiguous. Panels cover speech and gaps continuously. Revisit padding and listening pauses in the edit. Keep the manifest/plan aligned with any authorized editorial timing changes.

`timelines` records the actual project, two timeline IDs, tracks and item IDs. These IDs are never example placeholders presented as real state. `exports.youtube` and `exports.tiktok` each need a project-relative `path` and actual `renderId`. After adding export metadata, rerun `plan` so its manifest fingerprint is current, confirm the frame plan still matches the edit, then run `check-exports`.

Maintain per-chapter progress and a current revision, `currentStage`, `nextStep`, unresolved issues and review results. Reviews separate source, cast, artwork, lettering, pronunciation, synchronization, music/mix, export integrity and human acceptance. Use `not_checked`, `needs_fix`, `verified` and `accepted_by_user` accurately. Human acceptance points to an actual user response. Never promote one technical test into approval of the whole production.
