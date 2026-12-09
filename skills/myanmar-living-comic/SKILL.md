---
name: myanmar-living-comic
description: Turn a Burmese EPUB into a complete color comic and Howard-voiced living-comic video, with book-specific characters, full source coverage, editable ChatCut timelines, and YouTube/TikTok MP4 delivery. Use for full-book production, scoped pilots, resuming work, and corrections.
---

# Myanmar Living Comic

Produce the requested book through finished comic and video files. This skill directs a media-capable agent and provides local helpers for source coverage, Howard generation, timing and export checks. Read [setup](references/setup.md) before starting on a new machine, [the production workflow](references/workflow.md) for execution, and [the record contract](references/records.md) when writing the project manifest.

## Scope and defaults

Accept a user-provided Burmese EPUB or a book the user can legitimately access through Sar Yeik. Do not assume a Sar Yeik account, a particular catalog endpoint, this author's computer, or a previous ChatCut project exists. Record the exact edition, author, checksum and requested coverage. When the user requests a complete book, continue chapter by chapter through the entire agreed scope. A sample is an intermediate check, not a replacement for that delivery. A request for a pilot stays a pilot.

Default to realistic color comic art, one narrator identity per book, Howard speech, the requested U Moe handwriting font, distinct story sounds, sparse scene-based background sound, and both YouTube 1920×1080 and TikTok 1080×1920 MP4s. Allow explicit user changes. Keep the analysis independent of the art profile so a later cartoon treatment does not require rewriting the source ledger.

## Production rules

- Read the whole work before deciding the cast. Keep source-backed speaker attribution, aliases, relationships and appearance facts separate from visual invention. Create a fresh cast and reference set for each book. Reuse each character's identity and references within its scenes.
- Keep exactly one narrator identity, matching source age/gender rather than choosing a fixed default voice. A first-person protagonist uses that same identity for narration, spoken dialogue and thoughts. Handle quoted stories and ambiguous speakers explicitly.
- Preserve all selected narration, dialogue, thoughts and attribution in print and performance. Keep raw source immutable. Map exact source spans with no gaps or duplicate coverage. Record reviewed OCR/display corrections and speech-only pronunciation changes separately. Add panels/pages for long text.
- Build pages from story beats using [the visual and lettering rules](references/visuals.md). Vary meaningful page silhouettes and shot scales. Keep clean art separate from editable lettering; use a Myanmar shaping engine and the actual requested font. Never ask an image model to spell the book text.
- Map audible events to a visible action, printed sound where appropriate and an actual effect. Keep the sound-producing action and its consequence distinct. The narrator saying an animal sound is not a substitute for the animal making it.
- Use fixed, distinct voice references with permission and provenance. Follow [Howard setup and generation](references/howard.md). Preserve complete takes and measured duration. Check names, endings, repeated syllables and omissions by listening when the available tools support it. Do not claim a listening review from PCM or transcript checks.
- Give music/ambience a narrative purpose, short placement and fades. Leave ordinary dialogue and intentional silence unscored. Duck backgrounds beneath speech and preserve significant SFX. Timing, gain, cue count and story length come from this book.
- Import original panels and individual lines into editable tracks. Follow [the ChatCut handoff](references/chatcut.md), inspect both canvases and finish both exports. Reflow portrait lettering when a landscape crop would hide words/action. Keep the whole book's performance and ordering intact in both formats.
- End on the requested story unless the user asks for an ending. Do not append tool branding, promotional cards or someone else's logo. Preserve source/asset provenance and comply with the licenses of selected media.

## Execution and resume

Create a private project outside this repository with `scripts/project.py init`. Use stable IDs and the same records for the comic, audio and both videos. Read the cast bible plus the active chapter/scene during repeated work; keep the complete book analysis in project files instead of resending the entire book for every operation. Save progress after each coherent stage.

Run the source-span check before synthesis, use actual WAV durations for the timeline plan, and run export integrity checks on downloaded MP4s. See [verification and recovery](references/verification.md). Treat helper success as technical evidence for its stated checks, never as artistic or human acceptance.

On corrections, update the relevant source/character/line/panel records and invalidate downstream proofs. Regenerate only affected assets, recheck continuity/sync, and re-export both changed deliverables. Keep previous versions and their checks attached to their original files.

If a required capability is missing, identify the exact missing tool, file, permission or account before expensive generation. Continue independent authorized work and report the real blocker. Do not invent generated images, spoken performances, project IDs or a completed export. Follow the host's available tools and permission boundaries; a workflow skill does not grant service access or publication rights.

## Completion

Deliver the complete requested comic book artifact, two verified downloadable MP4s, the editable project link, the source/cast/line/panel records, and a concise account of technical checks and any listening/visual reviews still pending. An end-to-end request is unfinished at a storyboard, silent comic, editor timeline or submitted export job. Human listening acceptance can follow delivery without creating an extra approval gate. Public upload or further spending stays within the user's actual authorization.
