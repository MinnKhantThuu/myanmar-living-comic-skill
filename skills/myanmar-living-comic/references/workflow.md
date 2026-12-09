# From EPUB to finished book and videos

Keep one private production directory per edition. The agent runs these stages, records progress and continues through the user's requested scope. Start/resume commands run from the installed skill directory. Example paths below are replaced with the user's actual paths.

## 1. Establish the job

Identify the source EPUB, edition, author, full-book/pilot scope, requested style, font, voice references, media tools and generation budget. Use supplied context and connected project assets before asking for missing information. A new setup needs the checks in `setup.md`; reusing a working environment does not require repeating account setup.

Create the private project:

```sh
python3 scripts/project.py init --epub '/path/to/book.epub' --output '/path/to/private/book-run' --book-id my-book
```

Retain the unchanged EPUB and review the extraction warnings. DRM, malformed XHTML and image-only text need a real source fix or transcription. Do not bypass an access restriction or claim full text extraction from a checksum alone.

## 2. Read and analyze the whole work

Read every chapter, including relevant framing and nested stories, before deciding the cast. Codex/the executing agent makes the literary analysis. Record paragraph-backed aliases, relationships, speaker attribution, narrator identity, timeline, settings and major physical changes. Separate speaking characters, visible silent characters, offstage mentions and hypothetical figures. Resolve ambiguous pronouns or keep them explicitly unresolved with evidence.

Record the edition and hash, the book's complete chapter list, selected source range and adaptation mode. A full-book request covers every agreed chapter through the ending. Do not silently switch to a short excerpt when the source is long. Plan chapter batches while keeping one whole-book cast bible.

## 3. Build the book's character map

Create fresh character IDs within this book. Record source facts separately from invented appearance. Produce coherent visual references with front/three-quarter/profile views, relative height, clothes, palette, signature features and expressions. Keep consistent references across this book; another book gets its own designs.

Choose one narrator identity matching the text's age and gender. A first-person narrator keeps that identity in narration, dialogue and thoughts. Set fixed, distinct references for other speaking characters. Nested retellings and speaking identities in another body require explicit attribution. Record reference provenance and voice permission, then test a short actual Howard line for each selected voice before bulk synthesis.

## 4. Write the complete performance and lettering ledger

Map every selected character of the source to ordered line spans. Preserve narration, dialogue, thought, attribution and significant printed sounds. Keep `text`, `displayText` and `spokenText` separate. A correction must leave the raw source intact and carry evidence. Review speech-only pronunciation changes separately.

Split long speeches into complete, manageable sentence units. A single line can cover adjacent source fragments where that preserves attribution. Keep line IDs stable through regeneration. Follow `records.md` and verify each chapter while scripting:

```sh
python3 scripts/project.py check-script --project '/path/to/private/book-run' --chapter C0001
```

Once all chapters are scripted, run the command without `--chapter`. Whole-scope validation must pass before final assembly and delivery. Helper coverage proves exact spans and declared transformations, not correct literary attribution or justified OCR edits.

## 5. Map actions and sounds before drawing

For each scene list actor, action, reaction, audible event, thought and consequence. Connect each event to its source span. A meow needs a visible mouth-open action, printed sound and actual cat audio; a narrator saying the word does not perform it. A fixed gaze and the animal's changed state are separate beats. Apply the same reasoning to footsteps, knocks, laughter and other events actually present in this story.

Distinguish sounds replacing a printed source sound from supporting overlays. Preserve attribution phrases around the sound without repeating the same effect twice. Do not invent extra action or sound merely to fill a template.

## 6. Thumbnail pages and allocate all text

Read `visuals.md`. Choose panel/page architecture from the scene's narrative jobs and text volume. Use a mix of establishing shots, faces, meaningful details and consequences. Compare whole-page silhouettes across the chapter before spending on final art. Vary architecture when pacing calls for it; a repeated equal-grid storyboard is a planning aid.

Reserve room for every display unit. Keep reading order, balloon ownership and essential acting clear. Add a panel/page when text needs it. Preserve the full selected wording instead of compressing narration to fit a page count. An initial scene preview can reveal a bad direction early, but continue the full requested scope once that issue is resolved.

## 7. Generate clean art and maintain continuity

Use actual character reference images on every relevant generation request. Record tool/provider, request provenance, reference hashes, panel state and output checksum. Inspect returned pixels for face identity, costume, proportions, hands, eyelines, props, location and action. Regenerate only the affected scene when possible, then recheck neighboring continuity.

Keep clean art separate from lettering. A local failed generation log or a prompt alone is not an image deliverable. If image generation is unavailable, identify that capability gap and continue independent source work rather than claiming the comic exists.

## 8. Letter and finish the comic book

Use the requested real U Moe font and a verified Myanmar-capable shaping renderer. Typeset the exact full display text from the ledger in editable captions, organic speech balloons, thoughts and SFX lettering. Check marks, line breaks, padding, tail ownership and legibility. Keep the editing source and font provenance; do not bundle the font into the shared skill.

Inspect finished pages and video-size crops. Export a readable PDF or the requested book format from the same canonical records. Verify page order, beginning, chapter transitions, final page and all text coverage. A collection of clean unlettered images is unfinished.

## 9. Generate and review Howard performances

Follow `howard.md`. Run the full script check, then generate approved voice identities through short units. Keep clean original takes and actual model/reference/runtime hashes. Record measured WAV samples and duration, and preserve every ending. A changed seed does not replace a consistent reference.

For a troublesome sentence, inspect the take/log, correct a reviewed pronunciation field or split at real boundaries, then regenerate that unit. Do not shorten the spoken text to fit an estimated video duration. Record actual listening evidence for pronunciation, emotional delivery, names, amounts, omissions and repetitions. When listening is unavailable, say so and retain that review as pending.

## 10. Acquire and align story effects

Use permitted source effects or original recordings matching each story event. Retain license/provenance and any attribution requirement. Keep the sound source visible at its action beat. Attach complete PCM16 mono WAVs to source SFX units; supporting overlays stay separately documented. Preserve the original take when adjusting gain or silence.

## 11. Derive timing and assemble editable tracks

Create the frame plan from measured complete audio:

```sh
python3 scripts/project.py plan --project '/path/to/private/book-run'
```

Import original panel images and individual voice/SFX files through the current ChatCut connector. Follow `chatcut.md` and the host's live capability skills. Keep voice identities, story effects, music and ambience on separate editable tracks. Pad to frame boundaries rather than cutting syllables. Show the related panel from its first associated line through the last line and intended pause; maintain continuous visuals.

For a full book, process chapter batches without resetting character identities or losing the whole-book order. Save actual asset/track/item IDs and chapter offsets. The final timelines must include every agreed chapter. Chapter review exports can support production, but do not replace the complete-book exports unless the user requests episodic delivery.

## 12. Add only useful background sound

Choose background cues after the performance and dramatic beats are clear. Record each cue's purpose, location/time relevance, source/license, placement, source offset, gain and fades. Quiet is a valid choice. Use short cues around a turn, reveal or transition instead of an automatic full-length music bed.

Keep instrumental background below words, use speech anchors/background followers for ducking, and let important story SFX remain clear. Review a quiet passage, a cue entrance/exit and the busiest overlap. Tune levels for the actual assets instead of copying another production's gains or coverage percentage.

## 13. Compose two complete video formats

Maintain separate YouTube landscape 1920×1080 and TikTok portrait 1080×1920 timelines with matching performance and frame timing. Use both full-text lettering and visible action on each canvas. Reflow portrait text from clean art when shrinking/cropping landscape would fail. Protect text and faces from the current placement's overlay areas.

Inspect actual composed viewers at each panel entry/exit and speaker change. Check ending holds, blank gaps and accidental overlaps. Do not add a tool-credit card or a logo/download sting without a request. Satisfy asset attribution through a compatible licensed choice or an agreed attribution placement.

## 14. Complete exports and deliver real files

Export both MP4s through the editor's supported export flow, wait for completed delivery and download the results. A queued render is not finished. Record actual render IDs and project-relative file paths in `production.json`. Rerun the plan after manifest metadata updates, confirm unchanged timing against the edit, then check files:

```sh
python3 scripts/project.py plan --project '/path/to/private/book-run'
python3 scripts/project.py check-exports --project '/path/to/private/book-run'
```

Inspect the actual exported opening, every panel transition and final frame; verify full source audio presence/timing, both canvases and the intended mix. The helper checks file/container properties only. Do the independent checks in `verification.md` before claiming completion.

Deliver clear downloadable links for the comic PDF, YouTube MP4 and TikTok MP4, plus the clean editable-project link and the private production records requested by the user. State exact scope and any human listening or artistic reviews still pending. Do not make human acceptance an extra permission gate before delivering completed work.

## 15. Resume or correct a production

Read `production.json`, current chapter progress, cast bible and the latest proof records. Verify current editor state before editing an existing project. Resume at the first unfinished/affected stage. Preserve already completed matching assets, and do not reset or overwrite unrelated user work.

A source/script correction affects lettering, speech, timing and both exports. An art correction affects continuity and both compositions. A mix correction requires audio checks and both new exports. Keep old reports tied to their exact file hashes and identify the current revision clearly. Do not present an earlier MP4 as the fixed result.
